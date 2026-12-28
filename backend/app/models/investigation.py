import re

from pydantic import BaseModel, Field, field_validator


class InvestigationRequest(BaseModel):
    wallet_address: str
    max_hops: int = Field(default=2, ge=0, le=2)

    @field_validator("wallet_address")
    @classmethod
    def validate_address(cls, value: str) -> str:
        value = value.strip()
        if not re.fullmatch(r"0x[0-9a-fA-F]{40}", value):
            raise ValueError("wallet_address must be a 0x-prefixed Ethereum address with 40 hex digits")
        return value
