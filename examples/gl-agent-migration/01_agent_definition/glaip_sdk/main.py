"""Define and run a minimal local glaip-sdk agent."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import load_example_environment, require_environment_variable


def main() -> None:
    """Create an agent from its name, description, instruction and model."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    agent = Agent(
        name="definition-example",
        description="A concise assistant that explains AI concepts.",
        instruction="You are a concise assistant. Answer the user's question directly.",
        model=model,
    )
    print(agent.run("Explain what an AI agent is in one sentence.", local=True))


if __name__ == "__main__":
    main()
