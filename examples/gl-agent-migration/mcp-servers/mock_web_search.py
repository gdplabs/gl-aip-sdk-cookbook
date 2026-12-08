"""Streamable HTTP MCP server with deterministic mock web search results."""

from __future__ import annotations

import hmac
import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from mcp.server.fastmcp import FastMCP
from pydantic import AnyHttpUrl


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MCP_URL = "http://127.0.0.1:8000/mcp"
MCP_SCOPE = "web-search:read"

load_dotenv(PROJECT_ROOT / ".env")
MOCK_MCP_TOKEN = os.getenv("MOCK_MCP_TOKEN", "")
if not MOCK_MCP_TOKEN:
    raise SystemExit("Set MOCK_MCP_TOKEN in examples/gl-agent-migration/.env before starting the MCP server.")


class StaticTokenVerifier:
    """Validate the single pre-shared token used by this local demo server."""

    async def verify_token(self, token: str) -> AccessToken | None:
        """Return token metadata only when the configured demo token matches."""
        if not hmac.compare_digest(token, MOCK_MCP_TOKEN):
            return None
        return AccessToken(
            token=token,
            client_id="research-coordinator",
            scopes=[MCP_SCOPE],
            resource=MCP_URL,
        )


server = FastMCP(
    "mock-web-search",
    token_verifier=StaticTokenVerifier(),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl("https://auth.example.test"),
        resource_server_url=AnyHttpUrl(MCP_URL),
        required_scopes=[MCP_SCOPE],
    ),
)

MOCK_RESULTS = [
    {
        "title": "Vector search and relational data in RAG (mock result)",
        "snippet": (
            "A mock overview of combining semantic similarity search with structured "
            "filters and relational data management."
        ),
        "tags": ["vector", "relational", "database", "rag", "hybrid", "search"],
        "url": "https://web.example.test/articles/vector-and-relational-rag",
    },
    {
        "title": "Retrieval evaluation checklist (mock result)",
        "snippet": (
            "A mock checklist covering relevance, recall, latency, corpus quality, "
            "and operational cost when comparing retrieval strategies."
        ),
        "tags": ["retrieval", "evaluation", "recall", "latency", "rag", "quality"],
        "url": "https://web.example.test/guides/retrieval-evaluation",
    },
    {
        "title": "Hybrid search design notes (mock result)",
        "snippet": (
            "A mock note on using semantic retrieval and exact-term search together "
            "when queries include both concepts and identifiers."
        ),
        "tags": ["hybrid", "semantic", "keyword", "exact", "search", "retrieval"],
        "url": "https://web.example.test/notes/hybrid-search-design",
    },
]


@server.tool()
def web_search(query: str, max_results: int = 3) -> str:
    """Search deterministic mock web results by matching query terms."""
    terms = set(re.findall(r"[a-z0-9]+", query.lower()))
    ranked = sorted(
        MOCK_RESULTS,
        key=lambda result: len(terms.intersection(result["tags"])),
        reverse=True,
    )
    results = [
        {
            "title": result["title"],
            "snippet": result["snippet"],
            "url": result["url"],
            "source_type": "mock web search",
        }
        for result in ranked[: max(1, min(max_results, 5))]
    ]
    return json.dumps({"mock": True, "query": query, "results": results}, indent=2)


if __name__ == "__main__":
    server.run(transport="streamable-http")
