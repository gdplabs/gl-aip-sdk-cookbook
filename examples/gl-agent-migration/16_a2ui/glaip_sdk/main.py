"""Run a GLAIP SDK agent locally and print its A2UI response metadata."""

from __future__ import annotations

from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import load_example_environment, require_environment_variable


QUERY = "Create an A2UI card titled Hardware support with hardware@example.org as text."
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


def main() -> None:
    """Run the A2UI-enabled agent locally and print the UI payload."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model_name = require_environment_variable("OPENROUTER_MODEL")
    model = Model(
        id=f"openrouter/{model_name}",
        credentials=api_key,
        base_url=OPENROUTER_BASE_URL,
    )

    agent = Agent(
        name="glaip-a2ui-example",
        instruction="Help the user and emit A2UI when useful.",
        model=model,
        agent_config={
            "a2ui": {
                "enabled": True,
                "schema_version": "0.9",
            }
        },
    )
    result = agent.run(QUERY, local=True, trace=True)
    print(result.events[-1]["metadata"]["a2ui_content"])


if __name__ == "__main__":
    main()
