"""The camera move of the old render_lib `move`: crops are interpolated after they are clamped."""
from __future__ import annotations

from typing import Sequence

from ..contracts.camera import CropPath
from ..contracts.easing import Easing
from ..models.camera import Crop, CropKey
from ..models.errors import VidkitError

__all__ = ["FixedPointCropPath"]


class FixedPointCropPath(CropPath):
    """Between two keys: crops of the same width pan (left and top blend linearly); crops of different width zoom about the one fixed point
    that maps the first crop onto the second, at a steady rate `q = r**u`, so every point of the picture travels in a straight line.

    >>> from vidkit.core import LinearEasing
    >>> keys = [CropKey(0.0, Crop(0, 0, 100)), CropKey(2.0, Crop(40, 0, 100))]
    >>> FixedPointCropPath(keys, LinearEasing()).crop_at(1.0)
    Crop(left=20.0, top=0.0, width=100)
    """

    def __init__(self, keys: Sequence[CropKey], easing: Easing) -> None:
        if not keys:
            raise VidkitError("a camera path needs at least one key", fix="give the camera at least one key")
        if any(b.time < a.time for a, b in zip(keys, keys[1:])):
            raise VidkitError("camera keys are not sorted by time", fix="sort the keys by time")
        self._keys, self._easing = tuple(keys), easing

    def crop_at(self, t: float) -> Crop:
        keys = self._keys
        if t < keys[0].time:
            return keys[0].crop
        for a, b in zip(keys, keys[1:]):
            if t <= b.time:
                return self._between(a, b, t)
        return keys[-1].crop

    def _between(self, a: CropKey, b: CropKey, t: float) -> Crop:
        u = self._easing.value((t - a.time) / (b.time - a.time)) if b.time > a.time else 1.0
        ca, cb = a.crop, b.crop
        r = cb.width / ca.width
        if abs(r - 1) < 1e-4:
            return Crop(ca.left + (cb.left - ca.left) * u, ca.top + (cb.top - ca.top) * u, ca.width)
        fx, fy = (cb.left - r * ca.left) / (1 - r), (cb.top - r * ca.top) / (1 - r)
        q = r ** u
        return Crop(fx + (ca.left - fx) * q, fy + (ca.top - fy) * q, ca.width * q)
