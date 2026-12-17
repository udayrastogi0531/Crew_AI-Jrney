"""Small regression set for the offline retrieval policy."""

from app.flow import run_flow

CASES = [
    ("What is the deadline?", {"deadline"}),
    ("Stipend aur location?", {"stipend", "location"}),
    ("Paisa milega?", {"stipend"}),
    ("What documents should I bring?", {"documents"}),
    ("How many rounds?", {"rounds"}),
    ("Dress code?", set()),
    ("Bus route?", set()),
    ("Duration and skills?", {"duration", "skills"}),
]


def evaluate():
    rows = []
    for question, expected in CASES:
        run = run_flow(question, mode="offline")
        got = {p.id for p in run.evidence}
        status = "pending" if expected else "needs_info"
        good = got == expected and run.status == status
        rows.append((question, good, sum(e.ms for e in run.events)))
    return rows


if __name__ == "__main__":
    scores = evaluate()
    for q, ok, ms in scores:
        print("PASS" if ok else "FAIL", f"{ms:.1f} ms", q)
    count = sum(int(ok) for _, ok, _ in scores)
    print(f"Evidence set and route matched in {count}/{len(scores)} scripted cases.")
    raise SystemExit(count != len(scores))
