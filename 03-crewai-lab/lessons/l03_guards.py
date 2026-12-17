"""Try valid JSON, an unsupported citation and a valid citation."""

from app.guards import render
from app.knowledge import Handbook
from app.models import Selection

if __name__ == "__main__":
    evidence = Handbook().find("stipend")
    for raw in ['{"ids":[]}', '{"ids":["salary_999"]}', '{"ids":["stipend"]}']:
        try:
            # Step 1 checks shape. Step 2 verifies actual evidence.
            selected = Selection.model_validate_json(raw)
            print("Schema passed", selected)
            print("Citation passed", render(selected, evidence))
        except ValueError as exc:
            print("Blocked", str(exc).splitlines()[0])
