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
| `07_conversational_history/` | Carry context across multiple turns | — |
| `08_execution_limits/` | Configure whole-run and graph-step limits | Shared knowledge-base tool |
| `09_custom_models/` | Pin an OpenRouter model to the Relace FP4 endpoint | — |
| `10_model_fallbacks/` | Fall back to another model when the primary model fails | — |
| `11_vision/` | Inspect an image through each framework's vision path | `shared/images/shared.jpeg` |
| `12_file_reading/` | Read a local text file with the filesystem tool | `shared/files/urban_tree_pilot.txt` |

The examples generally have `glaip_sdk/`, `gl_agent/`, and `deepagents/`
subfolders containing their own `main.py`. The `deepagents/` examples call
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

The OpenRouter provider-routing examples also need the OpenRouter integration
package. Add `--extra openrouter` when running them, and set
`OPENROUTER_API_KEY` and `OPENROUTER_MODEL` in `.env`.

```dotenv
OPENROUTER_API_KEY=your-openrouter-api-key
OPENROUTER_MODEL=deepseek/deepseek-v4.1-flash-1017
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

Run the OpenRouter provider-routing examples from this directory:

```bash
PYTHONPATH=. uv run --extra openrouter python 09_custom_models/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent --extra openrouter python 09_custom_models/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent --extra openrouter python 09_custom_models/deepagents/main.py
```

`OPENROUTER_MODEL` is the base model ID. The provider endpoint is configured
separately as `relace/fp4`: `ChatOpenRouter` receives it through
`openrouter_provider`, while GLAIP SDK passes the same OpenRouter `provider`
object through `Model.hyperparameters`. Setting `allow_fallbacks` to `False`
keeps the request on that endpoint; if it is unavailable, the request fails
instead of silently using a different provider. In the gl-agent sample, the
configured DeepAgents graph is wrapped with `Agent.from_graph`.

Run the model-fallback examples from this directory:

```bash
PYTHONPATH=. uv run --extra openrouter python 10_model_fallbacks/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent --extra openrouter python 10_model_fallbacks/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent --extra openrouter python 10_model_fallbacks/deepagents/main.py
```

These examples use `OPENROUTER_MODEL` as the primary model, pinned to
`relace/fp4`, and `openai/gpt-4.1-mini` through OpenRouter as the fallback.
DeepAgents and gl-agent add LangChain's `ModelFallbackMiddleware` to the graph;
GLAIP SDK receives the ordered list through `Agent(model=[...])`. Each approach
tries the fallback after an eligible primary model failure. The OpenRouter pin
keeps provider routing for the primary request separate from the agent-level
model fallback. See the [LangChain model fallback docs](https://docs.langchain.com/oss/python/langchain/middleware/built-in#model-fallback)
and [GLAIP SDK language model docs](https://github.com/GDP-ADMIN/glaip-sdk/blob/main/python/glaip-sdk/gitbook/guides/language-models.md#ordered-fallback-execution).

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

## Run the conversational history examples

Each script seeds one prior user/assistant exchange in `chat_history` and asks a
follow-up question:

```bash
PYTHONPATH=. uv run python 07_conversational_history/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent python 07_conversational_history/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent python 07_conversational_history/deepagents/main.py
```

The GLAIP SDK example passes prior messages through `chat_history`. The gl-agent
and DeepAgents examples include those messages in the invocation state. Each
call supplies its own history; no checkpoint or conversation storage is used.

## Run the execution-limit examples

These examples use the shared mock knowledge-base tool and run locally:

```bash
PYTHONPATH=. uv run python 08_execution_limits/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent python 08_execution_limits/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent python 08_execution_limits/deepagents/main.py
```

The GLAIP SDK example sets a 45-second whole-run timeout and `step_limit_config`
limits. The gl-agent and DeepAgents examples set LangGraph's `recursion_limit`
for each invocation. That graph-step cap is not a one-to-one match for GLAIP's
step count or delegation-depth limit, and it does not limit elapsed time.

## Run the vision examples

The examples read the JPEG image at `shared/images/shared.jpeg`. Run them with:

```bash
PYTHONPATH=. uv run python 11_vision/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent python 11_vision/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent python 11_vision/deepagents/main.py
```

The GLAIP SDK example registers the host file with `Agent.run(files=[...])`,
enables `read_image` with `agent_config={"vision": True}`, and sets
`filesystem=False` because this example does not need filesystem tools. The
`read_image` tool should receive the registered filename `shared.jpeg`, not the
file's absolute host path. The direct DeepAgents example gives
`FilesystemBackend` access to `shared/` and asks the agent to inspect
`/images/shared.jpeg` with `read_file`. The gl-agent example wraps the same
DeepAgents graph with `Agent.from_graph`.

## Run the file-reading examples

The examples all read `shared/files/urban_tree_pilot.txt` with `read_file`:

```bash
PYTHONPATH=. uv run python 12_file_reading/glaip_sdk/main.py
PYTHONPATH=. uv run --extra gl-agent python 12_file_reading/gl_agent/main.py
PYTHONPATH=. uv run --extra gl-agent python 12_file_reading/deepagents/main.py
```

GLAIP SDK uses `LocalDiskConfig` rooted at `shared/`; DeepAgents uses
`FilesystemBackend` rooted at the same folder. Both read the absolute virtual
path `/files/urban_tree_pilot.txt`. gl-agent wraps the same DeepAgents graph.
The GLAIP local disk filesystem keeps command execution disabled by default.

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
- **Conversational history:** GLAIP receives prior turns through `chat_history`;
  the two DeepAgents-based examples include them in the `messages` state.
- **Execution limits:** GLAIP configures a whole-run timeout and step limits;
  gl-agent and DeepAgents set a LangGraph recursion limit per invocation.
- **OpenRouter provider routing:** all three examples use the DeepSeek V4.1
  Flash 1017 model and pin requests to the Relace FP4 endpoint. GLAIP SDK puts
  the routing object in model hyperparameters; the DeepAgents-based examples
  pass it through `ChatOpenRouter`.
- **Model fallbacks:** GLAIP SDK uses an ordered model list; DeepAgents and
  gl-agent use `ModelFallbackMiddleware` on the DeepAgents graph.
- **Vision:** GLAIP SDK registers image attachments for its `read_image` tool;
  DeepAgents and gl-agent use the filesystem `read_file` tool to return image
  content to a vision-capable model.
- **File reading:** all three agents use `read_file` to read the same local
  text fixture and answer one question from its contents.

For both DeepAgents-based skill examples, `FilesystemBackend` is rooted at
`shared/` in virtual mode. The model can read the shared skill without shell
access. The existing `gl-agent` optional dependency includes `deepagents`, so
the direct DeepAgents examples use the same `--extra gl-agent` install.
