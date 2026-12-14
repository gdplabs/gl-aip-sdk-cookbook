"""Configure ordered model fallbacks with the local GLAIP SDK runtime."""

from __future__ import annotations

from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import (
    load_example_environment,
    require_environment_variable,
)


QUERY = "Explain what an AI agent is in one sentence."
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
FALLBACK_MODEL_NAME = "openai/gpt-4.1-mini"


def main() -> None:
    """Try the pinned primary model, then the fallback model in order."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    primary_model_name = require_environment_variable("OPENROUTER_MODEL")

    primary_model = Model(
        id=f"openrouter/{primary_model_name}",
        credentials=api_key,
        base_url=OPENROUTER_BASE_URL,
        hyperparameters={
            # The OpenAI-compatible client only accepts OpenRouter-specific
            # routing fields through extra_body; a top-level `provider` kwarg
            # raises TypeError before the request is sent.
            "extra_body": {
                "provider": {
                    "order": ["relace/fp4"],
                    "allow_fallbacks": False,
                }
            }
        },
    )
    fallback_model = Model(
        id=f"openrouter/{FALLBACK_MODEL_NAME}",
        credentials=api_key,
        base_url=OPENROUTER_BASE_URL,
    )
    agent = Agent(
        name="glaip-model-fallback-example",
        instruction="You are a concise assistant. Answer directly.",
        model=[primary_model, fallback_model],
    )

    print(agent.run(QUERY, local=True))


if __name__ == "__main__":
    main()
