"""Attach the shared Markdown report-format skill to DeepAgents directly."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from langchain_core.messages import HumanMessage

from shared.config import (
    SHARED_ROOT,
    load_example_environment,
    require_environment_variable,
)


SAMPLE_EVIDENCE = (
    "Topic: hybrid retrieval for RAG. Evidence: combining semantic vector retrieval "
    "with keyword search can improve coverage for conceptual and exact-term queries. "
    "Source title: Hybrid retrieval patterns for RAG (mock note). "
    "Source URL: https://knowledge.example.test/rag/hybrid-retrieval. "
    "Source type: mock knowledge base."
)


def main() -> None:
    """Write a report from supplied evidence using the shared skill."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )

    agent = create_deep_agent(
        model=model,
        name="skills-example",
        system_prompt=(
            "Write a Markdown report from the supplied evidence. "
            "Follow the attached skill exactly."
        ),
        backend=FilesystemBackend(root_dir=SHARED_ROOT, virtual_mode=True),
        skills=["/skills"],
    )
    result = agent.invoke({"messages": [HumanMessage(content=SAMPLE_EVIDENCE)]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
