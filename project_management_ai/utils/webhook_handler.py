from typing import Any, Dict


def handle_trello_webhook(payload: Dict[str, Any]) -> Dict[str, Any]:
	return {"handled": True, "source": "trello"}


def handle_slack_webhook(payload: Dict[str, Any]) -> Dict[str, Any]:
	return {"handled": True, "source": "slack"}