"""Generate A2UI with GL Agent middleware and print the response metadata."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from gl_agent.middleware.a2ui import A2UIMiddleware, A2UISchemaVersion

from shared.config import load_example_environment


QUERY = "Create an A2UI card titled Hardware support with hardware@example.org as text."


def main() -> None:
    """Invoke the local agent and print its display text and UI batch."""
    load_example_environment()
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    agent = create_deep_agent(
        model=model,
        middleware=[A2UIMiddleware(schema_version=A2UISchemaVersion.V0_9)],
    )
    result = agent.invoke({"messages": [("user", QUERY)]})
    print(result["messages"][-1].response_metadata["a2ui"])


if __name__ == "__main__":
    main()
