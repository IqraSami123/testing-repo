import logging
from typing import Optional


_LOGGING_CONFIGURED: bool = False


def _configure_logging() -> None:
	global _LOGGING_CONFIGURED
	if _LOGGING_CONFIGURED:
		return
	logging.basicConfig(
		level=logging.INFO,
		format="%(asctime)s %(levelname)s [%(name)s] %(message)s",
	)
	_LOGGING_CONFIGURED = True


def get_logger(name: Optional[str] = None) -> logging.Logger:
	_configure_logging()
	return logging.getLogger(name if name else __name__)