"""Monitor actual Lab 12 calls. One process, one registry, one local index."""

import json
import logging
from contextlib import asynccontextmanager
from threading import Lock
from time import perf_counter
from uuid import uuid4

from fastapi import FastAPI, HTTPException, Response
from prometheus_client import (
    CONTENT_TYPE_LATEST,
    CollectorRegistry,
    Counter,
    Gauge,
    Histogram,
    generate_latest,
)
from pydantic import BaseModel, ConfigDict, Field

from .l12_rag import QUESTION, Index, answer

log = logging.getLogger("uvicorn.error")


class RequestBody(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")
    question: str = Field(default=QUESTION, min_length=3, max_length=300)


def create_app():
    registry = CollectorRegistry()
    calls = Counter(
        "desk_requests", "Validated question requests", ["outcome"], registry=registry
    )
    latency = Histogram(
        "desk_latency_seconds",
        "Time spent on accepted questions",
        buckets=(0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10, 30),
        registry=registry,
    )
    active = Gauge("desk_active", "Questions in progress", registry=registry)
    searches = Counter("desk_sources", "Returned source chunks", registry=registry)
    gate = Lock()
    for value in ("answered", "needs_info", "error", "busy"):
        calls.labels(value)

    @asynccontextmanager
    async def lifespan(api):
        # Qdrant in memory. CLI ka persistent folder lock nahi hoga.
        api.state.index = Index()
        try:
            yield
        finally:
            api.state.index.close()

    api = FastAPI(title="CrewAI Placement Monitor", lifespan=lifespan)

    @api.get("/health")
    def health():
        return {"ok": True, "mode": "offline"}

    @api.get("/metrics")
    def metrics():
        return Response(
            generate_latest(registry), headers={"Content-Type": CONTENT_TYPE_LATEST}
        )

    @api.post("/ask")
    def ask(body: RequestBody, response: Response):
        request_id = uuid4().hex
        headers = {"X-Request-ID": request_id}
        if not gate.acquire(blocking=False):
            calls.labels("busy").inc()
            raise HTTPException(429, "Single-worker lab is busy", headers=headers)
        started = perf_counter()
        active.inc()
        outcome = "error"
        error_type = None
        try:
            result = answer(body.question, api.state.index)
            searches.inc(len(result["sources"]))
            outcome = result["status"]
            response.headers.update(headers)
            return result
        except Exception as exc:  # noqa: BLE001  Keep provider errors inside the API boundary.
            # Failure ka type log karo. Prompt, secrets aur stack browser mein mat bhejo.
            error_type = type(exc).__name__
            raise HTTPException(
                500, "Run failed. Check request ID in server logs.", headers=headers
            ) from None
        finally:
            elapsed = perf_counter() - started
            gate.release()
            active.dec()
            calls.labels(outcome).inc()
            latency.observe(elapsed)
            # High-cardinality request id logs mein rakho, metric label mein nahi.
            log.info(
                json.dumps(
                    {
                        "request_id": request_id,
                        "outcome": outcome,
                        "duration_ms": round(elapsed * 1000, 1),
                        "error_type": error_type,
                    }
                )
            )

    return api


app = create_app()

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8011)
