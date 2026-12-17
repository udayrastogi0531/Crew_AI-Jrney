"""Compare fixed top-1 retrieval to a second search chosen by the planner."""

from app.flow import run_flow
from app.knowledge import Handbook

if __name__ == "__main__":
    q = "Stipend aur location kya hai?"
    baseline = Handbook().find(q, k=1)
    result = run_flow(q, mode="offline")
    print("One search:", [hit.id for hit in baseline])
    print("After planner:", [hit.id for hit in result.evidence])
    for event in result.events:
        print(event.step, event.detail)
    print(result.draft)
    assert len(result.evidence) == 2
