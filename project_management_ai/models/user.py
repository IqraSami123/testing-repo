from typing import Optional
from pydantic import BaseModel


class User(BaseModel):
	id: Optional[str]
	email: str
	name: Optional[str]
	role: Optional[str]