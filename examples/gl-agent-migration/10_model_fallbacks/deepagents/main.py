"""Use LangChain model-fallback middleware with a DeepAgents agent."""

from __future__ import annotations

from deepagents import create_deep_agent
from langchain.agents.middleware import ModelFallbackMiddleware
from langchain_openrouter import ChatOpenRouter

from shared.config import (
    load_example_environment,
    require_environment_variable,
)


QUERY = "Explain what an AI agent is in one sentence."
FALLBACK_MODEL_NAME = "openai/gpt-4.1-mini"


def main() -> None:
    """Fall back to another OpenRouter model if the primary model fails."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    primary_model_name = require_environment_variable("OPENROUTER_MODEL")

    primary_model = ChatOpenRouter(
        model=primary_model_name,
        api_key=api_key,
        temperature=0,
        openrouter_provider={
            "order": ["relace/fp4"],
            "allow_fallbacks": False,
        },
    )
    fallback_model = ChatOpenRouter(
        model=FALLBACK_MODEL_NAME,
        api_key=api_key,
        temperature=0,
    )
    agent = create_deep_agent(
        model=primary_model,
        middleware=[ModelFallbackMiddleware(fallback_model)],
        name="deepagents-model-fallback-example",
        system_prompt="You are a concise assistant. Answer directly.",
    )

    result = agent.invoke({"messages": [{"role": "user", "content": QUERY}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
