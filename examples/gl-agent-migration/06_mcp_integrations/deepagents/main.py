"""Connect a direct DeepAgents graph to the shared authenticated HTTP MCP server."""

from __future__ import annotations

import asyncio
import os

from deepagents import create_deep_agent
from langchain_core.messages import HumanMessage
from langchain_mcp_adapters.client import MultiServerMCPClient

from shared.config import (
    MOCK_MCP_URL,
    load_example_environment,
    require_environment_variable,
)


QUERY = "Search mock sources about hybrid retrieval for RAG."


async def main() -> None:
    """Load MCP tools and run a research query with a DeepAgents graph."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    token = require_environment_variable("MOCK_MCP_TOKEN")
    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )

    client = MultiServerMCPClient(
        {
            "mock-web-search": {
                "transport": "streamable_http",
                "url": MOCK_MCP_URL,
                "headers": {"Authorization": f"Bearer {token}"},
            }
        }
    )
    agent = create_deep_agent(
        model=model,
        name="mcp-example",
        system_prompt="Use the mock web search MCP and summarize its results.",
        tools=await client.get_tools(),
    )
    result = await agent.ainvoke({"messages": [HumanMessage(content=QUERY)]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
