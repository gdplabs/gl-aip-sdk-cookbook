"""Set a LangGraph recursion limit for a gl-agent run."""

from __future__ import annotations

import os

from gl_agent import Agent

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


QUERY = "Find the mock note about hybrid retrieval in RAG and summarize its main point."
RUN_CONFIG = {"recursion_limit": 20}


def main() -> None:
    """Run with a per-invocation cap on LangGraph steps."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    agent = Agent(
        name="execution-limits-example",
        model=model,
        system_prompt=(
            "Use knowledge_base_search to find mock evidence, then summarize the "
            "main point in one sentence."
        ),
        tools=[KnowledgeBaseSearchTool()],
    )

    result = agent.run_sync(QUERY, config=RUN_CONFIG)
    print(result.answer)


if __name__ == "__main__":
    main()
