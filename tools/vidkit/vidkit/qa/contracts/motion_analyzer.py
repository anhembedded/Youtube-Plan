"""Contract for numerical motion analysis across scenes (VK-125, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import Ctx
from vidkit.scene import Scene

__all__ = ["MotionAnalyzer"]


class MotionAnalyzer(ABC):
    """Computes numerical motion metrics per scene using only `Scene` and `Layer.motion_samples`.

    >>> MotionAnalyzer.analyze.__name__
    'analyze'
    """

    @abstractmethod
    def analyze(self, scene: Scene, ctx: Ctx, step_s: float = 0.25) -> list[dict[str, object]]:
        """Return list of `{name, max_speed_px_s, still_seconds, pan_px, blur_active}` dicts."""
