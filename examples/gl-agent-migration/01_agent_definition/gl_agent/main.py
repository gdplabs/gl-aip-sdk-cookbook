"""Define and run a minimal gl-agent / DeepAgents agent."""

from __future__ import annotations

import os

from gl_agent import Agent

from shared.config import load_example_environment, require_environment_variable


def main() -> None:
    """Create an agent from its name, system prompt and model."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    agent = Agent(
        name="definition-example",
        model=model,
        system_prompt="You are a concise assistant. Answer the user's question directly.",
    )
    result = agent.run_sync("Explain what an AI agent is in one sentence.")
    print(result.answer)


if __name__ == "__main__":
    main()
