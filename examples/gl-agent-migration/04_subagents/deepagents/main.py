"""Coordinate research and report-writing subagents with DeepAgents directly."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from langchain_core.messages import HumanMessage

from agents.report_agent import build_report_agent
from agents.research_agent import build_research_agent
from shared.config import load_example_environment, require_environment_variable


QUERY = (
    "Compare vector databases and relational databases for retrieval-augmented "
    "generation (RAG). "
    "Explain the tradeoffs and when a hybrid approach is useful."
)


def main() -> None:
    """Run a coordinator that delegates research, then report writing."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )

    coordinator = create_deep_agent(
        model=model,
        name="research-coordinator",
        system_prompt=(
            "Coordinate a two-step workflow. Delegate the original request to "
            "research-agent, then pass its evidence to report-agent. Return only "
            "the report agent's Markdown. State limitations when evidence is missing."
        ),
        subagents=[
            build_research_agent(model=model),
            build_report_agent(model=model),
        ],
    )
    result = coordinator.invoke({"messages": [HumanMessage(content=QUERY)]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
