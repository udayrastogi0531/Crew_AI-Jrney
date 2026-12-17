from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.api import create_app


@pytest.fixture
def client(tmp_path):
    with TestClient(create_app(tmp_path / "runs.db")) as session:
        yield session


def test_health(client):
    assert client.get("/health").json() == {"ok": True, "mode": "offline"}
    assert "Placement Desk" in client.get("/").text
    assert client.get("/openapi.json").status_code == 200


def test_review_after_restart(tmp_path):
    path = tmp_path / "runs.db"
    with TestClient(create_app(path)) as first:
        run = first.post("/runs", json={"question": "Eligibility?"}).json()
        assert run["final"] is None
    url = "/runs/" + run["id"]
    with TestClient(create_app(path)) as second:
        assert second.get(url).json()["status"] == "pending"
        approved = second.post(url + "/review", json={"action": "approve"})
        assert approved.json()["final"] == run["draft"]
        assert (
            second.post(url + "/review", json={"action": "approve"}).status_code == 409
        )
        assert second.get("/metrics").json()["by_status"] == {"approved": 1}


def test_reject(client):
    url = (
        "/runs/"
        + client.post("/runs", json={"question": "deadline?"}).json()["id"]
        + "/review"
    )
    assert client.post(url, json={"action": "reject"}).status_code == 422
    result = client.post(url, json={"action": "reject", "note": "Verify date"}).json()
    assert result["status"] == "rejected" and result["final"] is None


def test_no_answer(client):
    result = client.post("/runs", json={"question": "Dress code?"}).json()
    assert result["status"] == "needs_info" and result["draft"] is None
    assert (
        client.post(
            f"/runs/{result['id']}/review", json={"action": "approve"}
        ).status_code
        == 409
    )


def test_invalid_input(client):
    assert client.post("/runs", json={"question": "  "}).status_code == 422
    assert client.get("/runs/" + str(uuid4())).status_code == 404
    assert client.get("/runs/invalid").status_code == 422


def test_token(monkeypatch, client):
    monkeypatch.setenv("LAB_TOKEN", "only-for-test")
    assert client.get("/metrics").status_code == 401
    assert (
        client.get("/metrics", headers={"X-Lab-Token": "only-for-test"}).status_code
        == 200
    )


def test_redact_error(client, monkeypatch):
    def fail(question):
        raise RuntimeError("never print this")

    monkeypatch.setattr("app.api.run_flow", fail)
    res = client.post("/runs", json={"question": "Eligibility?"})
    assert res.status_code == 502 and "never print this" not in res.text
