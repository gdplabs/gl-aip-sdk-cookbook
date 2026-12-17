"""Attach the shared mock knowledge-base tool to a DeepAgents graph."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from langchain_core.messages import HumanMessage

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


QUERY = "What do the mock notes say about hybrid retrieval for RAG?"


def main() -> None:
    """Run a research question against the custom tool."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )

    agent = create_deep_agent(
        model=model,
        name="custom-tool-example",
        system_prompt=(
            "Use knowledge_base_search to find mock evidence, then summarize it."
        ),
        tools=[KnowledgeBaseSearchTool()],
    )
    result = agent.invoke({"messages": [HumanMessage(content=QUERY)]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
