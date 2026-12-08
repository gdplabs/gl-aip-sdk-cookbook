"""Research coordinator example implemented with gl-agent and DeepAgents."""

from __future__ import annotations

import asyncio
import os
from pathlib import Path

from deepagents.backends import FilesystemBackend
from dotenv import load_dotenv
from gl_agent import Agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from agents.report_agent import build_report_agent
from agents.research_agent import build_research_agent


PROJECT_ROOT = Path(__file__).resolve().parents[1]
AGENT_ROOT = Path(__file__).resolve().parent
MOCK_MCP_URL = "http://127.0.0.1:8000/mcp"
QUERY = (
    "Compare vector databases and relational databases for retrieval-augmented generation (RAG). "
    "Explain the tradeoffs and when a hybrid approach is useful."
)


def load_project_environment() -> None:
    """Load the shared example environment, including the earlier GLAIP location."""
    load_dotenv(PROJECT_ROOT / ".env")
    load_dotenv(PROJECT_ROOT / "glaip-sdk-agent" / ".env")


async def main() -> None:
    """Build the coordinator and run its hardcoded research request."""
    load_project_environment()
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY in examples/gl-agent-migration/.env before running.")

    token = os.getenv("MOCK_MCP_TOKEN")
    if not token:
        raise SystemExit("Set MOCK_MCP_TOKEN in examples/gl-agent-migration/.env before running.")

    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openai:gpt-4.1-mini")
    mcp_client = MultiServerMCPClient(
        {
            "mock-web-search": {
                "transport": "streamable_http",
                "url": MOCK_MCP_URL,
                "headers": {"Authorization": f"Bearer {token}"},
            }
        }
    )
    web_search_tools = await mcp_client.get_tools()

    coordinator = Agent(
        name="research-coordinator",
        model=model,
        backend=FilesystemBackend(root_dir=AGENT_ROOT, virtual_mode=True),
        system_prompt=(
            "Coordinate a two-step research workflow. First delegate the user's full request to "
            "research-agent and wait for its evidence. Then give that evidence and the original "
            "request to report-agent. Return only report-agent's Markdown. If research returns "
            "insufficient evidence, make that clear in the report."
        ),
        subagents=[
            build_research_agent(model=model, web_search_tools=web_search_tools),
            build_report_agent(model=model),
        ],
    )

    result = await coordinator.run(QUERY)
    print(result.answer)


if __name__ == "__main__":
    asyncio.run(main())
