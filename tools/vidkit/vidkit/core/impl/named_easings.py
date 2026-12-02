"""Named easing curves: power, expo, back, elastic, bounce, hold and cubic Bezier (VK-130, D-199 section 3.3)."""
from __future__ import annotations

import math

from ..contracts.easing import Easing

__all__ = ["BackEasing", "BounceEasing", "CubicBezierEasing", "ElasticEasing", "ExpoEasing", "HoldEasing", "PowerEasing"]


def _mode(f, mode: str):
    """Build the in, out or in-out version of an ease-in function `f`."""
    if mode == "in":
        return f
    if mode == "out":
        return lambda u: 1.0 - f(1.0 - u)
    return lambda u: f(2 * u) / 2.0 if u < 0.5 else 1.0 - f(2 * (1.0 - u)) / 2.0


class PowerEasing(Easing):
    """`u ** power` in the chosen mode (`in`, `out`, `in_out`): power 2 is quad, 3 cubic, 4 quart, 5 quint.

    >>> PowerEasing(3, "in").value(0.5)
    0.125
    """

    def __init__(self, power: int, mode: str) -> None:
        self._f = _mode(lambda u: u ** power, mode)

    def _shape(self, u: float) -> float:
        return self._f(u)


class ExpoEasing(Easing):
    """Exponential growth `2 ** (10 (u - 1))`, pinned to 0 at 0.

    >>> ExpoEasing("in").value(0.0)
    0.0
    """

    def __init__(self, mode: str) -> None:
        self._f = _mode(lambda u: 0.0 if u <= 0.0 else 2.0 ** (10.0 * (u - 1.0)), mode)

    def _shape(self, u: float) -> float:
        return self._f(u)


class BackEasing(Easing):
    """Pulls back before it goes (`in`) or overshoots before it settles (`out`).

    >>> BackEasing("in").value(0.2) < 0.0
    True
    """

    def __init__(self, mode: str, overshoot: float = 1.70158) -> None:
        self._f = _mode(lambda u: u * u * ((overshoot + 1.0) * u - overshoot), mode)

    def _shape(self, u: float) -> float:
        return self._f(u)


class ElasticEasing(Easing):
    """A wobble around the end value that dies out.

    >>> ElasticEasing("out").value(1.0)
    1.0
    """

    def __init__(self, mode: str) -> None:
        def ease_in(u: float) -> float:
            return 0.0 if u <= 0.0 else 1.0 if u >= 1.0 else -(2.0 ** (10.0 * u - 10.0)) * math.sin((u * 10.0 - 10.75) * (2.0 * math.pi / 3.0))
        self._f = _mode(ease_in, mode)

    def _shape(self, u: float) -> float:
        return self._f(u)


class BounceEasing(Easing):
    """A ball that lands and bounces to rest.

    >>> BounceEasing("out").value(1.0)
    1.0
    """

    def __init__(self, mode: str) -> None:
        self._f = _mode(lambda u: 1.0 - self._out(1.0 - u), mode)

    @staticmethod
    def _out(u: float) -> float:
        n, d = 7.5625, 2.75
        if u < 1 / d:
            return n * u * u
        if u < 2 / d:
            u -= 1.5 / d
            return n * u * u + 0.75
        if u < 2.5 / d:
            u -= 2.25 / d
            return n * u * u + 0.9375
        u -= 2.625 / d
        return n * u * u + 0.984375

    def _shape(self, u: float) -> float:
        return self._f(u)


class HoldEasing(Easing):
    """Stays at the start value, then jumps at the end (a step).

    >>> (HoldEasing().value(0.99), HoldEasing().value(1.0))
    (0.0, 1.0)
    """

    def _shape(self, u: float) -> float:
        return 1.0 if u >= 1.0 else 0.0


class CubicBezierEasing(Easing):
    """The CSS `cubic-bezier(x1, y1, x2, y2)` curve; `x1` and `x2` stay in 0..1 so time moves forward.

    >>> round(CubicBezierEasing(0.25, 0.1, 0.25, 1.0).value(0.5), 3)
    0.802
    """

    def __init__(self, x1: float, y1: float, x2: float, y2: float) -> None:
        if not (0.0 <= x1 <= 1.0 and 0.0 <= x2 <= 1.0):
            raise ValueError("a Bezier easing needs x1 and x2 between 0 and 1")
        self._p = (x1, y1, x2, y2)

    def _axis(self, a: float, b: float, s: float) -> float:
        return 3 * a * s * (1 - s) ** 2 + 3 * b * s * s * (1 - s) + s ** 3

    def _shape(self, u: float) -> float:
        x1, y1, x2, y2 = self._p
        if u <= 0.0 or u >= 1.0:
            return u
        lo, hi = 0.0, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2.0
            lo, hi = (mid, hi) if self._axis(x1, x2, mid) < u else (lo, mid)
        return self._axis(y1, y2, (lo + hi) / 2.0)
