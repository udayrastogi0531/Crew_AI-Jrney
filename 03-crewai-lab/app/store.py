"""SQLite is the durable boundary between the Flow and a human reviewer."""

import sqlite3
import time
from contextlib import closing
from pathlib import Path

from .models import Decision, Event, Run


class AlreadyReviewed(Exception):
    pass


class Store:
    def __init__(self, file):
        self.file = Path(file)
        self.file.parent.mkdir(parents=True, exist_ok=True)
        with closing(self.connect()) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS runs(
                       id TEXT PRIMARY KEY, status TEXT NOT NULL, body TEXT NOT NULL,
                       created TEXT DEFAULT CURRENT_TIMESTAMP)""")

    def connect(self):
        return sqlite3.connect(self.file, timeout=10)

    def save(self, run: Run):
        with closing(self.connect()) as db, db:
            db.execute(
                "INSERT INTO runs(id,status,body) VALUES(?,?,?)",
                (run.id, run.status, run.model_dump_json()),
            )

    def get(self, run_id):
        with closing(self.connect()) as db:
            row = db.execute("SELECT body FROM runs WHERE id=?", (run_id,)).fetchone()
        if not row:
            raise KeyError(run_id)
        return Run.model_validate_json(row[0])

    def review(self, run_id: str, decision: Decision):
        t = time.perf_counter()
        run = self.get(run_id)
        if run.status != "pending" or not run.draft:
            raise AlreadyReviewed()
        run.note = decision.note
        if decision.action == "approve":
            run.status = "approved"
            run.final = run.draft
        else:
            run.status = "rejected"
        run.events.append(
            Event(
                step="review",
                ms=round((time.perf_counter() - t) * 1000, 2),
                detail=run.status,
            )
        )
        # Agar do tabs ek saath click karein, sirf pehla UPDATE successful hoga.
        with closing(self.connect()) as db, db:
            result = db.execute(
                """UPDATE runs SET body=?,status=?
                                   WHERE id=? AND status='pending'""",
                (run.model_dump_json(), run.status, run_id),
            )
            if result.rowcount != 1:
                raise AlreadyReviewed()
        return run

    def stats(self):
        with closing(self.connect()) as db:
            counts = dict(
                db.execute("SELECT status, COUNT(*) FROM runs GROUP BY status")
            )
        return {"total": sum(counts.values()), "by_status": counts}
