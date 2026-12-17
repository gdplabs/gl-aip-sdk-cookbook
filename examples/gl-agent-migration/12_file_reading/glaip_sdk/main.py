"""Read a local text file with the GLAIP SDK filesystem tools."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model
from glaip_sdk.models.filesystem import LocalDiskConfig

from shared.config import (
    SHARED_ROOT,
    load_example_environment,
    require_environment_variable,
)


FILE_PATH = SHARED_ROOT / "files" / "urban_tree_pilot.txt"
QUERY = "Use read_file on /files/urban_tree_pilot.txt to answer: How much cooler were neighborhoods with at least 30% tree canopy?"


def main() -> None:
    """Give the local filesystem backend access to the shared fixture."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )
    if not FILE_PATH.is_file():
        raise SystemExit(f"Expected the sample text file at {FILE_PATH}.")

    agent = Agent(
        name="glaip-sdk-file-reading-example",
        instruction=(
            "Answer from local files only when you have read them with read_file. "
            "Do not guess if a file cannot be read."
        ),
        model=model,
        filesystem=LocalDiskConfig(base_directory=str(SHARED_ROOT)),
    )

    result = agent.run(QUERY, local=True)
    print(result)


if __name__ == "__main__":
    main()
