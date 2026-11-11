"""Tries ffprobe first and falls back to `ffmpeg -i` when ffprobe is not installed."""
from __future__ import annotations

from pathlib import Path

from vidkit.core import MediaFacts
from vidkit.qa import MediaProbe

from ..models.errors import ToolNotFound

__all__ = ["FallbackProbe"]


class FallbackProbe(MediaProbe):
    """Uses `primary`; only when it reports that its tool is missing, uses `fallback`.

    >>> FallbackProbe(None, None).facts.__name__
    'facts'
    """

    def __init__(self, primary: MediaProbe, fallback: MediaProbe) -> None:
        self._primary, self._fallback = primary, fallback

    def facts(self, path: Path) -> MediaFacts:
        try:
            return self._primary.facts(path)
        except ToolNotFound:
            return self._fallback.facts(path)
