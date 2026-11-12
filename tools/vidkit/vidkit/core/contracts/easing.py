"""The abstract easing curve (VK-09)."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["Easing"]


class Easing(ABC):
    """Maps progress `u` to a value. `value` clamps `u` to 0..1 first, so every curve starts at 0 and ends at 1 (a spring may overshoot between).

    >>> sorted(Easing.__abstractmethods__)
    ['_shape']
    """

    def value(self, u: float) -> float:
        return self._shape(max(0.0, min(1.0, u)))

    @abstractmethod
    def _shape(self, u: float) -> float:
        """The curve on 0..1; must return 0 at 0 and 1 at 1 and be continuous."""
