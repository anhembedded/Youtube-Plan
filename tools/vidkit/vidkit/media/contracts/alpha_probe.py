"""Contract for asking a video file whether it really has an alpha channel (VK-140, D-200)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["AlphaProbe"]


class AlphaProbe(ABC):
    """Reads the pixel format of a video file.

    >>> AlphaProbe.has_alpha.__name__
    'has_alpha'
    """

    @abstractmethod
    def has_alpha(self, path: Path) -> bool:
        """True when the first video stream of `path` has an alpha channel (a pixel format such as `yuva444p10le`)."""
