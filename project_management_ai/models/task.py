from typing import Optional
from pydantic import BaseModel


class Task(BaseModel):
	id: Optional[str]
	title: str
	description: Optional[str]
	assignee_id: Optional[str]
	deadline: Optional[str]
	status: Optional[str] = "pending"