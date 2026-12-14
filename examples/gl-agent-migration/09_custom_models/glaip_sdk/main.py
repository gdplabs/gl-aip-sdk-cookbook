"""Pin a GLAIP SDK OpenRouter model to the Relace FP4 endpoint."""

from __future__ import annotations

from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import (
    load_example_environment,
    require_environment_variable,
)


QUERY = "Explain what an AI agent is in one sentence."
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


def main() -> None:
    """Configure the OpenRouter model and key on a GLAIP Model object."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model_name = require_environment_variable("OPENROUTER_MODEL")

    model = Model(
        id=f"openrouter/{model_name}",
        credentials=api_key,
        base_url=OPENROUTER_BASE_URL,
        hyperparameters={
            "extra_body": {
                "provider": {
                    "order": ["relace/fp4"],
                    "allow_fallbacks": False,
                }
            }
        },
    )
    agent = Agent(
        name="openrouter-provider-routing-example",
        instruction="You are a concise assistant. Answer the user's question directly.",
        model=model,
    )

    print(agent.run(QUERY, local=True))


if __name__ == "__main__":
    main()
