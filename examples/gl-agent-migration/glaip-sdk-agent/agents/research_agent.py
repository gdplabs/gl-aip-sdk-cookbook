"""Research subagent definition for the glaip-sdk example."""

from __future__ import annotations

from glaip_sdk import Agent, MCP

from tools.knowledge_base import KnowledgeBaseSearchTool


MOCK_MCP_URL = "http://127.0.0.1:8000/mcp"


def build_research_agent(*, model: str, token: str) -> Agent:
    """Create a researcher with mock knowledge-base and web-search sources."""
    web_search_mcp = MCP(
        name="mock-web-search",
        description="Search a fixed set of mock web results for research examples.",
        transport="http",
        config={"url": MOCK_MCP_URL},
        authentication={"type": "bearer-token", "token": token},
    )

    return Agent(
        name="research-agent",
        description="Find evidence using the mock knowledge base and mock web search MCP.",
        instruction=(
            "You are the research specialist. For every request, use both the "
            "knowledge_base_search tool and the mock web_search MCP. Synthesize "
            "the retrieved evidence without adding unsupported claims. Return the "
            "original question, concise findings, limitations, and every source's "
            "title, URL, and source type so the report agent can cite them. "
            "The tools return mock fixtures; describe them as mock sources."
        ),
        model=model,
        tools=[KnowledgeBaseSearchTool],
        tool_configs={KnowledgeBaseSearchTool: {"max_results_cap": 2}},
        mcps=[web_search_mcp],
    )
