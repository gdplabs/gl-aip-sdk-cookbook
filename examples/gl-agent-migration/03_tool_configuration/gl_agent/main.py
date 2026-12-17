"""Set the mock knowledge-base tool's cap on its gl-agent tool instance."""

from __future__ import annotations

import os

from gl_agent import Agent

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


def main() -> None:
    """Ask for five results; the configured tool instance caps them at two."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    agent = Agent(
        name="tool-configuration-example",
        model=model,
        system_prompt=(
            "Call knowledge_base_search with max_results=5. Then report how many "
            "results the tool returned and summarize them."
        ),
        tools=[KnowledgeBaseSearchTool(max_results_cap=2)],
    )
    result = agent.run_sync("Search the mock knowledge base for RAG database tradeoffs.")
    print(result.answer)


if __name__ == "__main__":
    main()
