"""A camera path that bends along one smooth curve through its keys (VK-77)."""
from __future__ import annotations

import math
from typing import Sequence

from ..contracts.camera import CropPath
from ..models.camera import Crop, CropKey
from ..models.errors import VidkitError

__all__ = ["HermiteCropPath"]


class HermiteCropPath(CropPath):
    """The camera passes through every key along a cubic Hermite curve (Catmull-Rom tangents, which suit keys at uneven times) on the left, the top and the logarithm of the
    width of the crop, so the velocity is continuous through a key: no stop and no jump in speed or direction where a straight join between keys would show a corner. Before the first key
    and after the last the end crops hold; at the two ends the tangent is the slope of the first and the last segment.

    >>> keys = [CropKey(0.0, Crop(0, 0, 100)), CropKey(2.0, Crop(40, 0, 100)), CropKey(4.0, Crop(80, 0, 100))]
    >>> HermiteCropPath(keys).crop_at(1.0).left
    20.0
    """

    def __init__(self, keys: Sequence[CropKey]) -> None:
        if not keys:
            raise VidkitError("a camera path needs at least one key", fix="give the camera at least one key")
        if any(b.time < a.time for a, b in zip(keys, keys[1:])):
            raise VidkitError("camera keys are not sorted by time", fix="sort the keys by time")
        self._keys = tuple(keys)
        self._values = [(k.crop.left, k.crop.top, math.log(k.crop.width)) for k in keys]
        self._slopes = [self._slope(i) for i in range(len(keys))]

    def _slope(self, i: int) -> tuple[float, float, float]:
        """The velocity of the curve at key `i`: across the neighbours inside the path, along the one segment at an end."""
        lo, hi = max(i - 1, 0), min(i + 1, len(self._keys) - 1)
        span = self._keys[hi].time - self._keys[lo].time
        if hi == lo or span <= 0:
            return (0.0, 0.0, 0.0)
        return tuple((self._values[hi][c] - self._values[lo][c]) / span for c in range(3))

    def crop_at(self, t: float) -> Crop:
        keys = self._keys
        if t <= keys[0].time:
            return keys[0].crop
        for i in range(len(keys) - 1):
            if t <= keys[i + 1].time:
                return self._between(i, t)
        return keys[-1].crop

    def _between(self, i: int, t: float) -> Crop:
        a, b = self._keys[i], self._keys[i + 1]
        dt = b.time - a.time
        if dt <= 0:
            return b.crop
        s = (t - a.time) / dt
        h00, h10, h01, h11 = 2 * s**3 - 3 * s**2 + 1, s**3 - 2 * s**2 + s, -2 * s**3 + 3 * s**2, s**3 - s**2
        left, top, logw = (h00 * self._values[i][c] + h10 * dt * self._slopes[i][c] + h01 * self._values[i + 1][c] + h11 * dt * self._slopes[i + 1][c] for c in range(3))
        return Crop(left, top, math.exp(logw))
