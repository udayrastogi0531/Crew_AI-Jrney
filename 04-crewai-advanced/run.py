"""Cross-platform terminal menu. No web service starts on its own."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABS = {
    "7": ("Local MCP tools", "labs.l07_mcp"),
    "8": ("Scoped CrewAI memory", "labs.l08_memory"),
    "9": ("Parallel crews and timeouts", "labs.l09_parallel"),
    "10": ("Agent planning and training", "labs.l10_training"),
    "11": ("Start metrics API on port 8011", "labs.l11_monitor"),
    "12": ("Vector RAG with Qdrant", "labs.l12_rag"),
}


def main():
    while True:
        print("\nCrewAI Advanced | fictional campus data | offline")
        for key, (title, _) in LABS.items():
            print(f"{key:>2}  {title}")
        choice = input("Lab 7-12, T for tests, Q to exit > ").strip().lower()
        if choice == "q":
            return
        if choice == "t":
            args = ["pytest", "-q", "--disable-warnings"]
        elif choice in LABS:
            args = [LABS[choice][1]]
            if (
                choice == "10"
                and input("Feedback 1=source / 2=duration > ").strip() == "2"
            ):
                args += ["--feedback", "duration"]
            if choice == "12":
                question = input(
                    "Question (Enter for Orbit stipend and location) > "
                ).strip()
                if question:
                    args += ["--", question]
            if choice == "11":
                print(
                    "Visit http://127.0.0.1:8011/docs after startup. Stop with Ctrl+C."
                )
        else:
            print("Select a number from 7 to 12.")
            continue
        try:
            code = subprocess.call([sys.executable, "-m", *args], cwd=ROOT)
            if code:
                print("Lab stopped. See the error above and docs/TROUBLESHOOTING.md.")
        except KeyboardInterrupt:
            print("Stopped.")


if __name__ == "__main__":
    main()
