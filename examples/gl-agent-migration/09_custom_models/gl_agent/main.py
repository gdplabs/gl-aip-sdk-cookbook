"""Pin a gl-agent OpenRouter model to the Relace FP4 endpoint."""

from __future__ import annotations

from deepagents import create_deep_agent
from gl_agent import Agent
from langchain_openrouter import ChatOpenRouter

from shared.config import (
    load_example_environment,
    require_environment_variable,
)


QUERY = "Explain what an AI agent is in one sentence."


def main() -> None:
    """Wrap a DeepAgents graph configured with the OpenRouter chat model."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model_name = require_environment_variable("OPENROUTER_MODEL")

    model = ChatOpenRouter(
        model=model_name,
        api_key=api_key,
        temperature=0,
        openrouter_provider={
            "order": ["relace/fp4"],
            "allow_fallbacks": False,
        },
    )
    graph = create_deep_agent(
        model=model,
        name="openrouter-provider-routing-example",
        system_prompt=(
            "You are a concise assistant. Answer the user's question directly."
        ),
    )
    agent = Agent.from_graph(graph)

    result = agent.run_sync(QUERY)
    print(result.answer)


if __name__ == "__main__":
    main()
