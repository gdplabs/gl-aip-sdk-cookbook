"""A deterministic mock knowledge-base tool for both agent implementations."""

from __future__ import annotations

import json
import re
from typing import Any

from langchain_core.runnables import RunnableConfig
from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field


MOCK_DOCUMENTS: list[dict[str, Any]] = [
    {
        "title": "Hybrid retrieval patterns for RAG (mock note)",
        "summary": (
            "Combining semantic vector retrieval with keyword search can improve "
            "coverage when a question includes both conceptual language and exact terms."
        ),
        "tags": ["hybrid", "retrieval", "rag", "vector", "keyword", "search"],
        "url": "https://knowledge.example.test/rag/hybrid-retrieval",
    },
    {
        "title": "Choosing storage for retrieval workloads (mock note)",
        "summary": (
            "Vector indexes are designed for nearest-neighbor similarity search. "
            "Relational databases provide transactions, constraints, and familiar "
            "filtering, and some also support vector indexes."
        ),
        "tags": ["vector", "database", "relational", "storage", "index", "rag"],
        "url": "https://knowledge.example.test/rag/storage-tradeoffs",
    },
    {
        "title": "Evaluating retrieval quality (mock note)",
        "summary": (
            "Compare retrieval approaches on representative queries and inspect "
            "relevance, recall, latency, and operational complexity. Results depend "
            "on the corpus and workload."
        ),
        "tags": ["evaluation", "quality", "recall", "latency", "retrieval", "rag"],
        "url": "https://knowledge.example.test/rag/evaluation-checklist",
    },
]

STOP_WORDS = {"a", "an", "and", "for", "in", "of", "on", "the", "to", "vs", "what", "when", "with"}


class KnowledgeBaseSearchInput(BaseModel):
    """Input schema for mock knowledge-base search."""

    query: str = Field(description="Research topic or question to search for")
    max_results: int = Field(default=3, ge=1, le=5, description="Maximum number of mock documents to return")


class KnowledgeBaseSearchConfig(BaseModel):
    """Agent-level configuration for the GLAIP SDK tool-config example."""

    max_results_cap: int = Field(
        default=5,
        ge=1,
        le=5,
        description="Hard cap on the number of mock documents this tool can return",
    )


class KnowledgeBaseSearchTool(BaseTool):
    """Search fixed mock documents ranked by simple tag overlap."""

    name: str = "knowledge_base_search"
    description: str = "Search the mock knowledge base for evidence relevant to a research question."
    args_schema: type[BaseModel] = KnowledgeBaseSearchInput
    # GLAIP SDK reads this schema to provide Agent.tool_configs to each invocation.
    tool_config_schema: type[BaseModel] = KnowledgeBaseSearchConfig
    # DeepAgents examples can instead configure this value on the tool instance.
    max_results_cap: int = Field(default=5, ge=1, le=5, exclude=True)

    def _run(
        self,
        query: str,
        max_results: int = 3,
        config: RunnableConfig | None = None,
        **_: Any,
    ) -> str:
        """Return mock documents, respecting agent config or the instance cap."""
        terms = {
            term
            for term in re.findall(r"[a-z0-9]+", query.lower())
            if term not in STOP_WORDS
        }
        ranked = sorted(
            MOCK_DOCUMENTS,
            key=lambda document: len(terms.intersection(document["tags"])),
            reverse=True,
        )

        get_tool_config = getattr(self, "get_tool_config", None)
        tool_config = get_tool_config(config) if callable(get_tool_config) else None
        result_cap = tool_config.max_results_cap if tool_config else self.max_results_cap
        result_limit = min(max_results, result_cap)
        results = [
            {
                "title": document["title"],
                "summary": document["summary"],
                "url": document["url"],
                "source_type": "mock knowledge base",
            }
            for document in ranked[:result_limit]
        ]
        return json.dumps({"mock": True, "query": query, "results": results}, indent=2)
