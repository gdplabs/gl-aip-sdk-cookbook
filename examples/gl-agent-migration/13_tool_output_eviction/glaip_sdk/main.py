"""GLAIP SDK: automatically evict oversized tool results to filesystem files."""


from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import load_example_environment, require_environment_variable
from shared.tools.large_order_search import search_orders


QUERY = "What is the status of order ORD-0500?"


def main() -> None:
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )

    agent = Agent(
        name="glaip-tool-output-eviction",
        description="Find a record inside a large mock order search result.",
        instruction=(
            "Use search_orders to look up the requested order. The tool returns "
            "a large result that may be saved to a filesystem file. If its "
            "response says it was saved, use read_file on that path and "
            "paginate with char_offset and max_chars until you find the "
            "requested order. Report only that order's ID and status."
        ),
        model=model,
        tools=[search_orders],
        filesystem=True,
    )

    print(agent.run(QUERY, local=True))


if __name__ == "__main__":
    main()
