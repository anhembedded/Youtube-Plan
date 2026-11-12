"""Straight-line blending of numbers and number tuples."""
from __future__ import annotations

from ..contracts.interpolator import Interpolator, Number

__all__ = ["LinearInterpolator"]


class LinearInterpolator(Interpolator):
    """`a + (b - a) * t`, per component for tuples.

    >>> LinearInterpolator().blend((0, 10), (10, 20), 0.5)
    (5.0, 15.0)
    """

    def blend(self, a: Number, b: Number, t: float) -> Number:
        if isinstance(a, tuple) != isinstance(b, tuple) or (isinstance(a, tuple) and len(a) != len(b)):
            raise ValueError("blend needs two numbers or two tuples of the same length")
        if isinstance(a, tuple):
            return tuple(x + (y - x) * t for x, y in zip(a, b))
        return a + (b - a) * t
