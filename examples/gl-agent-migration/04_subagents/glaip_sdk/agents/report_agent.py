"""Report-writing subagent definition for glaip-sdk."""

from __future__ import annotations

from glaip_sdk import Agent
from glaip_sdk.models import Model


def build_report_agent(*, model: Model) -> Agent:
    """Build a report writer with its format instructions in the prompt."""
    return Agent(
        name="report-agent",
        description="Write a cited Markdown report from the research agent's findings.",
        instruction=(
            "Use only research and source details from research-agent. Return a "
            "Markdown report with sections Summary, Findings, Limitations, and "
            "Sources. Cite each finding using the exact title and URL provided. "
            "Do not add unsupported claims or invent citations."
        ),
        model=model,
    )
