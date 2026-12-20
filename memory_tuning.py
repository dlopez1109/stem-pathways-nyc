"""Keep the server's memory use low on small Render instances.

Streamlit runs every visitor's session in its own thread. On Linux, glibc
gives threads their own memory pools ("arenas") and rarely hands freed memory
back to the operating system, so memory use climbs over time until Render
stops the instance for going over its limit.

Two fixes:
- limit_malloc_arenas() caps the number of pools so threads share them.
- release_free_memory() runs garbage collection and returns freed memory to
  the operating system. It is rate-limited so it costs almost nothing.

Both do nothing on systems without glibc (for example macOS while developing).
"""

from __future__ import annotations

import ctypes
import gc
import logging
import os
import threading
import time

logger = logging.getLogger("stem_pathways.memory")

_M_ARENA_MAX = -8  # glibc mallopt option number


def _load_libc():
    try:
        libc = ctypes.CDLL("libc.so.6")
        libc.malloc_trim  # noqa: B018 - confirms this is glibc
        libc.mallopt  # noqa: B018
        return libc
    except (OSError, AttributeError):
        return None


_LIBC = _load_libc()
_lock = threading.Lock()
_last_release = 0.0


def limit_malloc_arenas(max_arenas: int = 2) -> bool:
    if _LIBC is None:
        return False
    try:
        return bool(_LIBC.mallopt(_M_ARENA_MAX, int(max_arenas)))
    except Exception:
        return False


_release_count = 0


def release_free_memory(min_interval_seconds: float = 90.0) -> bool:
    """Give freed memory back to the system, at most once per interval.

    A full garbage collection pauses every visitor for a moment, so it runs
    only every fifth time (about every 7 minutes); the other times use the
    much faster young-generation collection.
    """

    global _last_release, _release_count
    now = time.monotonic()
    with _lock:
        if now - _last_release < min_interval_seconds:
            return False
        _last_release = now
        _release_count += 1
        full = _release_count % 5 == 0
    try:
        if current_rss_mb() >= soft_limit_mb():
            relieve_memory_pressure()
            full = True
        gc.collect(2 if full else 1)
        if _LIBC is not None:
            _LIBC.malloc_trim(0)
    except Exception:
        return False
    return True


def current_rss_mb() -> float:
    """This process's memory in MB (Linux /proc; 0 when unavailable)."""

    try:
        with open("/proc/self/statm", "r", encoding="ascii") as handle:
            resident_pages = int(handle.read().split()[1])
        return resident_pages * os.sysconf("SC_PAGE_SIZE") / (1024 * 1024)
    except Exception:
        return 0.0


def soft_limit_mb() -> float:
    """Memory level that triggers cache clearing.

    Defaults to 400 MB, safely under Render's 512 MB Starter limit. Set
    SP_MEMORY_SOFT_LIMIT_MB on Render after upgrading (for example 1600 on a
    2 GB instance).
    """

    try:
        return float(os.environ.get("SP_MEMORY_SOFT_LIMIT_MB") or 400)
    except ValueError:
        return 400.0


def relieve_memory_pressure() -> None:
    """Empty caches that can be rebuilt, so Render does not stop the server."""

    try:
        import perf_cache

        for cache in list(getattr(perf_cache, "_CACHES", {}).values()):
            cache.clear()
    except Exception:
        pass
    logger.warning(
        "memory_pressure_relief rss_mb=%.1f limit_mb=%.0f",
        current_rss_mb(),
        soft_limit_mb(),
    )


limit_malloc_arenas()
