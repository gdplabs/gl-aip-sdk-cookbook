"""Inspect an image with a gl-agent wrapping a DeepAgents graph."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from gl_agent import Agent

from shared.config import (
    SHARED_ROOT,
    load_example_environment,
    require_environment_variable,
)


IMAGE_PATH = SHARED_ROOT / "images" / "shared.jpeg"
QUERY = "Read /images/shared.jpeg and describe the image."


def main() -> None:
    """Wrap a vision-capable DeepAgents graph with the gl-agent API."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    if not IMAGE_PATH.is_file():
        raise SystemExit(f"Place an image at {IMAGE_PATH} before running this example.")

    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")
    graph = create_deep_agent(
        model=model,
        name="gl-agent-vision-example",
        backend=FilesystemBackend(root_dir=str(SHARED_ROOT), virtual_mode=True),
        system_prompt=(
            "You are a visual assistant. Use read_file to inspect image files "
            "when asked about their visual content, then answer from the image."
        ),
    )
    agent = Agent.from_graph(graph)

    result = agent.run_sync(QUERY)
    print(result.answer)


if __name__ == "__main__":
    main()
