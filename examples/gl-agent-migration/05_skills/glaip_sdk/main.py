"""Attach the shared Markdown report-format skill to a glaip-sdk agent."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model
from glaip_sdk.skills import Skill

from shared.config import SHARED_ROOT, load_example_environment, require_environment_variable


REPORT_SKILL_PATH = SHARED_ROOT / "skills" / "research-report-format"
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
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    agent = Agent(
        name="skills-example",
        instruction="Write a Markdown report from the supplied evidence. Follow the attached skill exactly.",
        model=model,
        skills=[Skill.from_path(str(REPORT_SKILL_PATH))],
    )
    print(agent.run(SAMPLE_EVIDENCE, local=True))


if __name__ == "__main__":
    main()
