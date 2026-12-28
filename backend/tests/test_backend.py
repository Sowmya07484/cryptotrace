import os
import unittest
from unittest.mock import AsyncMock, patch

import httpx

from app.main import app
from app.models.transaction import Transaction
from app.services.blockchain import BlockchainUnavailable, _etherscan_request, _transactions
from app.services.tracer import trace_wallet

A = "0x" + "1" * 40
B = "0x" + "2" * 40


class BackendTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.client = httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")

    async def asyncTearDown(self):
        await self.client.aclose()

    async def test_validation(self):
        for payload in ({}, {"wallet_address": "bad"}, {"wallet_address": A, "max_hops": 3}):
            response = await self.client.post("/investigate", json=payload)
            self.assertEqual(response.status_code, 422)

    async def test_valid_and_empty(self):
        result = {"wallets": [{"address": A, "hop": 0, "transaction_count": 0}], "transactions": [], "edges": []}
        with patch("app.main.trace_wallet", new=AsyncMock(return_value=result)) as trace:
            response = await self.client.post("/investigate", json={"wallet_address": " " + A + " ", "max_hops": 0})
        self.assertEqual(response.status_code, 200)
        self.assertIn("wallet_risks", response.json()["analytics"])
        trace.assert_awaited_once_with(A, 0)

    async def test_upstream_failure(self):
        with patch("app.main.trace_wallet", new=AsyncMock(side_effect=BlockchainUnavailable())):
            response = await self.client.post("/investigate", json={"wallet_address": A})
        self.assertEqual(response.status_code, 502)

    async def test_provider_errors_and_empty(self):
        with patch.dict(os.environ, {"ETHERSCAN_API_KEY": "secret"}):
            for body, empty in [({"status": "0", "message": "No transactions found"}, True),
                                ({"status": "0", "result": "secret"}, False)]:
                async with httpx.AsyncClient(transport=httpx.MockTransport(
                    lambda request: httpx.Response(200, json=body))) as client:
                    if empty:
                        self.assertEqual(await _etherscan_request({}, client), [])
                    else:
                        with self.assertRaises(BlockchainUnavailable):
                            await _etherscan_request({}, client)
            async with httpx.AsyncClient(transport=httpx.MockTransport(
                lambda request: httpx.Response(200, json={"status": "1", "result": [{}]}))) as client:
                with self.assertRaises(BlockchainUnavailable):
                    await _transactions(A, "txlist", "normal", 1, 20, client)

    async def test_trace_deduplicates_shared_transactions(self):
        tx = Transaction(hash="0xabc", block_number=1, timestamp=1, from_address=A,
                         to_address=B, value="1", asset="ETH", transaction_type="normal")
        with patch("app.services.tracer.get_transactions", new=AsyncMock(return_value=[tx])) as get:
            result = await trace_wallet(A, 1)
        self.assertEqual(get.await_count, 2)
        self.assertEqual(len(result["transactions"]), 1)
        self.assertEqual(len(result["wallets"]), 2)
