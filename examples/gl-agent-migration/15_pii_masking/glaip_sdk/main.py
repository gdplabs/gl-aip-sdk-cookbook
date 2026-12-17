"""Enable the GLAIP SDK's local PII masking for one run."""

from __future__ import annotations


from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import load_example_environment, require_environment_variable
from shared.tools.mock_contact_lookup import MockContactLookupTool


QUERY = (
    "Look up the backup email for Alex Morgan at Northwind Research using "
    "alex@example.com, and return the backup email."
)


def main() -> None:
    """Run a local agent with PII masking enabled."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model = Model(
        id="openrouter/openai/gpt-6-luna",
        credentials=api_key,
        base_url="https://openrouter.ai/api/v1",
    )
    require_environment_variable("NER_API_URL")
    require_environment_variable("NER_API_KEY")

    agent = Agent(
        name="glaip-pii-masking-example",
        instruction=(
            "Use lookup_contact to find the backup email for the requested contact. "
            "Return only the backup email from the tool result."
        ),
        model=model,
        tools=[MockContactLookupTool],
        agent_config={"enable_pii": True},
    )
    print(agent.run(QUERY, local=True))


if __name__ == "__main__":
    main()
