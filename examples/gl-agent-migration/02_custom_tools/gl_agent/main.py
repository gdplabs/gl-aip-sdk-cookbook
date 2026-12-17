"""Attach the shared mock knowledge-base tool to a gl-agent."""

from __future__ import annotations

import os

from gl_agent import Agent

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


def main() -> None:
    """Run a research question against the custom tool."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    agent = Agent(
        name="custom-tool-example",
        model=model,
        system_prompt="Use knowledge_base_search to find mock evidence, then summarize it.",
        tools=[KnowledgeBaseSearchTool()],
    )
    result = agent.run_sync("What do the mock notes say about hybrid retrieval for RAG?")
    print(result.answer)


if __name__ == "__main__":
    main()
