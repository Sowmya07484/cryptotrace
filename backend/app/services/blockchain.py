import asyncio
import time

import httpx
from pydantic import ValidationError

from app.config import etherscan_api_key
from app.observability import event
from app.services.cache import AsyncTTLCache
from app.models.transaction import Transaction

transaction_cache = AsyncTTLCache(ttl=30, capacity=512)
ETHERSCAN_URL = "https://api.etherscan.io/v2/api"


class BlockchainUnavailable(Exception):
    """The upstream service could not supply usable data."""


class BlockchainNotConfigured(Exception):
    """The upstream service is not configured."""


async def _etherscan_request(params: dict, client: httpx.AsyncClient) -> list:
    started = time.monotonic()
    try:
        rows = await _request_rows(params, client)
    except (BlockchainUnavailable, BlockchainNotConfigured) as exc:
        event("blockchain_request_failed", action=params.get("action"),
              error_type=type(exc).__name__,
              duration_ms=round((time.monotonic() - started) * 1000, 2))
        raise
    event("blockchain_request_completed", action=params.get("action"), records=len(rows),
          duration_ms=round((time.monotonic() - started) * 1000, 2))
    return rows


async def _request_rows(params: dict, client: httpx.AsyncClient) -> list:
    key = etherscan_api_key()
    if not key:
        raise BlockchainNotConfigured()
    try:
        response = await client.get(
            ETHERSCAN_URL, params={**params, "chainid": "1", "apikey": key}
        )
        response.raise_for_status()
        data = response.json()
    except (httpx.HTTPError, ValueError):
        # HTTP exceptions can contain the URL and API key.
        raise BlockchainUnavailable() from None

    if not isinstance(data, dict):
        raise BlockchainUnavailable()
    result = data.get("result")
    if data.get("status") == "0" and (
        data.get("message") == "No transactions found"
        or result == "No transactions found"
    ):
        return []
    if data.get("status") != "1" or not isinstance(result, list):
        raise BlockchainUnavailable()
    return result


async def _transactions(address: str, action: str, kind: str, page: int,
                        offset: int, client: httpx.AsyncClient) -> list[Transaction]:
    rows = await _etherscan_request({
        "module": "account", "action": action, "address": address,
        "startblock": 0, "endblock": 999999999, "page": page,
        "offset": offset, "sort": "desc",
    }, client)
    transactions = []
    try:
        for row in rows:
            transactions.append(Transaction(
                hash=row["hash"], block_number=int(row["blockNumber"]),
                timestamp=int(row["timeStamp"]), from_address=row["from"],
                to_address=row.get("to") or None, value=row["value"],
                asset=(row.get("tokenSymbol") or "ERC20") if kind == "erc20" else "ETH",
                transaction_type=kind,
                token_contract=row.get("contractAddress") if kind == "erc20" else None,
                token_symbol=row.get("tokenSymbol") if kind == "erc20" else None,
                is_error=row.get("isError") == "1",
            ))
    except (KeyError, TypeError, ValueError, ValidationError):
        raise BlockchainUnavailable() from None
    return transactions


async def get_normal_transactions(address: str, page: int = 1, offset: int = 20) -> list[Transaction]:
    async with httpx.AsyncClient(timeout=20.0) as client:
        return await _transactions(address, "txlist", "normal", page, offset, client)


async def get_internal_transactions(address: str, page: int = 1, offset: int = 20) -> list[Transaction]:
    async with httpx.AsyncClient(timeout=20.0) as client:
        return await _transactions(address, "txlistinternal", "internal", page, offset, client)


async def get_erc20_transfers(address: str, page: int = 1, offset: int = 20) -> list[Transaction]:
    async with httpx.AsyncClient(timeout=20.0) as client:
        return await _transactions(address, "tokentx", "erc20", page, offset, client)


def transaction_key(tx: Transaction) -> tuple:
    return (tx.hash.lower(), tx.from_address.lower(), (tx.to_address or "").lower(),
            tx.transaction_type, (tx.token_contract or "").lower(), tx.value)


async def get_transactions(address: str, page: int = 1, offset: int = 20) -> list[Transaction]:
    if not etherscan_api_key():
        raise BlockchainNotConfigured()
    # Public Ethereum data only. Never store request identities or API keys.
    key = (address.lower(), page, offset)
    records = await transaction_cache.get_or_create(
        key, lambda: _fetch_transactions(address, page, offset)
    )
    return [tx.model_copy(deep=True) for tx in records]


async def _fetch_transactions(address: str, page: int, offset: int) -> list[Transaction]:
    # Reuse connections and preserve the existing pacing of provider requests.
    async with httpx.AsyncClient(timeout=20.0) as client:
        records = []
        for index, (action, kind) in enumerate((
            ("txlist", "normal"), ("txlistinternal", "internal"), ("tokentx", "erc20"),
        )):
            if index:
                await asyncio.sleep(0.5)
            records.extend(await _transactions(address, action, kind, page, offset, client))
    return list({transaction_key(tx): tx for tx in records}.values())
