"""Connect a glaip-sdk agent to the shared authenticated HTTP MCP server."""

from __future__ import annotations


from glaip_sdk import Agent, MCP
from glaip_sdk.models import Model

from shared.config import MOCK_MCP_URL, load_example_environment, require_environment_variable


def main() -> None:
    """Run a query using the mock web-search MCP."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )
    token = require_environment_variable("MOCK_MCP_TOKEN")

    web_search = MCP(
        name="mock-web-search",
        description="Search deterministic mock web results for research examples.",
        transport="http",
        config={"url": MOCK_MCP_URL},
        authentication={"type": "bearer-token", "token": token},
    )
    agent = Agent(
        name="mcp-example",
        instruction="Use the mock web search MCP and summarize its results.",
        model=model,
        mcps=[web_search],
    )
    print(agent.run("Search mock sources about hybrid retrieval for RAG.", local=True))


if __name__ == "__main__":
    main()
