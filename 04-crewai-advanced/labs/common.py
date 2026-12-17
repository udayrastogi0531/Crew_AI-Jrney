"""The LLM is scripted in practice mode. Crews, tasks and storage are real."""

from crewai import Agent, BaseLLM, Crew, Task


class PracticeLLM(BaseLLM):
    response: str

    def call(self, messages, **kwargs):
        # Reproducible output se bina credits ke orchestration test karte hain.
        return "Final Answer: " + self.response

    def supports_function_calling(self):
        return False


def make_crew(role, task_text, model, output=None, planner=None):
    agent = Agent(
        role=role,
        goal="Use only the given internship facts.",
        backstory="You help students compare fictional placement options.",
        llm=model,
        allow_delegation=False,
        max_iter=3,
        max_retry_limit=0,
    )
    task = Task(
        description=task_text,
        expected_output="Return exactly the requested answer.",
        agent=agent,
        output_pydantic=output,
    )
    return Crew(
        agents=[agent],
        tasks=[task],
        planning=planner is not None,
        planning_llm=planner,
        verbose=False,
    )
