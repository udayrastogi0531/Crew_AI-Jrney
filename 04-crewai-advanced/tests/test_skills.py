import asyncio

import pytest

from labs.l07_mcp import consult
from labs.l08_memory import exercise as memory_demo
from labs.l09_parallel import batch
from labs.l10_training import DURATION, SOURCE
from labs.l10_training import exercise as train
from labs.vectors import embed


def test_mcp():
    result = asyncio.run(consult())
    assert result["tools"] == ["checklist", "eligibility"]
    assert result["decision"] == "shortlist"
    assert "resume" in result["checklist"]


def test_mcp_denies_backlog():
    assert asyncio.run(consult(backlog=True))["decision"] == "review"


def test_mcp_invalid():
    with pytest.raises(ValueError):
        asyncio.run(consult(cgpa=11))


def test_memory_lifecycle(tmp_path):
    report = memory_demo(tmp_path / "db")
    assert report["deleted_count"] == 1
    assert all(report.values()), report


def test_local_encoder():
    assert embed(["salary"])[0] == embed(["stipend"])[0]
    assert embed(["Python"])[0] != embed(["CSE"])[0]


def test_parallel_limit():
    result = asyncio.run(batch({str(i): (0.05, str(i)) for i in range(4)}, 2, 10))
    assert result["peak"] == 2
    assert result["results"] == {str(i): str(i) for i in range(4)}


def test_timeout():
    slow = asyncio.run(batch({"slow": (1, "unused")}, 1, 0.02))
    assert slow["results"]["slow"] == "TIMEOUT"


def test_invalid_limit():
    with pytest.raises(ValueError):
        asyncio.run(batch({}, 0))


@pytest.mark.parametrize(
    ("rule", "phrase"), [(SOURCE, "[orbit]"), (DURATION, "six months")]
)
def test_training(rule, phrase, tmp_path):
    report = train(rule, tmp_path)
    assert "write a one-line" in report["planned_task"]
    assert phrase not in report["before"] and phrase in report["after"]
    assert len(list(tmp_path.glob("*/comparison.json"))) == 1
