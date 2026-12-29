import asyncio
import time
from collections import OrderedDict

from app.observability import event


class AsyncTTLCache:
    """Bounded process-local cache with shared work for concurrent misses."""

    def __init__(self, ttl=30, capacity=512, clock=time.monotonic):
        self.ttl = ttl
        self.capacity = capacity
        self.clock = clock
        self.entries = OrderedDict()
        self.pending = {}
        self.generation = 0

    def clear(self):
        """Invalidate entries and prevent earlier work from repopulating them."""
        self.generation += 1
        self.entries.clear()
        self.pending.clear()

    async def get_or_create(self, key, factory):
        entry = self.entries.get(key)
        if entry is not None:
            expires, value = entry
            if expires > self.clock():
                self.entries.move_to_end(key)
                event("transaction_cache", outcome="hit")
                return value
            del self.entries[key]
        task = self.pending.get(key)
        event("transaction_cache", outcome="shared" if task else "miss")
        if task is None:
            generation = self.generation

            async def populate():
                try:
                    value = await factory()
                    if generation == self.generation:
                        self.entries[key] = (self.clock() + self.ttl, value)
                        self.entries.move_to_end(key)
                        while len(self.entries) > self.capacity:
                            self.entries.popitem(last=False)
                    return value
                finally:
                    if generation == self.generation:
                        self.pending.pop(key, None)
            task = asyncio.create_task(populate())
            # Retrieve exceptions even if every waiting request disconnects.
            task.add_done_callback(lambda done: None if done.cancelled() else done.exception())
            self.pending[key] = task
        return await asyncio.shield(task)
