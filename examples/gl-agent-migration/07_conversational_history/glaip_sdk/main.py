"""Pass prior turns to a glaip-sdk agent as conversation history."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import load_example_environment, require_environment_variable


QUERY = "What name should you use for me, and what dining preference did I mention?"


def main() -> None:
    """Run a follow-up query with one prior user/assistant exchange."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    agent = Agent(
        name="conversation-history-example",
        instruction=(
            "You are a concise travel assistant. Use earlier conversation turns "
            "to resolve references and recall details. Do not invent personal details."
        ),
        model=model,
    )

    chat_history = [
        {
            "role": "user",
            "content": (
                "My name is Maya. I'm planning a three-day trip to Kyoto, and I "
                "prefer quiet neighborhoods and vegetarian food. Please remember this."
            ),
        },
        {
            "role": "assistant",
            "content": (
                "Got it, Maya. I'll keep your Kyoto trip and your preferences for "
                "quiet neighborhoods and vegetarian food in mind."
            ),
        },
    ]

    print("User:", QUERY)
    answer = agent.run(QUERY, local=True, chat_history=chat_history)
    print("Assistant:", answer)


if __name__ == "__main__":
    main()
