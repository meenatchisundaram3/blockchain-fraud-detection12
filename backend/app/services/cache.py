import time
import threading
from typing import Any, Optional

class SimpleTTLCache:
    def __init__(self, default_ttl: int = 300):
        self.default_ttl = default_ttl
        self._cache = {}
        self._lock = threading.Lock()

    def get(self, key: str) -> Optional[Any]:
        """Fetch a value from cache if it exists and has not expired."""
        with self._lock:
            if key in self._cache:
                val, expiry = self._cache[key]
                if time.time() < expiry:
                    return val
                else:
                    # Expired, clean up
                    del self._cache[key]
            return None

    def set(self, key: str, value: Any, ttl: Optional[int] = None) -> None:
        """Set a value in the cache with a specific or default TTL."""
        with self._lock:
            seconds_to_live = ttl if ttl is not None else self.default_ttl
            expiry = time.time() + seconds_to_live
            self._cache[key] = (value, expiry)

    def clear(self) -> None:
        """Clear all cache values."""
        with self._lock:
            self._cache.clear()

# Global search caching service instance (default 5 mins TTL)
search_cache = SimpleTTLCache(default_ttl=300)
