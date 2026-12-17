"""Pass explicit prior messages to a DeepAgents invocation."""

from __future__ import annotations

import os

from deepagents import create_deep_agent

from shared.config import load_example_environment, require_environment_variable


QUERY = "What name should you use for me, and what dining preference did I mention?"


def main() -> None:
    """Run a follow-up query with one prior user/assistant exchange."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )

    agent = create_deep_agent(
        model=model,
        name="conversation-history-example",
        system_prompt=(
            "You are a concise travel assistant. Use earlier conversation turns "
            "to resolve references and recall details. Do not invent personal details."
        ),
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
    result = agent.invoke(
        {"messages": [*chat_history, {"role": "user", "content": QUERY}]}
    )
    print("Assistant:", result["messages"][-1].content)


if __name__ == "__main__":
    main()
