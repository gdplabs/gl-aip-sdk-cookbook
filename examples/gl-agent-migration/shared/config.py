"""Paths and environment helpers shared by the cookbook examples."""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv


EXAMPLE_ROOT = Path(__file__).resolve().parents[1]
SHARED_ROOT = Path(__file__).resolve().parent
MOCK_MCP_URL = "http://127.0.0.1:8000/mcp"


def load_example_environment() -> None:
    """Load the shared .env file if one exists."""
    load_dotenv(EXAMPLE_ROOT / ".env")


def require_environment_variable(name: str) -> str:
    """Return a required environment variable or exit with setup guidance."""
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Set {name} in {EXAMPLE_ROOT / '.env'} before running this example.")
    return value
