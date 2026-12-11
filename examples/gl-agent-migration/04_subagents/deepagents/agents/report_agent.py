"""Report-writing subagent specification for DeepAgents."""

from __future__ import annotations

from typing import Any


def build_report_agent(*, model: str) -> dict[str, Any]:
    """Build a report writer with its format instructions in the prompt."""
    return {
        "name": "report-agent",
        "description": (
            "Write a cited Markdown report from the research agent's findings."
        ),
        "system_prompt": (
            "Use only research and source details from research-agent. Return a "
            "Markdown report with sections Summary, Findings, Limitations, and "
            "Sources. Cite each finding using the exact title and URL provided. "
            "Do not add unsupported claims or invent citations."
        ),
        "model": model,
    }
