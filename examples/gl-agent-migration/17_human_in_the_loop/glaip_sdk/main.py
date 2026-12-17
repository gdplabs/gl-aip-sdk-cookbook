"""Pause a local GLAIP SDK tool call until a person approves it."""

from __future__ import annotations

import asyncio

from glaip_sdk import Agent
from glaip_sdk.models import Model

from shared.config import load_example_environment, require_environment_variable
from shared.tools.mock_send_email import MockSendEmailTool


QUERY = (
    "Send a short test email to maya@example.com with subject 'Approval demo' "
    "and body 'This mock email is sent only after approval.'"
)
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


async def wait_for_decision(request_id: str, timeout_seconds: int) -> dict:
    """Ask for an approval decision and return it to the local GLAIP runner."""
    print(f"\nApproval requested for send_email (request ID: {request_id}).")
    answer = await asyncio.to_thread(input, "Approve this tool call? [y/N] ")
    decision = "approved" if answer.strip().lower() in {"y", "yes"} else "rejected"
    print(f"Decision: {decision}")
    return {"request_id": request_id, "decision": decision}


async def main() -> None:
    """Run locally and wait for an explicit decision before the mock tool runs."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model_name = require_environment_variable("OPENROUTER_MODEL")
    model = Model(
        id=f"openrouter/{model_name}",
        credentials=api_key,
        base_url=OPENROUTER_BASE_URL,
    )

    agent = Agent(
        name="glaip-human-approval-example",
        instruction=(
            "When asked to send an email, call send_email with the requested "
            "recipient, subject, and body. The tool is a mock and does not send "
            "real email."
        ),
        model=model,
        tools=[MockSendEmailTool],
        tool_configs={
            MockSendEmailTool: {"hitl": {"timeout_seconds": 120}},
        },
        agent_config={"hitl_enabled": True},
    )
    async for event in agent.arun(
        QUERY,
        local=True,
        hitl_waiter=wait_for_decision,
    ):
        print(event)


if __name__ == "__main__":
    asyncio.run(main())
