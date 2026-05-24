from __future__ import annotations

import time
from collections import deque


class UserRateLimiter:
    def __init__(self, max_requests_per_minute: int) -> None:
        self.max_requests = max_requests_per_minute
        self.window_seconds = 60.0
        self._requests: dict[int, deque[float]] = {}

    def allow(self, user_id: int) -> bool:
        now = time.time()
        bucket = self._requests.setdefault(user_id, deque())

        while bucket and now - bucket[0] > self.window_seconds:
            bucket.popleft()

        if len(bucket) >= self.max_requests:
            return False

        bucket.append(now)
        return True
