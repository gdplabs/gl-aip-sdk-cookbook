"""Coordinate research and report-writing subagents with glaip-sdk."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model

from agents.report_agent import build_report_agent
from agents.research_agent import build_research_agent
from shared.config import load_example_environment, require_environment_variable


QUERY = (
    "Compare vector databases and relational databases for retrieval-augmented generation (RAG). "
    "Explain the tradeoffs and when a hybrid approach is useful."
)


def main() -> None:
    """Run a coordinator that delegates research, then report writing."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    coordinator = Agent(
        name="research-coordinator",
        description="Coordinate evidence gathering and Markdown report writing.",
        instruction=(
            "Coordinate a two-step workflow. Delegate the original request to "
            "research-agent, then pass its evidence to report-agent. Return only "
            "the report agent's Markdown. State limitations when evidence is missing."
        ),
        model=model,
        agents=[
            build_research_agent(model=model),
            build_report_agent(model=model),
        ],
    )
    print(coordinator.run(QUERY, local=True, verbose=True))


if __name__ == "__main__":
    main()
