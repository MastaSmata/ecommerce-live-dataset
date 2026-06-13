"""Simple cache utilities.

NOTE: CSV reads are forbidden at runtime. This module provides a
generic in-memory cache helper for non-IO results. Do NOT perform
file system reads here. Use the DB layer for runtime data access.
"""

from functools import lru_cache
from typing import Callable, Any


def cached_fetch(fn: Callable[..., Any]):
    """LRU-cached wrapper for data fetch functions.

    Usage:
        @cached_fetch
        def fetch_table(name):
            return ...
    """

    cached = lru_cache(maxsize=32)(fn)

    def wrapper(*args, **kwargs):
        return cached(*args, **kwargs)

    return wrapper


def load_csv_cached(*args, **kwargs):
    """Deprecated placeholder.

    If this is called at runtime it indicates CSV access in the API.
    Raise an error to enforce the new architecture.
    """
    raise RuntimeError(
        "CSV reads are not allowed at runtime. Use the database layer instead."
    )
