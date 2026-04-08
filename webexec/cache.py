"""
In-memory cache for webexec package.
"""

import time
from typing import Dict, Optional

class Cache:
    """Simple in-memory cache with timestamp support."""
    
    def __init__(self):
        self._cache: Dict[str, tuple] = {}
    
    def get(self, key: str) -> Optional[str]:
        """Get cached content if available."""
        if key in self._cache:
            content, timestamp = self._cache[key]
            return content
        return None
    
    def set(self, key: str, value: str) -> None:
        """Cache content with current timestamp."""
        self._cache[key] = (value, time.time())
    
    def clear(self) -> None:
        """Clear all cached content."""
        self._cache.clear()
    
    def size(self) -> int:
        """Return number of cached items."""
        return len(self._cache)

# Global cache instance
_cache = Cache()

def get_cache() -> Cache:
    """Get the global cache instance."""
    return _cache

def clear_cache() -> None:
    """Clear the global cache."""
    _cache.clear()
