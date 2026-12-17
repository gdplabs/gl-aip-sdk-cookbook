"""Read a local text file with DeepAgents filesystem tools."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend

from shared.config import (
    SHARED_ROOT,
    load_example_environment,
    require_environment_variable,
)


FILE_PATH = SHARED_ROOT / "files" / "urban_tree_pilot.txt"
QUERY = "Use read_file on /files/urban_tree_pilot.txt to answer: How much cooler were neighborhoods with at least 30% tree canopy?"


def main() -> None:
    """Create a DeepAgents agent with read access to the shared fixture."""
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    if not FILE_PATH.is_file():
        raise SystemExit(f"Expected the sample text file at {FILE_PATH}.")

    model = os.getenv("DEEPAGENTS_OPENAI_MODEL") or os.getenv(
        "GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna"
    )
    agent = create_deep_agent(
        model=model,
        name="deepagents-file-reading-example",
        backend=FilesystemBackend(root_dir=str(SHARED_ROOT), virtual_mode=True),
        system_prompt=(
            "Answer from local files only when you have read them with read_file. "
            "Do not guess if a file cannot be read."
        ),
    )

    result = agent.invoke({"messages": [{"role": "user", "content": QUERY}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
