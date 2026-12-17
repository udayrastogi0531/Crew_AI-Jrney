"""FastAPI endpoints. Local practice server for one student."""

import logging
import os
from secrets import compare_digest
from threading import Lock
from uuid import UUID

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import FileResponse

from . import ROOT
from .flow import run_flow
from .models import Decision, Question, Run
from .store import AlreadyReviewed, Store

log = logging.getLogger("uvicorn.error")
# CrewAI local execution files are shared. Run one kickoff at a time in this lab.
busy = Lock()


def authorize(x_lab_token: str = Header(default="")):
    expected = os.getenv("LAB_TOKEN", "")
    if expected and not compare_digest(x_lab_token.encode(), expected.encode()):
        raise HTTPException(401, "Enter the LAB_TOKEN configured on the server")


def create_app(db_file=None):
    api = FastAPI(title="Placement Desk", version="1.0.0")
    api.add_middleware(
        TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost", "testserver"]
    )
    store = Store(db_file or os.getenv("LAB_DB", str(ROOT / "data" / "runs.db")))
    protected = [Depends(authorize)]

    @api.get("/", include_in_schema=False)
    def index():
        return FileResponse(ROOT / "app" / "index.html")

    @api.get("/health")
    def health():
        return {"ok": True, "mode": os.getenv("LAB_MODE", "offline")}

    @api.post("/runs", status_code=201, dependencies=protected)
    def submit(payload: Question) -> Run:
        if not busy.acquire(blocking=False):
            raise HTTPException(429, "Another run is active. Try again shortly.")
        try:
            run = run_flow(payload.question)
            store.save(run)
            log.info("run=%s status=%s steps=%d", run.id, run.status, len(run.events))
            return run
        except Exception as exc:  # noqa: BLE001  Redact external exceptions at API boundary.
            # Error type debugging ke liye hai. Provider response/key browser ko mat bhejo.
            log.error("flow failed, type=%s", type(exc).__name__)
            raise HTTPException(
                502, "Flow failed. Check mode, model, API key and server log."
            ) from None
        finally:
            busy.release()

    @api.get("/runs/{run_id}", dependencies=protected)
    def read_run(run_id: UUID) -> Run:
        try:
            return store.get(str(run_id))
        except KeyError:
            raise HTTPException(404, "Run not found") from None

    @api.post("/runs/{run_id}/review", dependencies=protected)
    def review(run_id: UUID, decision: Decision) -> Run:
        try:
            return store.review(str(run_id), decision)
        except KeyError:
            raise HTTPException(404, "Run not found") from None
        except AlreadyReviewed:
            raise HTTPException(
                409, "Only a pending draft can be reviewed once"
            ) from None

    @api.get("/metrics", dependencies=protected)
    def counts():
        return store.stats()

    return api


app = create_app()
