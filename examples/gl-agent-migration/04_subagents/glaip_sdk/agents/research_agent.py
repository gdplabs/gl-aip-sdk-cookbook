"""Research subagent definition for glaip-sdk."""

from __future__ import annotations

from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.tools.knowledge_base import KnowledgeBaseSearchTool


def build_research_agent(*, model: Model) -> Agent:
    """Build a research agent with the shared mock knowledge-base tool."""
    return Agent(
        name="research-agent",
        description="Find evidence using the mock knowledge base.",
        instruction=(
            "Use knowledge_base_search to find evidence. Synthesize only retrieved "
            "evidence. Return the question, concise findings, limitations, and each "
            "source's title, URL, and source type. Identify all sources as mock fixtures."
        ),
        model=model,
        tools=[KnowledgeBaseSearchTool],
    )
