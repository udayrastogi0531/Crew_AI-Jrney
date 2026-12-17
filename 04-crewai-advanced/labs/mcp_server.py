"""FastMCP child process. stdout protocol ke liye reserved hai."""

from typing import Literal

from mcp.server.fastmcp import FastMCP

server = FastMCP("Campus demo")


@server.tool()
def eligibility(cgpa: float, branch: Literal["CSE", "IT", "ECE"], backlog: bool) -> str:
    """Return the result of a fictional shortlist rule."""
    if not 0 <= cgpa <= 10:
        raise ValueError("CGPA must lie between 0 and 10")
    eligible = cgpa >= 7 and branch in ("CSE", "IT") and not backlog
    return "shortlist" if eligible else "review"


@server.tool()
def checklist() -> str:
    """Documents to carry for the fictional interview."""
    return "College ID, latest marksheet and resume"


if __name__ == "__main__":
    server.run(transport="stdio")
