"""Configure the mock knowledge-base tool instance for DeepAgents."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from langchain_core.messages import HumanMessage

from shared.config import load_example_environment, require_environment_variable
from shared.tools.knowledge_base import KnowledgeBaseSearchTool


QUERY = "Search the mock knowledge base for RAG database tradeoffs."


def main() -> None:
    """Ask for five results; the configured tool instance caps them at two."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )

    agent = create_deep_agent(
        model=model,
        name="tool-configuration-example",
        system_prompt=(
            "Call knowledge_base_search with max_results=5. Then report how many "
            "results the tool returned and summarize them."
        ),
        tools=[KnowledgeBaseSearchTool(max_results_cap=2)],
    )
    result = agent.invoke({"messages": [HumanMessage(content=QUERY)]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
