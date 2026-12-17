"""Send a small, fixed series of requests to the local lab."""

import httpx

if __name__ == "__main__":
    questions = [
        "Orbit stipend?",
        "Pine location?",
        "Orbit dress code?",
        "Orbit and Pine skills?",
    ]
    with httpx.Client(
        base_url="http://127.0.0.1:8011", timeout=60, trust_env=False
    ) as c:
        for q in questions:
            r = c.post("/ask", json={"question": q}).raise_for_status()
            print(r.headers["x-request-id"], r.json()["status"], q)
        for line in c.get("/metrics").raise_for_status().text.splitlines():
            if line.startswith(
                (
                    "desk_requests_total",
                    "desk_latency_seconds_count",
                    "desk_sources_total",
                )
            ):
                print(line)
