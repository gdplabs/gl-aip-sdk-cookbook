# Mock Web Search MCP

`mock_web_search.py` is a Streamable HTTP MCP server shared by the glaip-sdk
and gl-agent research subagents. It implements a `web_search` tool over a
fixed in-memory fixture set; it does not make internet requests. The server
validates a static bearer token from `MOCK_MCP_TOKEN`.

Start it with `uv run python mcp-servers/mock_web_search.py` from
`examples/gl-agent-migration`. It serves `http://127.0.0.1:8000/mcp`.
