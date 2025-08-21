from typing import List
from pydantic import BaseModel


class Report(BaseModel):
	title: str
	items: List[str]