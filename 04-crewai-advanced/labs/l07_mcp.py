"""Discover two real local MCP tools using CrewAI's client."""

import asyncio
import sys

from crewai.mcp.client import MCPClient
from crewai.mcp.transports.stdio import StdioTransport

from . import ROOT
from .common import PracticeLLM, make_crew


async def consult(cgpa=7.8, branch="CSE", backlog=False):
    # sys.executable ensures child process bhi same venv use kare.
    transport = StdioTransport(
        command=sys.executable, args=[str(ROOT / "labs/mcp_server.py")]
    )
    async with MCPClient(transport, connect_timeout=25, max_retries=1) as client:
        names = {tool["name"] for tool in await client.list_tools()}
        if not {"eligibility", "checklist"}.issubset(names):
            raise RuntimeError("Required tools not found")
        # Sirf known tools call karo. No shell command or arbitrary path from input.
        result = await client.call_tool_result(
            "eligibility", {"cgpa": cgpa, "branch": branch, "backlog": backlog}
        )
        if result.is_error:
            raise ValueError("Invalid student details")
        docs = await client.call_tool_result("checklist", {})
        if docs.is_error:
            raise RuntimeError("Checklist failed")
        return {
            "tools": sorted(names),
            "decision": result.content,
            "checklist": docs.content,
        }


async def demo():
    facts = await consult()
    print("MCP payload", facts)
    summary = f"{facts['decision']} | Bring {facts['checklist']}"
    crew = make_crew(
        "Campus advisor",
        f"Summarize these MCP facts {facts}",
        PracticeLLM(model="lab", response=summary),
    )
    return (await crew.kickoff_async()).raw


if __name__ == "__main__":
    print(asyncio.run(demo()))
