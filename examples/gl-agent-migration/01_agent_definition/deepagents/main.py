"""Define and run a minimal agent with DeepAgents directly."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from langchain_core.messages import HumanMessage

from shared.config import load_example_environment, require_environment_variable


QUERY = "Explain what an AI agent is in one sentence."


def main() -> None:
    """Initialize a DeepAgents graph and invoke it with a fixed query."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )

    agent = create_deep_agent(
        model=model,
        name="definition-example",
        system_prompt="Answer the user request in one concise sentence.",
    )
    result = agent.invoke({"messages": [HumanMessage(content=QUERY)]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
