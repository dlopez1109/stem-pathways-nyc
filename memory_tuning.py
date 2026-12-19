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
import threading
import time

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
        gc.collect(2 if full else 1)
        if _LIBC is not None:
            _LIBC.malloc_trim(0)
    except Exception:
        return False
    return True


limit_malloc_arenas()
