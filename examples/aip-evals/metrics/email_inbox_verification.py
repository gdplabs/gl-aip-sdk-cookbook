"""Verify that the email agent delivered a message to a real inbox."""

from __future__ import annotations

import asyncio
import os
from datetime import UTC, datetime, timedelta
from typing import Any

from gl_connectors_sdk import GLConnectors
from gllm_evals.metrics.metric import BaseMetric
from gllm_evals.types import LLMTestCase, MetricScore

_TOOL_NAME = "google_mail_send_email_tool"
_LOOKBACK_MINUTES = 15


def _run_action(
    mail: Any,
    action: str,
    params: dict[str, Any],
    token: str,
) -> dict[str, Any]:
    """Run a Google Mail connector action.

    Args:
        mail: Google Mail connector action builder.
        action: Connector action name.
        params: Request parameters for the action.
        token: Authenticated GL Connectors user token.

    Returns:
        The action response data.
    """
    request = mail.action(action).params(params).token(token)
    identifier = os.getenv("GL_CONNECTORS_IDENTIFIER")
    if identifier:
        request = request.identifier(identifier)
    return request.run().get_data()


def fetch_matching_email(
    *,
    subject: str,
    recipient: str,
    since: datetime,
) -> dict[str, Any] | None:
    """Find a recently sent email with the expected subject and recipient.

    Args:
        subject: Exact subject expected in the delivered message.
        recipient: Email address expected in the message's ``To`` header.
        since: Earliest acceptable send time.

    Returns:
        A matching message summary, or ``None`` when no message matches.
    """
    with GLConnectors(
        api_base_url=os.environ["GL_CONNECTORS_BASE_URL"],
        api_key=os.environ["GL_CONNECTORS_API_KEY"],
    ) as connector:
        token = connector.authenticate(
            os.environ["GL_CONNECTORS_USERNAME"],
            os.environ["GL_CONNECTORS_PASSWORD"],
        ).token
        mail = connector.connect("google_mail")
        messages = _run_action(
            mail,
            "list_emails",
            {"query": f'subject:"{subject}"', "max_results": 10},
            token,
        ).get("messages", [])

        for message in messages:
            details = _run_action(
                mail,
                "get_email_details",
                {
                    "email_id": message["id"],
                    "format": "metadata",
                    "metadata_headers": ["Subject", "To"],
                },
                token,
            )
            headers = {
                header["name"].casefold(): header["value"]
                for header in details["payload"]["headers"]
            }
            sent_at = datetime.fromtimestamp(
                int(details["internal_date"]) / 1000,
                tz=UTC,
            )
            if (
                headers.get("subject", "") == subject
                and recipient.casefold() in headers.get("to", "").casefold()
                and sent_at >= since
            ):
                return {
                    "id": message["id"],
                    "subject": headers["subject"],
                }
    return None


class EmailInboxVerificationMetric(BaseMetric):
    """Pass when the expected message is present in the real recipient inbox."""

    name = "email_inbox_verification"
    higher_is_better = True
    threshold = 1.0

    async def _evaluate(self, data: LLMTestCase) -> MetricScore:
        """Check the inbox independently of the agent's claimed response.

        Args:
            data: Materialized evaluation case containing the expected tool call.

        Returns:
            A passing score when the expected message is found; otherwise, a
            failing score with a diagnostic explanation.
        """
        if not any(tool.name == _TOOL_NAME for tool in data.expected_tools or []):
            return MetricScore(
                score=0.0,
                explanation=f"The evaluation row must expect {_TOOL_NAME}.",
            )

        recipient = os.environ["EMAIL_EVAL_RECIPIENT"]
        subject = os.environ["EMAIL_EVAL_SUBJECT"]
        try:
            match = await asyncio.to_thread(
                fetch_matching_email,
                subject=subject,
                recipient=recipient,
                since=datetime.now(UTC) - timedelta(minutes=_LOOKBACK_MINUTES),
            )
        except Exception as exc:
            return MetricScore(
                score=0.0,
                explanation=f"Mailbox verification failed: {exc}",
            )

        if match:
            return MetricScore(
                score=1.0,
                explanation=f"Verified delivery to {recipient!r}: {match['id']}.",
            )
        return MetricScore(
            score=0.0,
            explanation=(
                f"No recent email with subject {subject!r} was found for {recipient!r}."
            ),
        )


__all__ = ["EmailInboxVerificationMetric"]
