"""Abstract MasterFrame 2.5D motion layer contract for `vidkit.comic` (VK-157)."""
from __future__ import annotations

from abc import abstractmethod

from vidkit.scene import Layer

from ..models import ComicMotionTag

__all__ = ["MasterFrameMotion"]


class MasterFrameMotion(Layer):
    """Layer applying subtle deterministic 2.5D motion (`breath`, `bob`, `parallax`, `slide_in`) to a MasterFrame plate.

    >>> sorted(MasterFrameMotion.__abstractmethods__)
    ['comic_tag', 'draw', 'kind', 'source', 'span', 'text']
    """

    @abstractmethod
    def comic_tag(self) -> ComicMotionTag:
        """Return static `ComicMotionTag` metadata for QA rules."""
