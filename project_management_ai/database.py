from typing import Optional

from prisma import Prisma

from utils.logger import get_logger


logger = get_logger(__name__)

# Prisma client (expects prisma schema/generation handled separately)
prisma: Optional[Prisma] = Prisma()


async def connect_db() -> None:
	"""Connect to the database using Prisma ORM.

	Note: This requires the Prisma client to be generated and DATABASE_URL configured.
	"""
	try:
		if prisma is not None and not prisma.is_connected():
			await prisma.connect()
			logger.info("Connected to the database via Prisma.")
	except Exception as exc:
		logger.warning(f"Prisma connection skipped or failed: {exc}")


async def disconnect_db() -> None:
	"""Disconnect Prisma client if connected."""
	try:
		if prisma is not None and prisma.is_connected():
			await prisma.disconnect()
			logger.info("Disconnected Prisma client.")
	except Exception as exc:
		logger.warning(f"Prisma disconnect failed: {exc}")