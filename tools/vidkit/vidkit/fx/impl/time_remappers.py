"""The time maps of a footage layer: speed, freeze, reverse and anchored points (VK-134)."""
from __future__ import annotations

from collections.abc import Sequence

from vidkit.core import VidkitError

from ..contracts.time_remapper import TimeRemapper
from ..models.time_map_point import TimeMapPoint

__all__ = ["FreezeRemap", "PointRemap", "ReverseRemap", "SpeedRemap"]


class SpeedRemap(TimeRemapper):
    """The clip plays `speed` clip seconds for each layer second.

    >>> SpeedRemap(2.0).source_time(1.5)
    3.0
    """

    def __init__(self, speed: float) -> None:
        self._speed = speed

    def source_time(self, local: float) -> float:
        return max(0.0, local) * self._speed

    def max_source(self, length: float) -> float:
        return length * self._speed

    def describe(self) -> str:
        return f"speed {self._speed:g}"


class FreezeRemap(TimeRemapper):
    """Plays at `speed` until `freeze_at` layer seconds, then holds that frame.

    >>> FreezeRemap(1.0, 2.0).source_time(5.0)
    2.0
    """

    def __init__(self, freeze_at: float, speed: float = 1.0) -> None:
        if freeze_at < 0:
            raise VidkitError(f"freeze at {freeze_at} s is before the layer starts", fix="write `freeze` as seconds from the start of the layer, 0 or more")
        self._at, self._speed = freeze_at, speed

    def source_time(self, local: float) -> float:
        return min(max(0.0, local), self._at) * self._speed

    def max_source(self, length: float) -> float:
        return min(length, self._at) * self._speed

    def describe(self) -> str:
        return f"freeze at {self._at:g}s, speed {self._speed:g}"


class ReverseRemap(TimeRemapper):
    """Plays the opened stretch of the clip backwards from its end.

    >>> ReverseRemap(2.0, 1.0).source_time(0.5)
    1.5
    """

    def __init__(self, length: float, speed: float = 1.0) -> None:
        self._total, self._speed = length * speed, speed

    def source_time(self, local: float) -> float:
        return max(0.0, self._total - max(0.0, local) * self._speed)

    def max_source(self, length: float) -> float:
        return self._total

    def describe(self) -> str:
        return f"reverse, speed {self._speed:g}"


class PointRemap(TimeRemapper):
    """Straight lines between anchors `(out, src)`; before the first anchor the first holds, after the last the clip goes on at the last segment's speed.

    >>> PointRemap([TimeMapPoint(0.0, 0.0), TimeMapPoint(2.0, 1.0)]).source_time(1.0)
    0.5
    """

    def __init__(self, points: Sequence[TimeMapPoint]) -> None:
        pts = tuple(points)
        if len(pts) < 2:
            raise VidkitError("time_map needs at least two points", fix="write `time_map: [[0, 0], [2, 1.5]]` (seconds in the layer, seconds in the clip)")
        for a, b in zip(pts, pts[1:]):
            if b.out <= a.out or b.src < a.src:
                raise VidkitError(f"time_map goes backwards between [{a.out}, {a.src}] and [{b.out}, {b.src}]", fix="make the layer seconds increase and the clip seconds never decrease (use `reverse` to play backwards)")
        self._pts = pts

    def source_time(self, local: float) -> float:
        p = self._pts
        if local <= p[0].out:
            return p[0].src
        for a, b in zip(p, p[1:]):
            if local <= b.out:
                return a.src + (b.src - a.src) * (local - a.out) / (b.out - a.out)
        a, b = p[-2], p[-1]
        return b.src + (b.src - a.src) / (b.out - a.out) * (local - b.out)

    def max_source(self, length: float) -> float:
        return self.source_time(length)

    def describe(self) -> str:
        return "time_map " + " ".join(f"{p.out:g}->{p.src:g}" for p in self._pts)
