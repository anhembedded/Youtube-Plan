"""Factory port for creating Canvas instances without concrete class coupling (PRB-9, EPIC-016G)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.types import Colour
from .canvas import Canvas

__all__ = ["CanvasFactory"]


class CanvasFactory(ABC):
    """Creates opaque RGBA canvases of a given size and optional background colour.

    >>> from vidkit.core import PillowCanvasFactory
    >>> PillowCanvasFactory().create((4, 4), (0, 0, 0)).size
    (4, 4)
    """

    @abstractmethod
    def create(self, size: tuple[int, int], background: Colour | None = None) -> Canvas:
        """Returns a fresh Canvas of `size` (even width/height >= 2), filled with `background` if provided."""
        raise NotImplementedError

    @abstractmethod
    def create_clear(self, size: tuple[int, int]) -> Canvas:
        """Returns a fresh Canvas of `size` with every pixel fully transparent: the surface a wrapping layer draws its inner layer on, so what lies under it still shows (VK-140)."""
        raise NotImplementedError
