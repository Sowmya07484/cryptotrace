import math
import time
from collections import OrderedDict, deque


class SlidingWindowLimiter:
    """Per process limits. Full client capacity rejects new identities until expiry."""

    def __init__(self, limit=10, window=60, max_clients=10000, clock=time.monotonic):
        self.limit = limit
        self.window = window
        self.max_clients = max_clients
        self.clock = clock
        self.clients = OrderedDict()

    def check(self, client: str) -> int:
        """Return zero when allowed, otherwise seconds until retry."""
        now = self.clock()
        cutoff = now - self.window
        # Entries are ordered by their most recent accepted request.
        while self.clients:
            key, hits = next(iter(self.clients.items()))
            if hits[-1] > cutoff:
                break
            del self.clients[key]
        hits = self.clients.get(client)
        if hits is None:
            if len(self.clients) >= self.max_clients:
                oldest = next(iter(self.clients.values()))
                return max(1, math.ceil(oldest[-1] + self.window - now))
            hits = self.clients[client] = deque()
        while hits and hits[0] <= cutoff:
            hits.popleft()
        if len(hits) >= self.limit:
            return max(1, math.ceil(hits[0] + self.window - now))
        hits.append(now)
        self.clients.move_to_end(client)
        return 0
