"""The abstract cutter of audio tracks."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["TrackCutter"]


class TrackCutter(ABC):
    """Cuts a part out of a track file (`video-scene` gives each scene the part of the sound that plays during it, VK-59).

    >>> sorted(TrackCutter.__abstractmethods__)
    ['cut']
    """

    @abstractmethod
    def cut(self, source: Path, start: float, seconds: float, out: Path) -> Path:
        """Write the `seconds` of `source` that begin `start` seconds in to `out` (a WAV file) and return it; the source is not changed."""
