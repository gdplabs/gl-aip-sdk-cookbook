"""Create a Markdown artifact with a tool and save it from a DeepAgents run."""

from __future__ import annotations

import asyncio
import os
from base64 import b64decode, b64encode

from deepagents import create_deep_agent
from gl_agent.artifacts import FileRecord, ToolArtifact
from gl_agent.callbacks import ArtifactCallbackHandler
from langchain_core.tools import BaseTool
from pydantic import BaseModel, Field

from shared.config import load_example_environment


QUERY = "Create a short report about urban tree canopy, then reply Done."


class ReportInput(BaseModel):
    topic: str = Field(description="Topic for the Markdown report.")


class CreateReportTool(BaseTool):
    name: str = "create_report"
    description: str = "Create a short Markdown report and return it as an artifact."
    args_schema: type[BaseModel] = ReportInput

    def _run(self, topic: str) -> tuple[str, ToolArtifact]:
        report = (
            f"# Research Note: {topic}\n\n"
            "## Summary\n"
            "This is a mock report created by a custom tool.\n\n"
            "## Finding\n"
            "Urban tree canopy can provide shade and help reduce local heat.\n"
        )
        record = FileRecord(
            name="urban_tree_canopy_report.md",
            mime_type="text/markdown",
            data=b64encode(report.encode("utf-8")).decode("ascii"),
        )
        return f"Created a Markdown report about {topic}.", ToolArtifact(files=[record])


create_report = CreateReportTool(response_format="content_and_artifact")


async def main() -> None:
    """Run the agent and save artifacts collected by the callback."""
    load_example_environment()
    model = os.getenv(
        "GL_AGENT_OPENAI_MODEL",
        "openrouter:openai/gpt-6-luna",
    )

    agent = create_deep_agent(
        name="gl-agent-artifact-example",
        model=model,
        system_prompt=(
            "Call create_report once for the requested topic, then reply with "
            "only the word Done. The report file is returned separately as an artifact."
        ),
        tools=[create_report],
    )
    collector = ArtifactCallbackHandler()
    request = {"messages": [{"role": "user", "content": QUERY}]}
    result = await agent.ainvoke(request, {"callbacks": [collector]})
    print(result["messages"][-1].content)

    for artifact in collector.artifacts:
        content = b64decode(artifact.data, validate=True).decode("utf-8")
        print(f"\nArtifact: {artifact.name} ({artifact.mime_type})")
        print(content)


if __name__ == "__main__":
    asyncio.run(main())
