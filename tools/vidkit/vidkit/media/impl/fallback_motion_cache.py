"""A second motion cache for a failed render: the same folder, a renderer with other settings, so another key (VK-96)."""
from __future__ import annotations

from collections.abc import Collection
from pathlib import Path

from vidkit.core import MotionCache, Reporter

from ..models.errors import MediaError, ToolNotFound

__all__ = ["FallbackMotionCache"]


class FallbackMotionCache(MotionCache):
    """Asks `primary`; when it fails to render (not when a tool is missing), reports why and asks `fallback`. Both write into one folder under their own keys, so a
    frame drawn by the fallback is never reused as the primary's. When the fallback fails too, its error is the one raised.

    >>> FallbackMotionCache(None, None, None).__class__.__name__
    'FallbackMotionCache'
    """

    def __init__(self, primary: MotionCache, fallback: MotionCache, reporter: Reporter) -> None:
        self.primary, self.fallback, self._reporter = primary, fallback, reporter

    def _either(self, ask):
        try:
            return ask(self.primary)
        except ToolNotFound:
            raise
        except MediaError as e:
            self._reporter.warn(f"the motion render failed, trying again with the fallback renderer settings: {e}")
            return ask(self.fallback)

    def resolve_sequence(self, request: dict) -> Path:
        return self._either(lambda cache: cache.resolve_sequence(request))

    def resolve_still(self, request: dict, frame: int = 0) -> Path:
        return self._either(lambda cache: cache.resolve_still(request, frame=frame))

    def prune(self, max_entries: int | None = None, max_bytes: int | None = None, pinned: Collection[Path] = ()) -> int:
        return self.primary.prune(max_entries=max_entries, max_bytes=max_bytes, pinned=pinned)
