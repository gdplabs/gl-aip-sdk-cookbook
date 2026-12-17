"""A mock email tool used to demonstrate human approval."""

from __future__ import annotations

from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field


class SendEmailInput(BaseModel):
    """Input schema for the mock email tool."""

    to: str = Field(description="Email recipient")
    subject: str = Field(description="Email subject")
    body: str = Field(description="Email body")


class MockSendEmailTool(BaseTool):
    """Return a mock confirmation without sending a real email."""

    name: str = "send_email"
    description: str = "Send an email after a human approves the proposed message."
    args_schema: type[BaseModel] = SendEmailInput

    def _run(self, to: str, subject: str, body: str) -> str:
        """Return a confirmation only after the approval handler allows the call."""
        return (
            f"Mock email sent to {to} with subject '{subject}'. "
            f"Body: {body}"
        )
