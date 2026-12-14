"""Pin a DeepAgents OpenRouter model to the Relace FP4 endpoint."""

from __future__ import annotations

from deepagents import create_deep_agent
from langchain_openrouter import ChatOpenRouter

from shared.config import (
    load_example_environment,
    require_environment_variable,
)


QUERY = "Explain what an AI agent is in one sentence."


def main() -> None:
    """Configure OpenRouter credentials on the LangChain model instance."""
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
    agent = create_deep_agent(
        model=model,
        name="openrouter-provider-routing-example",
        system_prompt=(
            "You are a concise assistant. Answer the user's question directly."
        ),
    )

    result = agent.invoke({"messages": [{"role": "user", "content": QUERY}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
