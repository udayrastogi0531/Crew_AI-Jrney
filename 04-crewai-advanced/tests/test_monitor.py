from fastapi.testclient import TestClient

from labs import l11_monitor as monitor


def test_monitor():
    with TestClient(monitor.create_app()) as c:
        assert c.get("/health").json()["ok"]
        ok = c.post("/ask", json={"question": "Orbit stipend?"})
        assert len(ok.headers["X-Request-ID"]) == 32
        assert ok.json()["status"] == "answered"
        assert (
            c.post("/ask", json={"question": "Orbit bus?"}).json()["status"]
            == "needs_info"
        )
        stats = c.get("/metrics").text
        assert 'desk_requests_total{outcome="answered"} 1.0' in stats
        assert 'desk_requests_total{outcome="needs_info"} 1.0' in stats
        assert "desk_latency_seconds_count 2.0" in stats
        assert "desk_active 0.0" in stats
        assert "Orbit" not in stats and ok.headers["X-Request-ID"] not in stats


def test_invalid():
    with TestClient(monitor.create_app()) as c:
        assert c.post("/ask", json={"question": "   "}).status_code == 422


def test_error_releases_gate(monkeypatch):
    def fail(*args):
        raise RuntimeError("private sample")

    with TestClient(monitor.create_app()) as c:
        with monkeypatch.context() as m:
            m.setattr(monitor, "answer", fail)
            r = c.post("/ask", json={})
            assert r.status_code == 500 and "private sample" not in r.text
        assert c.post("/ask", json={}).status_code == 200
        assert 'desk_requests_total{outcome="error"} 1.0' in c.get("/metrics").text
