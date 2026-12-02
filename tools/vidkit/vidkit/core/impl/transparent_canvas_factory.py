"""A canvas factory whose frames start fully transparent, for exports that keep the empty parts clear (VK-140)."""
from __future__ import annotations

from ..contracts.canvas import Canvas
from ..contracts.canvas_factory import CanvasFactory
from ..models.types import Colour
from .pillow_canvas import PillowCanvas

__all__ = ["TransparentCanvasFactory"]


class TransparentCanvasFactory(CanvasFactory):
    """`create` ignores the background colour and gives a clear canvas: what no layer draws stays transparent.

    >>> TransparentCanvasFactory().create((2, 2), (9, 9, 9)).image.getpixel((0, 0))
    (0, 0, 0, 0)
    """

    def create(self, size: tuple[int, int], background: Colour | None = None) -> Canvas:
        return PillowCanvas(size, (0, 0, 0), clear=True)

    def create_clear(self, size: tuple[int, int]) -> Canvas:
        return PillowCanvas(size, (0, 0, 0), clear=True)
