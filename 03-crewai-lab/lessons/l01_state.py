"""Mini Flow. Same id se second kickoff state ko wapas load karta hai."""

from crewai.flow.flow import Flow, listen, router, start
from crewai.flow.persistence import SQLiteFlowPersistence, persist
from pydantic import BaseModel

from app import ROOT

folder = ROOT / "data"
folder.mkdir(exist_ok=True)


class Progress(BaseModel):
    visits: int = 0


@persist(SQLiteFlowPersistence(str(folder / "lesson01.db")))
class Counter(Flow[Progress]):
    @start()
    def visit(self):
        self.state.visits += 1

    @router(visit)
    def route(self):
        return "repeat" if self.state.visits > 1 else "first"

    @listen("first")
    def welcome(self):
        return "First run"

    @listen("repeat")
    def again(self):
        return "Welcome back"


if __name__ == "__main__":
    first = Counter()
    print(first.kickoff())
    second = Counter()
    print(second.kickoff(inputs={"id": first.state.id}))
    print("Saved visits =", second.state.visits)
    assert second.state.visits == 2
