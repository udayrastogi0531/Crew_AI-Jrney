"""Lesson 1 starts here. Follow start -> router -> listen in order."""

import os
import time

from crewai.flow.flow import Flow, listen, router, start

from . import agents
from .guards import render
from .knowledge import Handbook
from .models import Event, Question, Run


class PlacementFlow(Flow[Run]):
    def __init__(self):
        super().__init__()
        self.book = Handbook()

    def record(self, step, since, detail):
        elapsed = round((time.perf_counter() - since) * 1000, 2)
        self.state.events.append(Event(step=step, ms=elapsed, detail=detail))

    def retrieve(self, query, k):
        t = time.perf_counter()
        old = {p.id for p in self.state.evidence}
        new = [p for p in self.book.find(query, k) if p.id not in old]
        self.state.evidence.extend(new)
        # Events mein raw question ya API key nahi likhte.
        self.record("retrieve", t, ",".join(p.id for p in new) or "no new hits")

    @start()
    def first_pass(self):
        # Pehle 1 result. Isse second search ka decision clearly dikhta hai.
        self.retrieve(self.state.question, k=1)

    @router(first_pass)
    def decide(self):
        for attempt in range(2):
            t = time.perf_counter()
            decision = agents.plan(self.state, self.book, can_search=attempt == 0)
            self.record("plan", t, decision.action)
            if decision.action == "answer" and self.state.evidence:
                return "compose"
            if decision.action != "search" or attempt == 1:
                break
            # Limit Python enforce karta hai. Model infinite loop nahi bana sakta.
            self.retrieve(decision.query, k=2)
        return "insufficient"

    @listen("compose")
    def draft(self):
        t = time.perf_counter()
        choice = agents.select(self.state)
        self.state.draft = render(choice, self.state.evidence)
        self.state.status = "pending"
        self.record("guard", t, "checked citations, awaiting human")
        return self.state.status

    @listen("insufficient")
    def clarify(self):
        self.state.status = "needs_info"
        self.state.note = (
            "Insufficient evidence. Try a narrower question or add a verified fact."
        )
        self.record("stop", time.perf_counter(), "insufficient evidence")
        return self.state.status


def run_flow(question, mode=None):
    clean = Question(question=question)
    flow = PlacementFlow()
    flow.kickoff(
        inputs={
            "question": clean.question,
            "mode": mode or os.getenv("LAB_MODE", "offline"),
        }
    )
    result = Run.model_validate(flow.state.model_dump())
    if result.status not in ("pending", "needs_info"):
        raise RuntimeError("Flow did not reach a reviewable or stopped state")
    return result
