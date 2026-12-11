"""Research subagent definition for gl-agent / DeepAgents."""

from __future__ import annotations

from typing import Any

from shared.tools.knowledge_base import KnowledgeBaseSearchTool


def build_research_agent(*, model: str) -> dict[str, Any]:
    """Build a DeepAgents subagent with the shared mock knowledge-base tool."""
    return {
        "name": "research-agent",
        "description": "Find evidence using the mock knowledge base.",
        "system_prompt": (
            "Use knowledge_base_search to find evidence. Synthesize only retrieved "
            "evidence. Return the question, concise findings, limitations, and each "
            "source's title, URL, and source type. Identify all sources as mock fixtures."
        ),
        "model": model,
        "tools": [KnowledgeBaseSearchTool()],
    }
