"""Evaluate email delivery with an independent real-inbox metric."""

import asyncio
import os
import uuid

from aip_agents.tools.gl_connector import GLConnectorTool
from dotenv import load_dotenv
from glaip_sdk.agents import Agent
from gllm_evals import evaluate_suites
from gllm_evals.experiment_tracker.json_experiment_tracker import JSONExperimentTracker

load_dotenv()

os.environ["EMAIL_EVAL_SUBJECT"] = os.getenv(
    "EMAIL_EVAL_SUBJECT",
    f"[AIP Evals] Inbox verification {uuid.uuid4().hex[:12]}",
)

agent = Agent(
    name="email-delivery-example-agent",
    instruction=(
        "You are an email assistant. When asked to send an email, use "
        "google_mail_send_email_tool exactly once. Use the recipient, subject, "
        "and body exactly as requested."
    ),
    description="Example agent that sends an email through a GL Connector.",
    filesystem=False,
    tools=[GLConnectorTool("google_mail_send_email_tool")],
)

suites = agent.create_eval_suites("email_data", target_mode="local")

tracker = JSONExperimentTracker(
    project_name="email-inbox-verification",
    output_dir="output",
)

asyncio.run(evaluate_suites(suites=suites, experiment_tracker=tracker))
