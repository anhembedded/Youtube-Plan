"""Displacement fields: wave, bend and pins (VK-136)."""
from __future__ import annotations

import math
from collections.abc import Sequence

from ..contracts.warp_field import WarpField
from ..models.warp_pin import WarpPin

_HOLD = 1.0 / (0.3 ** 2 + 1e-4) ** 2   # weight of the still frame: a pin 0.3 of the frame away counts as much as the frame

__all__ = ["BendField", "PinField", "WaveField"]


class WaveField(WarpField):
    """A sideways ripple that runs down the picture: amplitude and wavelength are frame shares, `speed` is waves per second.

    >>> WaveField(0.0, 0.2, 1.0).displacement(0.3, 0.3, 1.0)
    (0.0, 0.0)
    """

    def __init__(self, amplitude: float, wavelength: float, speed: float) -> None:
        self._a, self._w, self._s = amplitude, wavelength, speed

    def displacement(self, x: float, y: float, t: float) -> tuple[float, float]:
        return (self._a * math.sin(2 * math.pi * (y / self._w - self._s * t)), 0.0)

    def describe(self) -> str:
        return f"wave amplitude={self._a:g} wavelength={self._w:g} speed={self._s:g}; max shift {self._a:g} of the width"


class BendField(WarpField):
    """The picture bows sideways: the middle moves by `amount` of the width, the top and bottom stay.

    >>> BendField(0.1).displacement(0.5, 0.5, 0.0)
    (0.1, 0.0)
    """

    def __init__(self, amount: float) -> None:
        self._amount = amount

    def displacement(self, x: float, y: float, t: float) -> tuple[float, float]:
        return (self._amount * math.sin(math.pi * y), 0.0)

    def describe(self) -> str:
        return f"bend amount={self._amount:g}; max shift {abs(self._amount):g} of the width"


class PinField(WarpField):
    """Pins pull the picture by inverse-distance weights; a point right on a pin moves exactly as the pin does.

    >>> PinField([WarpPin((0.5, 0.5), (0.6, 0.5))]).displacement(0.5, 0.5, 0.0)[0] > 0.09
    True
    """

    def __init__(self, pins: Sequence[WarpPin]) -> None:
        self._pins = tuple(pins)

    def displacement(self, x: float, y: float, t: float) -> tuple[float, float]:
        num_x = num_y = den = 0.0
        for p in self._pins:
            d2 = (x - p.at[0]) ** 2 + (y - p.at[1]) ** 2
            w = 1.0 / (d2 + 1e-4) ** 2
            num_x, num_y, den = num_x + w * (p.to[0] - p.at[0]), num_y + w * (p.to[1] - p.at[1]), den + w
        den += _HOLD   # the frame itself holds still, so a far-away point barely moves
        return (num_x / den, num_y / den)

    def describe(self) -> str:
        far = max((math.hypot(p.to[0] - p.at[0], p.to[1] - p.at[1]) for p in self._pins), default=0.0)
        return f"pins n={len(self._pins)}; max shift {far:g} of the frame"
