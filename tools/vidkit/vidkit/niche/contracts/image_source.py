"""The abstract supplier of pictures."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import Picture

__all__ = ["ImageSource"]


class ImageSource(ABC):
    """Loads a picture and measures its backdrop colour.

    >>> sorted(ImageSource.__abstractmethods__)
    ['load']
    """

    @abstractmethod
    def load(self, path: Path) -> Picture:
        """The picture at `path`; raises VidkitError naming the file when it cannot be used."""

    def size(self, path: Path) -> tuple[int, int]:
        """The source dimensions. File adapters can read them without decoding pixels."""
        return self.load(path).image.size
