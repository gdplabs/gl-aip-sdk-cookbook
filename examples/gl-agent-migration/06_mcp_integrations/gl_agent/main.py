"""Connect a gl-agent to the shared authenticated HTTP MCP server."""

from __future__ import annotations

import asyncio
import os

from gl_agent import Agent
from langchain_mcp_adapters.client import MultiServerMCPClient

from shared.config import MOCK_MCP_URL, load_example_environment, require_environment_variable


async def main() -> None:
    """Load MCP tools and run a research question."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    token = require_environment_variable("MOCK_MCP_TOKEN")
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    client = MultiServerMCPClient(
        {
            "mock-web-search": {
                "transport": "streamable_http",
                "url": MOCK_MCP_URL,
                "headers": {"Authorization": f"Bearer {token}"},
            }
        }
    )
    agent = Agent(
        name="mcp-example",
        model=model,
        system_prompt="Use the mock web search MCP and summarize its results.",
        tools=await client.get_tools(),
    )
    result = await agent.run("Search mock sources about hybrid retrieval for RAG.")
    print(result.answer)


if __name__ == "__main__":
    asyncio.run(main())
