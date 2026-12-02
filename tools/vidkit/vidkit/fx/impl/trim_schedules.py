"""Schedules that decide how much of a path shows over time: fixed, written on, or keyframed (VK-131)."""
from __future__ import annotations

from collections.abc import Sequence

from vidkit.core import Easing, LinearEasing, VidkitError

from ..contracts.path_trimmer import TrimSchedule
from ..models.trim_range import TrimRange

__all__ = ["KeyedTrim", "StaticTrim", "WriteOnTrim"]


class StaticTrim(TrimSchedule):
    """The same share at every moment.

    >>> StaticTrim(TrimRange(0.0, 0.5)).range_at(3.0).end
    0.5
    """

    def __init__(self, share: TrimRange) -> None:
        self._share = share

    def range_at(self, t: float) -> TrimRange:
        return self._share


class WriteOnTrim(TrimSchedule):
    """The path is drawn from nothing to `share` over `seconds`, starting at `start`, along `easing`.

    >>> WriteOnTrim(1.0, 2.0).range_at(2.0).end
    0.5
    """

    def __init__(self, start: float, seconds: float, easing: Easing | None = None, share: TrimRange | None = None) -> None:
        if seconds <= 0:
            raise VidkitError(f"write_on {seconds} seconds is not positive", fix="write `write_on: 0.8` (seconds) or remove the key")
        self._start, self._seconds, self._easing, self._share = start, seconds, easing or LinearEasing(), share or TrimRange()

    def range_at(self, t: float) -> TrimRange:
        u = self._easing.value(min(1.0, max(0.0, (t - self._start) / self._seconds)))
        return TrimRange(self._share.start, self._share.start + (self._share.end - self._share.start) * min(1.0, max(0.0, u)))


class KeyedTrim(TrimSchedule):
    """Linear steps between `(t, start, end)` keys; before the first key and after the last the nearest key holds.

    >>> KeyedTrim([(0.0, 0.0, 0.0), (1.0, 0.0, 1.0)]).range_at(0.5).end
    0.5
    """

    def __init__(self, keys: Sequence[tuple[float, float, float]]) -> None:
        if not keys:
            raise VidkitError("trim keys are empty", fix="give at least one `{t, start, end}` key")
        self._keys = tuple(sorted(keys))
        for k in self._keys:
            TrimRange(k[1], k[2])

    def range_at(self, t: float) -> TrimRange:
        ks = self._keys
        if t <= ks[0][0]:
            return TrimRange(ks[0][1], ks[0][2])
        for a, b in zip(ks, ks[1:]):
            if t <= b[0]:
                u = (t - a[0]) / (b[0] - a[0]) if b[0] > a[0] else 1.0
                return TrimRange(a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u)
        return TrimRange(ks[-1][1], ks[-1][2])
