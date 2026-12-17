"""Scoped, persistent CrewAI Memory backed by LanceDB."""

from pathlib import Path

from crewai.memory import Memory

from . import DATA
from .common import PracticeLLM
from .vectors import embed

SCOPE = "/practice/student_a"
OTHER = "/practice/student_b"


def open_memory(path: Path):
    path.mkdir(parents=True, exist_ok=True)
    return Memory(
        storage=str(path), embedder=embed, llm=PracticeLLM(model="lab", response="{}")
    )


def recall(mem, owner, scope=SCOPE):
    # Private record ko read karne ke liye matching source bhi pass karna hota hai.
    return mem.recall(
        "Python interview",
        depth="shallow",
        scope=scope,
        source=owner,
        categories=["study"],
        limit=5,
    )


def exercise(folder=None):
    from uuid import uuid4

    # Har practice run ki separate DB. Dusre run ki memories clear nahi karte.
    path = Path(folder) if folder else DATA / "memory" / uuid4().hex
    mem = open_memory(path)
    item = mem.remember(
        "Practice Python interview in Hinglish",
        scope=SCOPE,
        source="a",
        private=True,
        importance=0.9,
        categories=["study"],
        metadata={"week": 1},
    )
    mem.remember(
        "Revise FastAPI routing",
        scope=OTHER,
        source="b",
        private=True,
        importance=0.6,
        categories=["study"],
    )
    # Reopen to prove persistence. Exact record id use karo to avoid broad deletes.
    saved = open_memory(path)

    def ids(matches):
        return [m.record.id for m in matches]

    report = {
        "reopened": item.id in ids(recall(saved, "a")),
        "hidden_from_b": item.id not in ids(recall(saved, "b")),
        "different_scope": item.id not in ids(recall(saved, "a", OTHER)),
    }
    saved.update(item.id, content="Practice Python interview with examples")
    report["updated"] = any("examples" in m.record.content for m in recall(saved, "a"))
    report["deleted_count"] = saved.forget(scope=SCOPE, record_ids=[item.id])
    report["absent_after_delete"] = item.id not in ids(recall(saved, "a"))
    report["other_intact"] = bool(recall(saved, "b", OTHER))
    return report


if __name__ == "__main__":
    print(exercise())
