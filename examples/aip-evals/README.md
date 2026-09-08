# AIP Evals - Evaluation Cookbook

This example contains native `gllm-evals` suites for an employee lookup agent
and a real email delivery agent.

The employee lookup suite runs in two execution modes:

- `01_local_eval.py` runs the agent with the local `aip-agents` runtime.
- `02_remote_eval.py` deploys the agent and runs it through the hosted AIP API.

Both scripts use the native `gllm-evals` workflow introduced in
`glaip-sdk>=0.8.57`:

1. Load a native suite from `data/`.
2. Materialize agent observations with `agent.create_eval_suites(...)`.
3. Evaluate the materialized suite with `gllm_evals.evaluate_suites(...)`.
4. Store the run with `JSONExperimentTracker` and print the result rows.

`03_email_custom_metric.py` is a separate local integration example. It uses
the SDK's `google_mail_send_email_tool` and a custom Python metric that reads
the recipient's real inbox independently of the agent response.

The employee directory is mocked and self-contained. The email example sends
a real message and requires a linked Google Mail integration through GL
Connectors.

## Prerequisites

- Python 3.12
- `uv`
- `OPENAI_API_KEY`

The remote example also requires `AIP_API_URL` and `AIP_API_KEY`.

The email example additionally requires `GL_CONNECTORS_BASE_URL`,
`GL_CONNECTORS_API_KEY`, `GL_CONNECTORS_USERNAME`,
`GL_CONNECTORS_PASSWORD`, and `EMAIL_EVAL_RECIPIENT`.

## Quickstart

```bash
uv sync
cp .env.example .env
# Fill in OPENAI_API_KEY. For the remote example, also fill in AIP_API_URL
# and AIP_API_KEY.

uv run python 01_local_eval.py
uv run python 02_remote_eval.py
# Optional: sends a real email and checks the recipient inbox.
uv run python 03_email_custom_metric.py
```

Each run writes JSON experiment data under `output/`.

## Suite

`data/employee_lookup.yaml` defines one test case for:

```text
Who are the employees in the Engineering department?
```

The suite expects the agent to call `employee_lookup` for the Engineering
department and return Alice Chen, Bob Smith, and Carol Wu. It uses the native
`gllm-evals` evaluators from the upstream example:

- `DeepEvalToolCorrectnessMetric`
- `GEvalCompletenessMetric`

The completeness metric uses `openai/gpt-4o-mini` and
`${OPENAI_API_KEY}` from the suite configuration.

## Folder Structure

```text
aip-evals/
├── 01_local_eval.py
├── 02_remote_eval.py
├── 03_email_custom_metric.py
├── data/
│   └── employee_lookup.yaml
├── email_data/
│   └── 01_send_email.yaml
├── metrics/
│   ├── __init__.py
│   └── email_inbox_verification.py
├── tools/
│   ├── __init__.py
│   └── employee_lookup.py
├── pyproject.toml
└── .env.example
```

Add additional native suite YAML files under `data/`. Both scripts load the
directory, so each new suite is included in local and hosted runs.

The email suite intentionally lives under `email_data/`, because it sends a
real message and should only run when explicitly requested with
`03_email_custom_metric.py`.

## Real Email Custom Metric

The email agent uses the built-in GL Connector tool:

```python
from aip_agents.tools.gl_connector import GLConnectorTool

send_email = GLConnectorTool("google_mail_send_email_tool")
```

`metrics/email_inbox_verification.py` does not trust the tool output or the
agent's final response. It independently authenticates to the `google_mail`
connector, searches for the generated subject, fetches message metadata, and
checks the exact recipient and recent send time.

The script generates a unique subject for each run to prevent a stale message
from passing the metric. Set `EMAIL_EVAL_RECIPIENT` to an inbox that is
accessible through the same Google Mail integration used by the metric; using
the connected account's own address is the simplest setup. Use a dedicated
test mailbox because the example sends a real email.

The example uses the `GL_CONNECTORS_*` environment variable names supported by
the SDK.

## References

- [GL AIP SDK evaluation examples](https://github.com/GDP-ADMIN/glaip-sdk/tree/main/python/glaip-sdk/examples/evaluations)
- [Agent Evaluations Guide](https://gdplabs.gitbook.io/sdk/gl-aip-ai-agent-package/guides/agent-evaluations)
- [GL AIP Python SDK](https://gdplabs.gitbook.io/gl-aip/getting-started/quick-start-guide/python-sdk)
