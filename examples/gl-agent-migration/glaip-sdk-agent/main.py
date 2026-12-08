"""Research coordinator example implemented with glaip-sdk."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv
from glaip_sdk import Agent

from agents.report_agent import build_report_agent
from agents.research_agent import build_research_agent


PROJECT_ROOT = Path(__file__).resolve().parents[1]
QUERY = (
    "Compare vector databases and relational databases for retrieval-augmented generation (RAG). "
    "Explain the tradeoffs and when a hybrid approach is useful."
)


def main() -> None:
    """Build the coordinator and run its hardcoded research request locally."""
    load_dotenv(PROJECT_ROOT / ".env")
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY in examples/gl-agent-migration/.env before running.")
    if not os.getenv("MOCK_MCP_TOKEN"):
        raise SystemExit("Set MOCK_MCP_TOKEN in examples/gl-agent-migration/.env before running.")

    model = os.getenv("OPENAI_MODEL", "openai/gpt-4.1-mini")
    research_agent = build_research_agent(model=model, token=os.environ["MOCK_MCP_TOKEN"])
    report_agent = build_report_agent(model=model)

    coordinator = Agent(
        name="research-coordinator",
        description="Coordinate evidence gathering and Markdown report writing.",
        instruction=(
            "You coordinate a two-step research workflow. First delegate the "
            "user's full request to research-agent and wait for its evidence. Then "
            "give that evidence and the original request to report-agent. Return "
            "the report-agent's Markdown without a preface. If research returns "
            "insufficient evidence, make that clear in the report."
        ),
        model=model,
        agents=[research_agent, report_agent],
    )

    result = coordinator.run(QUERY, local=True, verbose=True)
    print(result)


if __name__ == "__main__":
    main()
