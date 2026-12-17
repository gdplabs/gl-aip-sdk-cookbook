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
| `13_tool_output_eviction/` | Find a record inside an oversized tool result | `shared/tools/large_order_search.py` |
| `14_artifacts/` | Return a generated report as an artifact and print it | — |
| `15_pii_masking/` | Mask PII in agent interactions and restore values for the final reply | `shared/tools/mock_contact_lookup.py` |
| `16_a2ui/` | Generate and retrieve a structured A2UI response | — |
| `17_human_in_the_loop/` | Pause a sensitive tool call, wait for a decision, and resume after approval | `shared/tools/mock_send_email.py` |

The examples generally have `glaip_sdk/`, `gl_agent/`, and `deepagents/`
subfolders containing their own `main.py`. The `deepagents/` examples call
`deepagents.create_deep_agent` directly. The subagent examples keep each
implementation's subagent definitions in its local `agents/` folder.

## Setup

Use Python 3.12 or 3.13. From this directory, prepare the environment and
install the example dependencies:

```bash
cp .env.example .env
# Set OPENROUTER_API_KEY in .env.
uv sync --extra gl-agent --extra openrouter --extra pii-masking --extra a2ui
```

This installs the optional packages used by the gl-agent and DeepAgents,
OpenRouter, PII-masking, and GL Agent A2UI examples. The GLAIP SDK A2UI extra
uses an incompatible `a2ui-agent-sdk` version; switch to it with
`uv sync --extra glaip-a2ui` when preparing to run that example.

Set `OPENROUTER_MODEL` to change the model used by the provider-routing and
fallback examples. Set `NER_API_URL` and `NER_API_KEY` to run the GL Agent
PII-masking example. `MOCK_MCP_TOKEN` is a shared local demo token.

## Run an example

From this directory, use the same command pattern for any framework and
capability. The `PYTHONPATH=.` prefix makes the shared fixtures importable:

```bash
PYTHONPATH=. uv run python <capability>/<framework>/main.py
```

For example:

```bash
PYTHONPATH=. uv run python 01_agent_definition/gl_agent/main.py
```

The run command does not need extras; dependencies are selected when running
`uv sync`. For examples that use MCP, start the mock server in a separate
terminal first:

```bash
PYTHONPATH=. uv run python shared/mcp_servers/mock_web_search.py
```

Then run the agent from another terminal using the same command pattern and a
script under `06_mcp_integrations/`.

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
- **Tool-output eviction:** GLAIP SDK uses its filesystem middleware to save
  oversized tool results automatically; gl-agent adds
  `ToolOutputFormatterMiddleware` so its saved result can be paged by lines.
- **Artifacts:** GLAIP SDK exposes tool-generated files in the traced run's
  final event; the direct DeepAgents example uses GL Agent's
  `ToolArtifact` and `ArtifactCallbackHandler` to retrieve and print its file.
- **PII masking:** GLAIP SDK enables local masking through `enable_pii`; GL
  Agent uses `PrivacyMiddleware` and a GDPLabs remote NER recognizer in its
  `TextAnalyzer`.
- **A2UI:** GLAIP SDK enables A2UI through `agent_config` and reads it from
  local run event metadata; GL Agent adds `A2UIMiddleware` to a local
  DeepAgents agent and reads the final message metadata.

For both DeepAgents-based skill examples, `FilesystemBackend` is rooted at
`shared/` in virtual mode. The model can read the shared skill without shell
access. The existing `gl-agent` optional dependency includes `deepagents`, so
the direct DeepAgents examples use the same `--extra gl-agent` install.
