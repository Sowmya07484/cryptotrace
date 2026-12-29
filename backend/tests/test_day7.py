import asyncio
import json
import unittest
from unittest.mock import AsyncMock, patch

import httpx

from app.main import app
from app.observability import event
from app.services.cache import AsyncTTLCache
from app.services.limits import SlidingWindowLimiter
from intelligence.entity.entity_analysis import analyze_entities
from intelligence.wallet_behavior import analyze_wallet_behavior
from intelligence.behavioral_analysis import analyze_behavior
from intelligence.risk_factors import build_risk_factors
from intelligence.risk_scoring import calculate_wallet_risks

A = "0x" + "1" * 40
B = "0x" + "2" * 40


class LimitsTests(unittest.TestCase):
    def test_window_capacity_and_expiry(self):
        now = [0.0]
        limiter = SlidingWindowLimiter(limit=2, window=10, max_clients=1, clock=lambda: now[0])
        self.assertEqual(limiter.check("a"), 0)
        self.assertEqual(limiter.check("a"), 0)
        self.assertEqual(limiter.check("a"), 10)
        self.assertEqual(limiter.check("b"), 10)
        now[0] = 10
        self.assertEqual(limiter.check("b"), 0)


class CacheTests(unittest.IsolatedAsyncioTestCase):
    async def test_shared_expiry_failure_and_invalidation(self):
        now = [0]
        cache = AsyncTTLCache(ttl=5, capacity=1, clock=lambda: now[0])
        factory = AsyncMock(return_value="value")
        self.assertEqual(await asyncio.gather(
            cache.get_or_create("a", factory), cache.get_or_create("a", factory)
        ), ["value", "value"])
        factory.assert_awaited_once()
        now[0] = 5
        await cache.get_or_create("a", factory)
        self.assertEqual(factory.await_count, 2)
        failure = AsyncMock(side_effect=ValueError())
        with self.assertRaises(ValueError):
            await cache.get_or_create("b", failure)
        await cache.get_or_create("b", factory)
        self.assertNotIn("a", cache.entries)
        cache.clear()
        self.assertFalse(cache.entries)

    async def test_clear_during_inflight(self):
        cache = AsyncTTLCache()
        started, release = asyncio.Event(), asyncio.Event()

        async def slow():
            started.set()
            await release.wait()
            return 1

        task = asyncio.create_task(cache.get_or_create("a", slow))
        await started.wait()
        cache.clear()
        release.set()
        self.assertEqual(await task, 1)
        self.assertFalse(cache.entries)


class ApiTests(unittest.IsolatedAsyncioTestCase):
    async def test_rate_limit_and_cors(self):
        limiter = SlidingWindowLimiter(limit=1)
        result = {"wallets": [], "transactions": [], "edges": []}
        with patch("app.main.limiter", limiter), patch("app.main.trace_wallet", new=AsyncMock(return_value=result)):
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
                first = await client.post("/investigate", json={"wallet_address": A})
                second = await client.post("/investigate", json={"wallet_address": A},
                                           headers={"Origin": "https://cryptotrace-one.vercel.app"})
                health = await client.get("/")
        self.assertEqual(first.status_code, 200)
        self.assertIn("x-request-id", first.headers)
        self.assertEqual(second.status_code, 429)
        self.assertGreater(int(second.headers["retry-after"]), 0)
        self.assertIn("access-control-allow-origin", second.headers)
        self.assertEqual(health.status_code, 200)


class AnalyticsTests(unittest.TestCase):
    def test_pipeline_with_known_entity_and_transfer(self):
        wallets = [{"address": A, "hop": 0, "transaction_count": 1,
                    "entity": {"known": True, "entity_name": "Example"}},
                   {"address": B, "hop": 1, "transaction_count": 1}]
        transactions = [{"from_address": A, "to_address": B, "asset": "eth", "timestamp": 10}]
        edges = [{"from": A, "to": B, "asset": "eth"}]
        behavior = analyze_behavior(wallets, transactions, edges)
        entities = analyze_entities(wallets, transactions, edges)
        profiles = analyze_wallet_behavior(wallets, transactions, edges, behavior, entities)
        factors = build_risk_factors(profiles, behavior, entities)
        risks = calculate_wallet_risks(factors)
        self.assertEqual(entities["summary"]["known_wallets"], 1)
        self.assertEqual(profiles["wallet_profiles"][0]["behavior"]["outgoing_transaction_count"], 1)
        self.assertEqual(profiles["wallet_profiles"][1]["behavior"]["incoming_transaction_count"], 1)
        self.assertEqual(risks["summary"]["wallets_analyzed"], 2)
        self.assertTrue(all(0 <= r["risk_score"] <= 100 for r in risks["wallet_risks"]))

    def test_structured_event(self):
        with self.assertLogs("cryptotrace.events", level="INFO") as logs:
            event("example", status=502)
        payload = json.loads(logs.records[0].getMessage())
        self.assertEqual(payload["event"], "example")
        self.assertEqual(payload["status"], 502)


class ProviderTests(unittest.IsolatedAsyncioTestCase):
    async def test_cache_copies_and_requires_configuration(self):
        import os
        from app.models.transaction import Transaction
        from app.services.blockchain import get_transactions, transaction_cache, BlockchainNotConfigured

        tx = Transaction(hash="hash", block_number=1, timestamp=1, from_address=A,
                         to_address=B, value="1", asset="ETH", transaction_type="normal")
        transaction_cache.clear()
        try:
            with patch.dict(os.environ, {"ETHERSCAN_API_KEY": "secret"}), patch(
                "app.services.blockchain._fetch_transactions", new=AsyncMock(return_value=[tx])
            ) as fetch:
                first = await get_transactions(A)
                first[0].value = "changed"
                second = await get_transactions(A.upper())
                self.assertEqual(second[0].value, "1")
                fetch.assert_awaited_once()
            with patch("app.services.blockchain.etherscan_api_key", return_value=None):
                with self.assertRaises(BlockchainNotConfigured):
                    await get_transactions(A)
        finally:
            transaction_cache.clear()

    async def test_provider_failure_does_not_log_key(self):
        import os
        from app.services.blockchain import _etherscan_request, BlockchainUnavailable

        with patch.dict(os.environ, {"ETHERSCAN_API_KEY": "secret-key"}):
            async with httpx.AsyncClient(transport=httpx.MockTransport(
                lambda request: httpx.Response(503)
            )) as client:
                with self.assertLogs("cryptotrace.events", level="INFO") as logs:
                    with self.assertRaises(BlockchainUnavailable):
                        await _etherscan_request({"action": "txlist"}, client)
        self.assertNotIn("secret-key", " ".join(logs.output))
        self.assertIn("blockchain_request_failed", " ".join(logs.output))


class EntityTests(unittest.TestCase):
    def test_labels_ignore_invalid_and_other_chains(self):
        import tempfile
        from pathlib import Path
        from intelligence.entity import entity_lookup

        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "accounts.csv"
            path.write_text(
                "address,chainId,label,nameTag\n"
                f"{A},1,exchange,Example\n"
                f"{B},2,exchange,Other chain\n"
                "0xinvalid,1,exchange,Invalid\n",
                encoding="utf-8",
            )
            with patch.object(entity_lookup, "ACCOUNTS_FILE", path):
                index = entity_lookup._load_entity_labels()
            self.assertEqual(set(index), {A})
            with patch.object(entity_lookup, "ENTITY_INDEX", index):
                self.assertTrue(entity_lookup.lookup_entity(A)["known"])
                self.assertFalse(entity_lookup.lookup_entity(B)["known"])

    def test_missing_dataset_is_optional(self):
        import tempfile
        from pathlib import Path
        from intelligence.entity import entity_lookup

        with tempfile.TemporaryDirectory() as directory:
            with patch.object(entity_lookup, "ACCOUNTS_FILE", Path(directory) / "missing.csv"):
                self.assertEqual(entity_lookup._load_entity_labels(), {})
