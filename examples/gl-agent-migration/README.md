# GL Agent Migration Examples

This folder compares building the same research coordinator with `glaip-sdk`
and `gl-agent`. The implementations are in `glaip-sdk-agent/` and
`gl-agent-agent/`.

Each implementation has a coordinator in its `main.py` and two subagents in
its `agents/` folder:

- **Research agent** retrieves fixture-backed knowledge base entries and calls
  a mock web search MCP server.
- **Report agent** turns the research into a report using the local
  `research-report-format` skill.

The MCP server returns fixed sample results and does not access the public
internet. Its shared bearer token is configured in `.env.example`; the OpenAI
API key is the only external service credential needed.

## Run the glaip-sdk example

Use Python 3.12 or 3.13. From this directory:

```bash
cp .env.example .env
# Set OPENAI_API_KEY; keep MOCK_MCP_TOKEN the same for the server and agent.
# OPENAI_MODEL configures glaip-sdk; GL_AGENT_OPENAI_MODEL uses provider:model syntax.
uv sync
```

Start the mock MCP server in one terminal:

```bash
uv run python mcp-servers/mock_web_search.py
```

Then run the coordinator in another terminal:

```bash
uv run python glaip-sdk-agent/main.py
```

The research question is hardcoded in `main.py`. The example uses
`Agent.run(local=True)` and a bearer-protected HTTP MCP server, so it runs in
the local glaip-sdk runtime and does not need AIP server credentials. The model
request still uses the OpenAI API. The MCP token is a pre-shared demo token; it
is not an OAuth login flow.

## Run the gl-agent example

Install the optional gl-agent dependencies from this directory:

```bash
uv sync --extra gl-agent
```

Start the same mock MCP server in one terminal:

```bash
uv run --extra gl-agent python mcp-servers/mock_web_search.py
```

Then run the coordinator in another terminal:

```bash
uv run --extra gl-agent python gl-agent-agent/main.py
```

The `gl-agent-agent` implementation wraps a DeepAgents graph with
`gl_agent.Agent`. Its coordinator delegates to the research and report
subagents; the report subagent loads the same Markdown format skill as the
glaip-sdk example. Both implementations use the fixture-backed knowledge base
tool and the authenticated Streamable HTTP MCP server. The `gl-agent-binary`
package is pinned to the currently published pre-release.

The gl-agent example uses DeepAgents' `FilesystemBackend`, rooted at
`gl-agent-agent/`, to load the skill from disk. Its file tools are limited to
that root in virtual mode; the example does not grant shell execution.

Both implementations cap knowledge-base results at two. The glaip-sdk
research agent sets `max_results_cap` through `Agent.tool_configs`; the
gl-agent research subagent configures it on the `KnowledgeBaseSearchTool`
instance before adding that instance to `tools`. In both cases, the tool
enforces the cap even if the model requests more results.

## Layout

```text
gl-agent-migration/
├── glaip-sdk-agent/       # glaip-sdk implementation
│   ├── agents/            # research and report subagents
│   └── main.py            # coordinator and hardcoded sample query
├── gl-agent-agent/        # gl-agent / DeepAgents implementation
│   ├── agents/            # research and report subagents
│   ├── skills/            # report-format skill
│   └── main.py            # coordinator and hardcoded sample query
├── mcp-servers/           # mock MCP server(s) shared by both implementations
├── .env.example
└── pyproject.toml
```
