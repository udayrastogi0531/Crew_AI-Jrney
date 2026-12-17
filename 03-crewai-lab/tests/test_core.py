from concurrent.futures import ThreadPoolExecutor
from uuid import uuid4

import httpx
import pytest
from crewai import TaskOutput
from pydantic import ValidationError

from app import agents
from app.flow import run_flow
from app.guards import citation_guard, render
from app.knowledge import Handbook
from app.models import Decision, Plan, Question, Run, Selection
from app.store import AlreadyReviewed, Store


def test_rank_and_source():
    hits = Handbook().find("STIPEND and monthly pay", 2)
    assert len(hits) == 1 and hits[0].source == "role.txt#1"


def test_duplicate_id(tmp_path):
    (tmp_path / "facts.txt").write_text("x|tag|one\nx|tag|two")
    with pytest.raises(ValueError, match="Duplicate"):
        Handbook(tmp_path)


@pytest.mark.parametrize("question", ["  ", "x" * 351])
def test_bad_question(question):
    with pytest.raises(ValidationError):
        Question(question=question)


def test_bad_search_plan():
    with pytest.raises(ValidationError):
        Plan(action="search", query=" ")


@pytest.mark.parametrize("ids", [["missing"], ["stipend", "stipend"]])
def test_invalid_citation(ids):
    hits = Handbook().find("stipend")
    choice = Selection(ids=ids)
    # Even a syntactically valid response should fail if its citation is wrong.
    with pytest.raises(ValueError):
        render(choice, hits)
    output = TaskOutput(
        agent="tester",
        description="test",
        raw=choice.model_dump_json(),
        pydantic=choice,
    )
    assert citation_guard(hits)(output)[0] is False


def test_malformed_response():
    result = TaskOutput(agent="tester", description="test", raw="not json")
    assert citation_guard([])(result)[0] is False


def test_guardrail_retry():
    class RetryLLM(agents.PracticeLLM):
        attempts: int = 0

        def call(self, messages, **kwargs):
            self.attempts += 1
            if self.attempts == 1:
                return 'Final Answer: {"ids":["invented"]}'
            return 'Final Answer: {"ids":["stipend"]}'

    result = agents.execute(
        "Reviewer",
        "Pick ids",
        Selection,
        RetryLLM(model="retry-lab", reply=""),
        citation_guard(Handbook().find("stipend")),
    )
    assert result.ids == ["stipend"]


def test_two_searches():
    run = run_flow("stipend aur location")
    assert run.status == "pending" and run.final is None
    assert "20,000" in run.draft and "Bhopal" in run.draft
    assert [e.step for e in run.events] == [
        "retrieve",
        "plan",
        "retrieve",
        "plan",
        "guard",
    ]


def test_stop_repeated_search(monkeypatch):
    monkeypatch.setattr(
        agents, "plan", lambda *a, **kw: Plan(action="search", query="stipend")
    )
    run = run_flow("unknown question")
    assert run.status == "needs_info"
    assert len([e for e in run.events if e.step == "retrieve"]) == 2


def test_no_credentials(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(ValueError, match="GROQ_API_KEY"):
        agents.get_llm("groq", None)


def test_groq_mocked_transport(monkeypatch):
    # Real provider adapter, fake HTTP response. No network or paid key needed.
    import json

    replies = iter(['{"action":"answer","query":""}', '{"ids":["stipend"]}'])
    monkeypatch.setenv("GROQ_API_KEY", "fixture-only")
    monkeypatch.setenv("GROQ_MODEL", "llama-3.3-70b-versatile")

    def mock_send(self, request, *args, **kwargs):
        assert str(request.url) == "https://api.groq.com/openai/v1/chat/completions"
        assert json.loads(request.content)["model"] == "llama-3.3-70b-versatile"
        assert json.loads(request.content)["response_format"] == {"type": "json_object"}
        return httpx.Response(
            200,
            request=request,
            json={
                "id": "mock",
                "created": 1,
                "model": "llama-3.3-70b-versatile",
                "object": "chat.completion",
                "choices": [
                    {
                        "index": 0,
                        "finish_reason": "stop",
                        "message": {"role": "assistant", "content": next(replies)},
                    }
                ],
                "usage": {
                    "prompt_tokens": 10,
                    "completion_tokens": 5,
                    "total_tokens": 15,
                },
            },
        )

    monkeypatch.setattr(httpx.Client, "send", mock_send)
    result = run_flow("Stipend?", mode="groq")
    assert result.mode == "groq" and "20,000" in result.draft


def test_simultaneous_reviews(tmp_path):
    store = Store(tmp_path / "runs.db")
    run = Run(id=str(uuid4()), status="pending", draft="Check me")
    store.save(run)

    def attempt(action):
        try:
            store.review(run.id, Decision(action=action, note="Reviewed"))
            return True
        except AlreadyReviewed:
            return False

    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sum(pool.map(attempt, ["approve", "reject"])) == 1
