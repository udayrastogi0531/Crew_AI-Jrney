"""Terminal alternative to the web app."""

import argparse
import os

from . import ROOT
from .flow import run_flow
from .models import Decision
from .store import Store


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("question", nargs="?", default="Stipend aur location kya hai?")
    parser.add_argument("--resume", help="Review an existing run ID")
    args = parser.parse_args()
    db = Store(os.getenv("LAB_DB", ROOT / "data" / "runs.db"))
    if args.resume:
        run = db.get(args.resume)
    else:
        run = run_flow(args.question)
        db.save(run)
    print(f"\nRun {run.id} | {run.status} | {run.mode}")
    for event in run.events:
        print(f"  {event.step:10} {event.ms:8.2f} ms  {event.detail}")
    print(run.draft or run.note)
    if run.status == "pending":
        action = (
            input("Type approve / reject, or Enter to review later > ").strip().lower()
        )
        if action == "approve":
            run = db.review(run.id, Decision(action="approve"))
        elif action == "reject":
            note = input("Reason > ").strip()
            if 0 < len(note) <= 250:
                run = db.review(run.id, Decision(action="reject", note=note))
        if run.status == "pending":
            print("Resume with python -m app.demo --resume", run.id)
    print("Final:", run.final or "(no approved answer)")


if __name__ == "__main__":
    main()
