"""Never spend credits in tests, even when a local .env enables Groq."""

import os
import tempfile
from pathlib import Path

sandbox = tempfile.TemporaryDirectory()
os.environ.update(
    LAB_MODE="offline", LAB_TOKEN="", LAB_DB=str(Path(sandbox.name) / "test.db")
)
