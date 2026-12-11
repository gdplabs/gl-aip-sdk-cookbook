# GL Agent Capability Examples

This project demonstrates individual agent-building capabilities side by side
with `glaip-sdk`, `gl-agent`, and direct DeepAgents. Each numbered folder focuses
on one capability; reusable fixtures and assets live in `shared/`.

| Folder | Capability | Shared components used |
| --- | --- | --- |
| `01_agent_definition/` | Minimal agent definition and run | — |
| `02_custom_tools/` | Attach a custom knowledge-base tool | `shared/tools/knowledge_base.py` |
| `03_tool_configuration/` | Set a per-tool result cap | Shared knowledge-base tool |
| `04_subagents/` | Coordinate research and report-writing subagents | Shared knowledge-base tool |
| `05_skills/` | Apply the Markdown report-format skill | `shared/skills/research-report-format/` |
| `06_mcp_integrations/` | Connect to an authenticated HTTP MCP server | `shared/mcp_servers/mock_web_search.py` |

Each numbered folder has `glaip_sdk/`, `gl_agent/`, and `deepagents/`
subfolders containing its own `main.py`. The latter calls
`deepagents.create_deep_agent` directly. The subagent examples keep each
implementation's subagent definitions in its local `agents/` folder.

## Setup

Use Python 3.12 or 3.13. From this directory:

```bash
cp .env.example .env
# Set OPENAI_API_KEY and choose the model values if needed.
# MOCK_MCP_TOKEN is a pre-shared local demo token, not an OAuth login flow.
uv sync --extra gl-agent
```

Run any example from this directory. The `PYTHONPATH=.` prefix makes the
`shared` package importable from each numbered folder:

```bash
PYTHONPATH=. uv run python 01_agent_definition/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent python 01_agent_definition/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent python 01_agent_definition/deepagents/main.py
```

Replace the paths above to run a different capability. The GLAIP SDK uses
`OPENAI_MODEL` (`openai/gpt-4.1-mini` by default); gl-agent uses
`GL_AGENT_OPENAI_MODEL`; direct DeepAgents uses `DEEPAGENTS_OPENAI_MODEL` when
set, otherwise it falls back to `GL_AGENT_OPENAI_MODEL`.

## Run examples that use MCP

The mock MCP server returns fixed results and does not access the public
internet. Start it in one terminal from this directory:

```bash
PYTHONPATH=. uv run python shared/mcp_servers/mock_web_search.py
```

In another terminal, run `06_mcp_integrations`:

```bash
PYTHONPATH=. uv run python 06_mcp_integrations/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent python 06_mcp_integrations/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent python 06_mcp_integrations/deepagents/main.py
```

The GLAIP SDK example attaches an `MCP` definition to the agent. Both
DeepAgents-based examples use `MultiServerMCPClient` to discover LangChain tools
from the same Streamable HTTP server.

## Run the subagent example

The subagent example needs only the OpenAI key; it uses the shared mock
knowledge-base tool and does not start an MCP server:

```bash
PYTHONPATH=. uv run python 04_subagents/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent python 04_subagents/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent python 04_subagents/deepagents/main.py
```

## What the examples show

- **Agent definition:** `glaip_sdk.Agent` with `instruction`,
  `gl_agent.Agent` with `system_prompt`, and `deepagents.create_deep_agent`
  called directly.
- **Custom tools:** the same LangChain `BaseTool` implementation is reused.
- **Tool configuration:** GLAIP sets `max_results_cap` through `tool_configs`;
  both DeepAgents-based examples set it on the tool instance. All three enforce
  the cap even when the model asks for more results.
- **Subagents:** each coordinator delegates evidence gathering to a research
  agent using the shared knowledge-base tool, then passes its evidence to a
  report agent. The Markdown format instructions are inline in the report
  agent's prompt.
- **Skills:** GLAIP loads the Markdown skill with `Skill.from_path`; both
  DeepAgents-based examples read it through a filesystem backend.
- **MCP:** all three connect to one shared bearer-protected mock server.

For both DeepAgents-based skill examples, `FilesystemBackend` is rooted at
`shared/` in virtual mode. The model can read the shared skill without shell
access. The existing `gl-agent` optional dependency includes `deepagents`, so
the direct DeepAgents examples use the same `--extra gl-agent` install.
