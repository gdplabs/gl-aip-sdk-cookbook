"""Inspect a registered image with the GLAIP SDK vision tool."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import (
    SHARED_ROOT,
    load_example_environment,
    require_environment_variable,
)


IMAGE_PATH = SHARED_ROOT / "images" / "shared.jpeg"
QUERY = (
    'Call read_image with image="shared.jpeg" to inspect the attachment, '
    "then describe the image. Do not pass its host path."
)


def main() -> None:
    """Enable the read_image tool and register the local image attachment."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )
    if not IMAGE_PATH.is_file():
        raise SystemExit(f"Place an image at {IMAGE_PATH} before running this example.")

    agent = Agent(
        name="glaip-sdk-vision-example",
        instruction=(
            "You are a visual assistant. When asked about an attached image, "
            "call read_image using the registered attachment filename as its "
            "image argument, not the host filesystem path."
        ),
        model=model,
        filesystem=False,
        agent_config={"vision": True},
    )

    result = agent.run(QUERY, local=True, files=[str(IMAGE_PATH)])
    print(result)


if __name__ == "__main__":
    main()
