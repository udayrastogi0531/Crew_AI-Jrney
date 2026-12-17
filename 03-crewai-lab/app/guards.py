"""Format valid hona aur evidence valid hona do alag checks hain."""

from typing import Any

from crewai import TaskOutput
from pydantic import ValidationError

from .models import Passage, Selection


def validate_ids(choice: Selection, evidence: list[Passage]):
    if len(choice.ids) != len(set(choice.ids)):
        raise ValueError("Duplicate citations are not allowed")
    if set(choice.ids) - {p.id for p in evidence}:
        raise ValueError("Only cite retrieved ids")
    return choice


def citation_guard(evidence):
    # CrewAI ko (False, feedback) dene par task dobara attempt hota hai.
    def check(result: TaskOutput) -> tuple[bool, Any]:
        try:
            choice = result.pydantic or Selection.model_validate_json(result.raw)
            validate_ids(choice, evidence)
        except (ValidationError, ValueError) as exc:
            return False, f"Return valid JSON with unique retrieved ids. {exc}"
        return True, result.raw

    return check


def render(choice: Selection, evidence: list[Passage]) -> str:
    # Exact fact Python copy karta hai. Model stipend amount change nahi kar sakta.
    validate_ids(choice, evidence)
    by_id = {p.id: p for p in evidence}
    return "\n".join(f"{by_id[i].text} [{i} | {by_id[i].source}]" for i in choice.ids)
