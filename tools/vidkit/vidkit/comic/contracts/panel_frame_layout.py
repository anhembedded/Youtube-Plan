"""Abstract panel layout contract for `vidkit.comic` (VK-156)."""
from __future__ import annotations

from abc import abstractmethod

from vidkit.scene import Layer

__all__ = ["PanelFrameLayout"]


class PanelFrameLayout(Layer):
    """Layer that clips a picture or child layer into a normalized comic panel polygon.

    >>> sorted(PanelFrameLayout.__abstractmethods__)
    ['draw', 'kind', 'panel_polygon', 'source', 'span', 'text']
    """

    @abstractmethod
    def panel_polygon(self, t: float, size: tuple[int, int]) -> tuple[tuple[float, float], ...]:
        """Return pixel vertices `(x, y)` of the panel mask at scene second `t`."""
