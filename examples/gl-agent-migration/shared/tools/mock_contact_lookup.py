"""A deterministic mock contact lookup used by the PII-masking examples."""

from __future__ import annotations

from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field


class MockContactLookupInput(BaseModel):
    """Input schema for the mock contact directory."""

    contact_ref: str = Field(description="The email address to look up")


class MockContactLookupTool(BaseTool):
    """Return fixed mock data for one email address."""

    name: str = "lookup_contact"
    description: str = "Find the backup email address for a contact."
    args_schema: type[BaseModel] = MockContactLookupInput

    def _run(self, contact_ref: str) -> str:
        """Look up the sample contact without accessing an external system."""
        if contact_ref.strip().lower() != "alex@example.com":
            return "Unknown contact."
        return "Backup email: sam@example.net."
