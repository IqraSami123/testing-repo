from functools import lru_cache
from typing import Optional
import os

from dotenv import load_dotenv
from pydantic import BaseModel


# Load .env if present
load_dotenv()


class Settings(BaseModel):
	# Database / Supabase
	SUPABASE_URL: Optional[str] = os.getenv("SUPABASE_URL")
	SUPABASE_KEY: Optional[str] = os.getenv("SUPABASE_KEY")
	DATABASE_URL: Optional[str] = os.getenv("DATABASE_URL")  # Supabase Postgres URL

	# Integrations
	TRELLO_API_KEY: Optional[str] = os.getenv("TRELLO_API_KEY")
	TRELLO_TOKEN: Optional[str] = os.getenv("TRELLO_TOKEN")
	SLACK_BOT_TOKEN: Optional[str] = os.getenv("SLACK_BOT_TOKEN")

	# AI
	OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
	return Settings()