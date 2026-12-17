"""Set the mock knowledge-base tool's cap with glaip-sdk tool_configs."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


def main() -> None:
    """Ask for five results; the per-tool configuration caps them at two."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    agent = Agent(
        name="tool-configuration-example",
        instruction=(
            "Call knowledge_base_search with max_results=5. Then report how many "
            "results the tool returned and summarize them."
        ),
        model=model,
        tools=[KnowledgeBaseSearchTool],
        tool_configs={KnowledgeBaseSearchTool: {"max_results_cap": 2}},
    )
    print(agent.run("Search the mock knowledge base for RAG database tradeoffs.", local=True))


if __name__ == "__main__":
    main()
