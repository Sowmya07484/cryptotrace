import json
import logging
from datetime import datetime, timezone
from contextvars import ContextVar

logger = logging.getLogger("cryptotrace.events")
request_id = ContextVar("request_id", default=None)


def configure_logging():
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(handler)
    logger.setLevel(logging.INFO)
    logger.propagate = False
    # httpx logs full request URLs at INFO, including the provider API key.
    logging.getLogger("httpx").setLevel(logging.WARNING)
    logging.getLogger("httpcore").setLevel(logging.WARNING)


def event(name: str, **fields):
    """Emit only explicitly selected operational fields."""
    logger.info(json.dumps({
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event": name, "request_id": request_id.get(), **fields,
    }, separators=(",", ":")))
