"""The abstract mix of two frames (VK-11)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.types import Frame

__all__ = ["FrameBlender"]


class FrameBlender(ABC):
    """Mixes two opaque frames of one size.

    >>> sorted(FrameBlender.__abstractmethods__)
    ['blend']
    """

    @abstractmethod
    def blend(self, a: Frame, b: Frame, u: float) -> Frame:
        """`a` at `u = 0`, `b` at `u = 1`; an opaque frame of the same size; `ValueError` when the sizes differ."""
