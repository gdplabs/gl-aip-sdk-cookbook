"""Research subagent definition for the gl-agent example."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from langchain_core.tools import BaseTool

from tools.knowledge_base import KnowledgeBaseSearchTool


def build_research_agent(*, model: str, web_search_tools: Sequence[BaseTool]) -> dict[str, Any]:
    """Create a DeepAgents subagent with mock knowledge and web search tools."""
    return {
        "name": "research-agent",
        "description": "Find evidence using the mock knowledge base and mock web search MCP.",
        "system_prompt": (
            "You are the research specialist. For every request, use both the "
            "knowledge_base_search tool and the mock web_search MCP. Synthesize "
            "the retrieved evidence without adding unsupported claims. Return the "
            "original question, concise findings, limitations, and every source's "
            "title, URL, and source type so the report agent can cite them. "
            "The tools return mock fixtures; describe them as mock sources."
        ),
        "model": model,
        "tools": [KnowledgeBaseSearchTool(max_results_cap=2), *web_search_tools],
    }
