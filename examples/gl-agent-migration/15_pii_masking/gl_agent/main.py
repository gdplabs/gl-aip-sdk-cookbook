"""Use GL Agent's privacy middleware with the GDPLabs remote NER recognizer."""

from __future__ import annotations

import os

from deepagents import create_deep_agent
from gl_agent.middleware import PrivacyMiddleware
from gllm_privacy.pii_detector import TextAnalyzer
from gllm_privacy.pii_detector.recognizer import GDPLabsNerApiRemoteRecognizer

from shared.config import load_example_environment, require_environment_variable
from shared.tools.mock_contact_lookup import MockContactLookupTool


QUERY = (
    "Look up the backup email for Alex Morgan at Northwind Research using "
    "alex@example.com, and return the backup email."
)


def main() -> None:
    """Run a DeepAgents agent with GL Agent's PII middleware."""
    load_example_environment()
    model = os.getenv("GL_AGENT_OPENAI_MODEL", "openrouter:openai/gpt-6-luna")

    contact_lookup = MockContactLookupTool()
    ner_recognizer = GDPLabsNerApiRemoteRecognizer(
        api_url=require_environment_variable("NER_API_URL"),
        api_headers={"X-API-Key": require_environment_variable("NER_API_KEY")},
        api_timeout=30.0,
        supported_language="en",
    )
    text_analyzer = TextAnalyzer(additional_recognizers=[ner_recognizer])
    privacy = PrivacyMiddleware(
        text_analyzer=text_analyzer,
        language="en",
        restore_pii_for_tools=[contact_lookup],
    )

    agent = create_deep_agent(
        name="gl-agent-pii-masking-example",
        model=model,
        system_prompt=(
            "Call lookup_contact before answering. Copy the contact tag from the "
            "user's message into contact_ref exactly, then return only the backup "
            "email from the tool result."
        ),
        tools=[contact_lookup],
        middleware=[privacy],
    )
    result = agent.invoke({"messages": [{"role": "user", "content": QUERY}]})
    print(result["messages"][-1].content)


if __name__ == "__main__":
    main()
