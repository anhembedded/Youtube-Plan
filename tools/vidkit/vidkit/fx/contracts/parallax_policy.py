"""Contract for 2.5D depth-layered parallax motion (VK-120, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Span

__all__ = ["ParallaxPolicy"]


class ParallaxPolicy(ABC):
    """Computes `(dx_px, dy_px)` shift for a layer of normalized `depth` at `t`.

    >>> ParallaxPolicy.shift.__name__
    'shift'
    """

    @abstractmethod
    def shift(self, depth: float, t: float, span: Span, amplitude_px: float = 40.0) -> tuple[float, float]:
        """Return `(dx_px, dy_px)` at scene second `t`."""
