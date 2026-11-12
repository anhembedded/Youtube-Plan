"""The abstract blend between two values."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["Interpolator"]

Number = float | tuple[float, ...]


class Interpolator(ABC):
    """Blends `a` and `b` by `t`; `t` is not clamped, so an overshooting easing can pass through.

    >>> sorted(Interpolator.__abstractmethods__)
    ['blend']
    """

    @abstractmethod
    def blend(self, a: Number, b: Number, t: float) -> Number:
        """`a` at `t = 0`, `b` at `t = 1`; `a` and `b` are both numbers or tuples of one length (`ValueError` otherwise)."""
