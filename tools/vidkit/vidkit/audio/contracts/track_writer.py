"""The abstract writer of audio tracks."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["TrackWriter"]


class TrackWriter(ABC):
    """Writes a track file.

    >>> sorted(TrackWriter.__abstractmethods__)
    ['silence']
    """

    @abstractmethod
    def silence(self, path: Path, seconds: float) -> Path:
        """Write `seconds` of silence to `path` and return it."""
