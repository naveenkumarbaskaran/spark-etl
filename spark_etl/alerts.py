"""Alerting and notifications."""
import os
import json
import requests
import structlog

logger = structlog.get_logger()

SLACK_WEBHOOK = os.environ.get("SLACK_WEBHOOK_URL")


def send_slack_alert(pipeline_name: str, status: str, message: str = ""):
    if not SLACK_WEBHOOK:
        logger.warning("alerts.slack_not_configured")
        return

    color = "#36a64f" if status == "success" else "#ff0000"
    payload = {
        "attachments": [{
            "color": color,
            "title": f"Pipeline: {pipeline_name}",
            "text": f"Status: {status}\n{message}",
            "footer": "spark-etl",
        }]
    }

    try:
        requests.post(SLACK_WEBHOOK, json=payload, timeout=10)
        logger.info("alerts.slack_sent", pipeline=pipeline_name, status=status)
    except Exception as e:
        logger.error("alerts.slack_failed", error=str(e))
