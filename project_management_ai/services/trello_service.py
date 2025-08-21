from typing import Any, Dict, Optional


def fetch_tasks(board_id: str) -> Dict[str, Any]:
	"""Placeholder for fetching tasks from Trello board."""
	return {"board_id": board_id, "tasks": []}


def create_task(list_id: str, name: str, desc: Optional[str] = None) -> Dict[str, Any]:
	"""Placeholder for creating a task in Trello list."""
	return {"list_id": list_id, "name": name, "desc": desc}