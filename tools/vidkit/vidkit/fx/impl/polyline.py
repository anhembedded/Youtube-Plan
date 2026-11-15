"""Small stateless helpers that cut a polyline by the share of its length (FX-18)."""
from __future__ import annotations

import math
from collections.abc import Sequence

__all__ = ["cut"]

Point = tuple[float, float]


def cut(points: Sequence[Point], start: float, end: float) -> list[Point]:
    """The piece of the polyline from the share `start` to the share `end` of its length (both 0 to 1, start before end); an empty line gives none.

    >>> cut([(0, 0), (10, 0), (10, 10)], 0.25, 0.75)
    [(5.0, 0.0), (10, 0), (10.0, 5.0)]
    >>> cut([(0, 0), (10, 0)], 0.0, 0.0)
    [(0.0, 0.0), (0.0, 0.0)]
    """
    lengths = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:])]
    total = sum(lengths)
    if not total:
        return []
    lo, hi = start * total, end * total
    out: list[Point] = []
    walked = 0.0
    for (a, b), n in zip(zip(points, points[1:]), lengths):
        if n and walked + n >= lo and walked <= hi:
            u0, u1 = max(0.0, (lo - walked) / n), min(1.0, (hi - walked) / n)
            if not out:
                out.append((a[0] + (b[0] - a[0]) * u0, a[1] + (b[1] - a[1]) * u0))
            out.append(b if u1 >= 1.0 else (a[0] + (b[0] - a[0]) * u1, a[1] + (b[1] - a[1]) * u1))
        walked += n
    return out
