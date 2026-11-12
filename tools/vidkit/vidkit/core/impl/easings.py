"""The easing curves of the channel."""
from __future__ import annotations

import math

from ..contracts.easing import Easing

__all__ = ["LinearEasing", "SmoothStep", "SpringEasing"]


class SmoothStep(Easing):
    """`u * u * (3 - 2u)`, the `ease` of the old render_lib.

    >>> SmoothStep().value(0.5)
    0.5
    """

    def _shape(self, u: float) -> float:
        return u * u * (3 - 2 * u)


class LinearEasing(Easing):
    """`u`.

    >>> LinearEasing().value(2.0)
    1.0
    """

    def _shape(self, u: float) -> float:
        return u


class SpringEasing(Easing):
    """A damped spring: the step response of an under-damped oscillator, run until it has settled (e^-6.9, about 0.001) and scaled so that it ends at exactly 1.

    >>> s = SpringEasing(damping=0.6)
    >>> (s.value(0.0), s.value(1.0), max(s.value(i / 200) for i in range(201)) > 1.0)
    (0.0, 1.0, True)
    """

    def __init__(self, damping: float = 0.6) -> None:
        if not 0 < damping < 1:
            raise ValueError("a spring needs a damping ratio between 0 and 1 (exclusive)")
        self._z = damping
        self._wd = math.sqrt(1 - damping * damping)
        self._span = 6.9 / damping            # in units where the natural frequency is 1

    def _step(self, x: float) -> float:
        return 1 - math.exp(-self._z * x) * (math.cos(self._wd * x) + self._z / self._wd * math.sin(self._wd * x))

    def _shape(self, u: float) -> float:
        return self._step(u * self._span) / self._step(self._span)
