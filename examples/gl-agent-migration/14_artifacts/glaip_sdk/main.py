"""Create a Markdown artifact with a tool and save it from a local run."""

from __future__ import annotations

import base64

from glaip_sdk import Agent
from glaip_sdk.models import Model
from langchain_core.tools import BaseTool
from langgraph.types import Command
from pydantic import BaseModel, Field

from aip_agents.utils.artifact_helpers import create_artifact_command
from shared.config import load_example_environment, require_environment_variable


QUERY = "Create a short report about urban tree canopy, then reply Done."
OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


class ReportInput(BaseModel):
    topic: str = Field(description="Topic for the Markdown report.")


class ReportTool(BaseTool):
    name: str = "create_report"
    description: str = "Create a short Markdown report and return it as an artifact."
    args_schema: type[BaseModel] = ReportInput

    def _run(self, topic: str) -> Command:
        report = (
            f"# Research Note: {topic}\n\n"
            "## Summary\n"
            "This is a mock report created by a custom tool.\n\n"
            "## Finding\n"
            "Urban tree canopy can provide shade and help reduce local heat.\n"
        )
        return create_artifact_command(
            result=f"Created a Markdown report about {topic}.",
            artifact_data=report,
            artifact_name="urban_tree_canopy_report.md",
            artifact_description="Mock research report for the artifact example.",
            mime_type="text/markdown",
        )


def main() -> None:
    """Run the tool and save artifact bytes from the final local state."""
    load_example_environment()
    api_key = require_environment_variable("OPENROUTER_API_KEY")
    model_name = require_environment_variable("OPENROUTER_MODEL")

    model = Model(
        id=f"openrouter/{model_name}",
        credentials=api_key,
        base_url=OPENROUTER_BASE_URL,
    )
    agent = Agent(
        name="glaip-artifact-example",
        instruction=(
            "Call create_report once for the requested topic, then reply with "
            "only the word Done. The report file is returned separately as an artifact."
        ),
        model=model,
        tools=[ReportTool],
    )

    result = agent.run(QUERY, local=True, trace=True, renderer="silent")
    print(result.text)

    artifacts = {
        artifact["name"]: artifact
        for event in result.events
        for artifact in event.get("artifacts") or []
    }
    for artifact in artifacts.values():
        content = base64.b64decode(artifact["file_data"], validate=True).decode("utf-8")
        print(f"\nArtifact: {artifact['name']} ({artifact['mime_type']})")
        print(content)


if __name__ == "__main__":
    main()
