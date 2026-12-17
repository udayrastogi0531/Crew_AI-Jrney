"""Pydantic = Python objects ke shape aur values ka contract."""

from typing import Literal
from uuid import uuid4

from pydantic import BaseModel, ConfigDict, Field, model_validator


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Question(Strict):
    question: str = Field(min_length=3, max_length=350)


class Decision(Strict):
    action: Literal["approve", "reject"]
    note: str = Field(default="", max_length=250)

    @model_validator(mode="after")
    def explain_rejection(self):
        if self.action == "reject" and not self.note:
            raise ValueError("Reject karte waqt reason bhi likho.")
        return self


class Passage(Strict):
    id: str
    source: str
    text: str


class Plan(Strict):
    # Agent ko arbitrary Python execute karne ki permission nahi hai.
    action: Literal["answer", "search", "abstain"]
    query: str = Field(default="", max_length=180)

    @model_validator(mode="after")
    def check_query(self):
        if (self.action == "search") != bool(self.query):
            raise ValueError("Only search needs a non-empty query.")
        return self


class Selection(Strict):
    ids: list[str] = Field(min_length=1, max_length=3)


class Event(Strict):
    step: str
    ms: float
    detail: str


class Run(Strict):
    # Har kickoff ko alag id aur fresh lists milengi.
    id: str = Field(default_factory=lambda: str(uuid4()))
    question: str = ""
    mode: Literal["offline", "groq"] = "offline"
    status: Literal["running", "needs_info", "pending", "approved", "rejected"] = (
        "running"
    )
    evidence: list[Passage] = Field(default_factory=list)
    events: list[Event] = Field(default_factory=list)
    draft: str | None = None
    final: str | None = None
    note: str = ""
