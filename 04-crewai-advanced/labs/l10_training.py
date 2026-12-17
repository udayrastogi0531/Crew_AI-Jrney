"""CrewAI planning + a full feedback training pass in a private lab directory."""

import argparse
import json
from contextlib import chdir
from uuid import uuid4

from crewai.core.providers.human_input import (
    SyncHumanInputProvider,
    reset_provider,
    set_provider,
)

from . import DATA
from .common import PracticeLLM, make_crew

FACT = "Python internship in Bhopal"
SOURCE = "Include the source ID"
DURATION = "Include the duration"
ROLE = "Internship editor"


class CoachLLM(PracticeLLM):
    """Rule-based stand-in. It understands two feedback phrases."""

    def call(self, messages, **kwargs):
        prompt = str(messages)
        notes = [rule for rule in (SOURCE, DURATION) if rule in prompt]
        if "Assess the quality of the training data" in prompt:
            # Evaluator ko structured output chahiye. Score is a fixture for this exercise.
            return json.dumps(
                {
                    "suggestions": notes,
                    "quality": 8.0,
                    "final_summary": "Apply the requested formatting rule.",
                }
            )
        answer = FACT
        if DURATION in notes:
            answer += " for six months"
        if SOURCE in notes:
            answer += " [orbit]"
        return "Final Answer: " + answer


class ExampleFeedback(SyncHumanInputProvider):
    # Input ko inject karne se tests aur Windows launcher terminal pe hang nahi honge.
    def __init__(self, note):
        self.note = note

    def _prompt_input(self, crew):
        return self.note


def editor(planning=False):
    rule = "Read the internship, then write a one-line summary."
    plan = {
        "list_of_plans_per_task": [
            {"task_number": 1, "task": "Summarize internship", "plan": rule}
        ]
    }
    planner = (
        PracticeLLM(model="lab-plan", response=json.dumps(plan)) if planning else None
    )
    return make_crew(
        ROLE,
        "Summarize Orbit. Python internship in Bhopal, six months, ID orbit.",
        CoachLLM(model="lab-coach", response=FACT),
        planner=planner,
    )


def exercise(feedback=SOURCE, root=None):
    if feedback not in (SOURCE, DURATION):
        raise ValueError("Choose a supported feedback rule")
    # Crew.train writes training_data.pkl in cwd. Isolated CLI folder protects prior runs.
    # chdir changes process-wide state. Never run this function in a multi-user server.
    folder = (root or DATA / "training") / uuid4().hex
    folder.mkdir(parents=True, exist_ok=False)
    with chdir(folder):
        initial = editor(planning=True)
        before = initial.kickoff().raw
        planned = initial.tasks[0].description
        token = set_provider(ExampleFeedback(feedback))
        try:
            editor().train(
                n_iterations=1, filename="trained_agents_data.pkl", inputs={}
            )
        finally:
            reset_provider(token)
        # Naya Crew same role se saved suggestions load karta hai.
        after = editor().kickoff().raw
        report = {
            "planned_task": planned,
            "before": before,
            "feedback": feedback,
            "after": after,
        }
        with open("comparison.json", "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--feedback", choices=["source", "duration"], default="source")
    args = parser.parse_args()
    print(
        json.dumps(
            exercise(SOURCE if args.feedback == "source" else DURATION), indent=2
        )
    )
