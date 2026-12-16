"""Define and run a minimal local glaip-sdk agent."""

from __future__ import annotations

import os

from glaip_sdk import Agent

from shared.config import load_example_environment, require_environment_variable


def main() -> None:
    """Create an agent from its name, description, instruction and model."""
    load_example_environment()
    require_environment_variable("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "openai/gpt-4.1-mini")

    agent = Agent(
        name="definition-example",
        description="A concise assistant that explains AI concepts.",
        instruction="You are a concise assistant. Answer the user's question directly.",
        model=model,
    )
    print(agent.run("Explain what an AI agent is in one sentence.", local=True))


if __name__ == "__main__":
    main()
