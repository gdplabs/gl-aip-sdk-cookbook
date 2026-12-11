"""Attach the shared mock knowledge-base tool to a glaip-sdk agent."""

from __future__ import annotations

import os

from glaip_sdk import Agent

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


def main() -> None:
    """Run a research question against the custom tool."""
    load_example_environment()
    require_environment_variable("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "openai/gpt-4.1-mini")

    agent = Agent(
        name="custom-tool-example",
        instruction="Use knowledge_base_search to find mock evidence, then summarize it.",
        model=model,
        tools=[KnowledgeBaseSearchTool],
    )
    print(agent.run("What do the mock notes say about hybrid retrieval for RAG?", local=True))


if __name__ == "__main__":
    main()
