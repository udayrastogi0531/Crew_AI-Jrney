import json

import httpx
import pytest

from labs import l12_rag as rag


@pytest.fixture
def index():
    db = rag.Index()
    yield db
    db.close()


@pytest.mark.parametrize(
    ("question", "expected"),
    [
        ("Orbit ka paisa aur city?", ["orbit.stipend", "orbit.location"]),
        ("Pine stack?", ["pine.skills"]),
        ("Pine and Orbit pay", ["orbit.stipend", "pine.stipend"]),
        (
            "Orbit and Pine salary and duration",
            ["orbit.stipend", "orbit.duration", "pine.stipend", "pine.duration"],
        ),
    ],
)
def test_retrieval(question, expected, index):
    result = rag.answer(question, index)
    assert result["status"] == "answered"
    assert [s["id"] for s in result["sources"]] == expected
    assert all(s["text"] in result["answer"] for s in result["sources"])
    assert len(result["trace"]) == len(expected) + 1


def test_persistent_index(tmp_path):
    for _ in range(2):
        index = rag.Index(tmp_path / "db")
        try:
            hits = index.search("pine", "pay")
            assert hits[0]["id"] == "pine.stipend"
            assert all(h["id"].startswith("pine.") for h in hits)
            assert index.db.count(index.name).count == 8
        finally:
            index.close()


@pytest.mark.parametrize("q", ["Orbit dress code?", "Stipend?", "Unknown office?"])
def test_abstain(q, index):
    assert rag.answer(q, index)["answer"] is None


def test_budget(index):
    assert rag.answer(rag.QUESTION, index, max_searches=1)["status"] == "needs_info"


def test_duplicate_action(monkeypatch, index):
    monkeypatch.setattr(
        rag,
        "decide",
        lambda *a: rag.Step(action="search", key="orbit.stipend", query="stipend"),
    )
    result = rag.answer("Orbit pay", index)
    assert result["status"] == "needs_info" and len(result["trace"]) == 2


def test_false_citation(monkeypatch, index):
    monkeypatch.setattr(
        rag, "decide", lambda *a: rag.Step(action="finish", citations=["pine.fake"])
    )
    assert rag.answer("Orbit pay", index)["answer"] is None


def test_missing_key(index, monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GROQ_API_KEY"):
        rag.answer("Orbit stipend", index, live=True)


def test_mocked_groq(monkeypatch, index):
    monkeypatch.setenv("GROQ_API_KEY", "fake-only")
    replies = iter(
        [
            {"action": "search", "key": "orbit.stipend", "query": "pay"},
            {"action": "finish", "citations": ["orbit.stipend"]},
        ]
    )

    def fake(url, **kwargs):
        assert url == "https://api.groq.com/openai/v1/chat/completions"
        return httpx.Response(
            200,
            request=httpx.Request("POST", url),
            json={"choices": [{"message": {"content": json.dumps(next(replies))}}]},
        )

    monkeypatch.setattr(httpx, "post", fake)
    assert "20,000" in rag.answer("Orbit stipend", index, live=True)["answer"]


def test_mocked_ollama(monkeypatch):
    def fake(url, **kwargs):
        assert url == "http://127.0.0.1:11434/api/embed"
        vectors = rag.embed(kwargs["json"]["input"])
        return httpx.Response(
            200, request=httpx.Request("POST", url), json={"embeddings": vectors}
        )

    monkeypatch.setattr(httpx, "post", fake)
    db = rag.Index(neural=True)
    try:
        assert db.search("orbit", "duration")[0]["id"] == "orbit.duration"
    finally:
        db.close()
