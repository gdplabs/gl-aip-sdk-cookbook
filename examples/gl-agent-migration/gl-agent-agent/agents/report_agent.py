"""Report-writing subagent definition for the gl-agent example."""

from __future__ import annotations

from typing import Any


REPORT_SKILLS_PATH = "/skills"


def build_report_agent(*, model: str) -> dict[str, Any]:
    """Create a report writer with the required DeepAgents Markdown skill."""
    return {
        "name": "report-agent",
        "description": "Write a cited Markdown research report in the required format.",
        "system_prompt": (
            "You are the report writer. Use only the research and source details "
            "provided by the research agent. Follow the attached "
            "research-report-format skill exactly. Do not add unsupported claims "
            "or invent citations. Return only the Markdown report."
        ),
        "model": model,
        "skills": [REPORT_SKILLS_PATH],
    }
