"""Set local wall-clock and execution-step limits with glaip-sdk."""

from __future__ import annotations

import os

from glaip_sdk import Agent

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


QUERY = "Find the mock note about hybrid retrieval in RAG and summarize its main point."


def main() -> None:
    """Run with a whole-run deadline and step/delegation limits."""
    load_example_environment()
    require_environment_variable("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "openai/gpt-4.1-mini")

    agent = Agent(
        name="execution-limits-example",
        instruction=(
            "Use knowledge_base_search to find mock evidence, then summarize the "
            "main point in one sentence."
        ),
        model=model,
        tools=[KnowledgeBaseSearchTool],
        agent_config={
            "timeout_seconds": 45,
            "step_limit_config": {
                "max_steps": 12,
                "max_delegation_depth": 2,
            }
        },
    )

    print(agent.run(QUERY, local=True))


if __name__ == "__main__":
    main()
