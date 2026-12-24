"""The source pixels shared by the picture references of a build."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import Picture
from vidkit.fx import PictureTone

__all__ = ["PictureCache"]


class PictureCache(ABC):
    @abstractmethod
    def load(self, path: Path, revision: tuple[int, ...], tone: PictureTone | None) -> Picture:
        """Return the decoded image, with the requested tone if any."""

    @abstractmethod
    def fingerprint(self, path: Path, revision: tuple[int, ...]) -> str:
        """Return the content identity of the build's source file revision."""
