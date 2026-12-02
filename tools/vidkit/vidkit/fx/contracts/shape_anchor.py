"""Contract for mapping source-image subject boxes to screen coordinates (VK-119, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Camera, Rect

__all__ = ["ShapeAnchor"]


class ShapeAnchor(ABC):
    """Converts a source-image box `(x0, y0, x1, y1)` to screen `Rect` at scene second `t`.

    >>> ShapeAnchor.to_screen.__name__
    'to_screen'
    """

    @abstractmethod
    def to_screen(self, camera: Camera, t: float, box: tuple[float, float, float, float],
                  frame_size: tuple[int, int]) -> Rect:
        """Return screen-space `Rect` for `box` under `camera` at `t`."""
