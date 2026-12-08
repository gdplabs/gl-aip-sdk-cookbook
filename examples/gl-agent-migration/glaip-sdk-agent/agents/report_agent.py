"""Report-writing subagent definition for the glaip-sdk example."""

from __future__ import annotations

from pathlib import Path

from glaip_sdk import Agent
from glaip_sdk.skills import Skill


REPORT_SKILL_PATH = Path(__file__).resolve().parents[1] / "skills" / "research-report-format"


def build_report_agent(*, model: str) -> Agent:
    """Create a report writer with the required Markdown-format skill."""
    return Agent(
        name="report-agent",
        description="Write a cited Markdown research report in the required format.",
        instruction=(
            "You are the report writer. Use only the research and source details "
            "provided by the research agent. Follow the attached "
            "research-report-format skill exactly. Do not add unsupported claims "
            "or invent citations. Return only the Markdown report."
        ),
        model=model,
        skills=[Skill.from_path(str(REPORT_SKILL_PATH))],
    )
