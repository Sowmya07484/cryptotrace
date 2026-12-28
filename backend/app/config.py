import os
from pathlib import Path

from dotenv import load_dotenv

# Environment variables take precedence over local development settings.
load_dotenv(Path(__file__).resolve().parents[1] / ".env", override=False)


def etherscan_api_key() -> str | None:
    return (os.getenv("ETHERSCAN_API_KEY") or "").strip() or None
