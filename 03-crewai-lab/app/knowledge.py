"""CrewAI Knowledge + transparent keyword retrieval for a tiny teaching corpus."""

import re

from crewai.knowledge.knowledge import Knowledge
from crewai.knowledge.source.string_knowledge_source import StringKnowledgeSource
from crewai.knowledge.storage.base_knowledge_storage import BaseKnowledgeStorage
from pydantic import Field

from . import ROOT
from .models import Passage


def words(text: str) -> set[str]:
    # Case insensitive search. Set use karne se repeated word ka extra vote nahi.
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def split_row(row):
    key, tags, text = (part.strip() for part in row.split("|", 2))
    if not re.fullmatch(r"[a-z0-9_-]+", key) or not tags or not text or len(row) > 900:
        raise ValueError("Expected a unique short id | keywords | fact")
    return key, tags, text


class LocalIndex(BaseKnowledgeStorage):
    """Real CrewAI storage interface. No downloaded embeddings or external DB."""

    rows: dict[str, str] = Field(default_factory=dict)

    def save(self, documents):
        for row in documents:
            key, _, _ = split_row(row)
            if key in self.rows:
                raise ValueError(f"Duplicate knowledge id {key}")
            self.rows[key] = row

    def search(self, query, limit=5, metadata_filter=None, score_threshold=0.0):
        terms = words(" ".join(query))
        found = []
        for key, row in self.rows.items():
            _, tags, text = split_row(row)
            # Score = query ke kitne unique words tags se match hue?
            overlap = terms & words(tags)
            score = len(overlap) / max(1, len(terms))
            meta = {"tags": tags}
            if any(meta.get(k) != v for k, v in (metadata_filter or {}).items()):
                continue
            if overlap and score >= score_threshold:
                found.append(
                    {"id": key, "content": text, "metadata": meta, "score": score}
                )
        return sorted(found, key=lambda hit: (-hit["score"], hit["id"]))[:limit]

    def reset(self):
        self.rows.clear()

    async def asearch(self, *args, **kwargs):
        return self.search(*args, **kwargs)

    async def asave(self, documents):
        self.save(documents)

    async def areset(self):
        self.reset()


class Handbook:
    def __init__(self, folder=ROOT / "knowledge"):
        self.files, self.tags, sources = {}, {}, []
        for file in sorted(folder.glob("*.txt")):
            for line_no, row in enumerate(
                file.read_text(encoding="utf-8").splitlines(), 1
            ):
                if not row.strip():
                    continue
                key, tags, _ = split_row(row)
                self.files[key] = f"{file.name}#{line_no}"
                self.tags[key] = tags
                # Yahan ek fact = ek chunk. Long PDFs ke liye alag chunker chahiye.
                sources.append(
                    StringKnowledgeSource(content=row, chunk_size=1000, chunk_overlap=0)
                )
        if not sources:
            raise ValueError("No knowledge files")
        self.db = Knowledge(
            collection_name="placements", sources=sources, storage=LocalIndex()
        )
        self.db.add_sources()

    def find(self, query: str, k=1):
        hits = self.db.query([query], results_limit=k, score_threshold=0.0)
        return [
            Passage(id=h["id"], text=h["content"], source=self.files[h["id"]])
            for h in hits
        ]
