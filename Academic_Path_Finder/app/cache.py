# app/cache.py
from typing import Optional

class MockRedisCache:
    def __init__(self):
        self._storage = {}

    def get(self, key: str) -> Optional[str]:
        return self._storage.get(key)

    def setex(self, key: str, time: int, value: str):
        self._storage[key] = value

cache_layer = MockRedisCache()