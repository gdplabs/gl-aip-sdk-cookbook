# Mock Web Search MCP Server

This Streamable HTTP MCP server returns deterministic fixture results and does
not query the public internet. `06_mcp_integrations/` reuses it from both SDK
examples.

Configure `MOCK_MCP_TOKEN` in the parent project's `.env`, then start the server
from `examples/gl-agent-migration/`:

```bash
PYTHONPATH=. uv run python shared/mcp_servers/mock_web_search.py
```

The server listens at `http://127.0.0.1:8000/mcp` and requires the configured
bearer token.
