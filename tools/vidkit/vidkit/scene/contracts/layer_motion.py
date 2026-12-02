"""Contract for per-layer motion and named enter/exit/emphasis presets (VK-114, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Span

__all__ = ["LayerMotion"]


class LayerMotion(ABC):
    """Evaluates `(dx, dy, scale, opacity, rotate_deg)` at scene second `t` within `span`.

    >>> LayerMotion.sample.__name__
    'sample'
    """

    @abstractmethod
    def sample(self, t: float, span: Span) -> tuple[float, float, float, float, float]:
        """Return `(dx_px, dy_px, scale, opacity, rotate_deg)` at `t`."""
