"""GL Agent: format selected tool results for line-based file inspection."""

import os

from deepagents import create_deep_agent
from gl_agent.middleware import ToolOutputFormatterMiddleware

from shared.config import load_example_environment, require_environment_variable
from shared.tools.large_order_search import search_orders


QUERY = "What is the status of order ORD-0500?"


def main() -> None:
    load_example_environment()
    require_environment_variable("OPENROUTER_API_KEY")
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")
    agent = create_deep_agent(
        name="gl-agent-tool-output-eviction",
        model=model,
        system_prompt=(
            "Use search_orders to look up the requested order. Its result is "
            "large and may be saved to a file. If a file path is returned, "
            "use read_file with offset and limit pagination to find "
            "the requested order. Report only that order's ID and status."
        ),
        tools=[search_orders],
        middleware=[ToolOutputFormatterMiddleware(tools=[search_orders])],
    )

    result = agent.invoke({"messages": [{"role": "user", "content": QUERY}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
