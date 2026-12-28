from collections import Counter, deque

from app.services.blockchain import get_transactions, transaction_key
from intelligence.entity.entity_service import enrich_wallets

MAX_WALLETS_PER_HOP = 10


async def trace_wallet(start_address: str, max_hops: int = 2):
    start_address = start_address.strip()
    visited = {start_address.lower()}
    queue = deque([(start_address, 0)])
    scheduled = Counter({0: 1})
    wallets, edges, all_transactions = [], [], []
    seen_transactions = set()
    truncated = False

    while queue:
        current_address, current_hop = queue.popleft()
        transactions = await get_transactions(current_address, page=1, offset=20)
        wallet_transactions = []
        for tx in transactions:
            tx_data = tx.model_dump()
            wallet_transactions.append(tx_data)
            key = transaction_key(tx)
            if key not in seen_transactions:
                seen_transactions.add(key)
                all_transactions.append(tx_data)

            if tx.from_address.lower() != current_address.lower() or not tx.to_address:
                continue
            edges.append({
                "from": tx.from_address, "to": tx.to_address,
                "transaction_hash": tx.hash, "asset": tx.asset, "value": tx.value,
                "transaction_type": tx.transaction_type, "hop": current_hop + 1,
            })
            if current_hop < max_hops:
                destination = tx.to_address.lower()
                if destination not in visited:
                    if scheduled[current_hop + 1] >= MAX_WALLETS_PER_HOP:
                        truncated = True
                        continue
                    visited.add(destination)
                    scheduled[current_hop + 1] += 1
                    queue.append((tx.to_address, current_hop + 1))

        wallets.append({
            "address": current_address, "hop": current_hop,
            "transaction_count": len(wallet_transactions), "transactions": wallet_transactions,
        })

    enriched_wallets = enrich_wallets(wallets)
    return {
        "wallet_address": start_address, "network": "ethereum", "max_hops": max_hops,
        "wallets": enriched_wallets, "edges": edges, "transactions": all_transactions,
        "tracing": {"wallets_traced": len(enriched_wallets),
                    "max_wallets_per_hop": MAX_WALLETS_PER_HOP, "truncated": truncated},
    }
