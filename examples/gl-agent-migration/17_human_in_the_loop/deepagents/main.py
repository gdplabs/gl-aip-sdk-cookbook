"""Pause a DeepAgents tool call and resume it after terminal approval."""

from __future__ import annotations

import asyncio
import os

from deepagents import create_deep_agent
from deepagents.middleware.subagents import GENERAL_PURPOSE_SUBAGENT
from langchain.agents.middleware import HumanInTheLoopMiddleware
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from shared.config import load_example_environment
from shared.tools.mock_send_email import MockSendEmailTool


QUERY = (
    "Send a short test email to maya@example.com with subject 'Approval demo' "
    "and body 'This mock email is sent only after approval.'"
)


async def run_with_approvals(agent, agent_input, config):
    """Wait for one terminal decision at a time and resume the paused agent."""
    result = await agent.ainvoke(agent_input, config)
    while result.get("__interrupt__"):
        interrupt = result["__interrupt__"][0]
        request = interrupt.value
        print(f"\nPending action: {request['name']}")
        print(f"Arguments: {request['args']}")
        print(request.get("description", ""))

        answer = input("Approve this tool call? [y/N] ").strip().lower()
        if answer in {"y", "yes"}:
            decision = {"type": "approve"}
        else:
            decision = {
                "type": "reject",
                "message": "The user rejected this email send.",
            }
        result = await agent.ainvoke(
            Command(resume={interrupt.id: decision}),
            config,
        )
    return result


async def main() -> None:
    """Invoke the agent and handle its local approval prompt."""
    load_example_environment()
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    approval = HumanInTheLoopMiddleware(
        interrupt_on={
            "send_email": {"allowed_decisions": ["approve", "reject"]},
        },
        interrupt_mode="per_call",
        description_prefix="Email send pending approval",
    )
    agent = create_deep_agent(
        name="human-approval-example",
        model=model,
        system_prompt=(
            "When asked to send an email, call send_email with the requested "
            "recipient, subject, and body. Never retry a rejected send_email call. "
            "The tool is a mock and does not send real email."
        ),
        tools=[MockSendEmailTool()],
        middleware=[approval],
        subagents=[
            {
                **GENERAL_PURPOSE_SUBAGENT,
                "middleware": [approval],
            }
        ],
        checkpointer=InMemorySaver(),
    )
    config = {"configurable": {"thread_id": "human-approval-demo"}}
    agent_input = {"messages": [{"role": "user", "content": QUERY}]}

    result = await run_with_approvals(agent, agent_input, config)

    print(result["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())
