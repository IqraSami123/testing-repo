from typing import Any, Dict


def send_message(channel: str, text: str) -> Dict[str, Any]:
	"""Placeholder for sending a message to Slack."""
	return {"channel": channel, "text": text, "sent": True}