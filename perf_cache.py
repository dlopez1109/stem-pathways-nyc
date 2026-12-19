"""Caches that survive Streamlit reruns.

Streamlit runs app.py from the top on every click, so dictionaries created in
app.py start empty each time. This module is imported once per server
process, so results stored here are reused on later clicks. Only use it for
pure functions whose answers depend on their input alone (not on the date,
the visitor, or session state).
"""

MAX_ENTRIES_PER_CACHE = 20000

_CACHES = {}


def get_cache(name):
    """Return the shared dictionary for `name`, emptied if it grew too large."""

    cache = _CACHES.setdefault(name, {})
    if len(cache) > MAX_ENTRIES_PER_CACHE:
        cache.clear()
    return cache
