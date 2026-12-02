"""TrimPath: cuts any drawn path by the share of its length (VK-131); reuses the polyline cutter of FX-18."""
from __future__ import annotations

import math
from collections.abc import Sequence

from ..contracts.path_trimmer import PathTrimmer
from ..models.trim_range import TrimRange
from .polyline import cut

__all__ = ["TrimPath"]

Point = tuple[float, float]


class TrimPath(PathTrimmer):
    """Stateless path trimmer; the same code draws a map route, an underline, a box and a circle.

    >>> TrimPath().length([(0, 0), (3, 4)])
    5.0
    """

    def length(self, points: Sequence[Point]) -> float:
        return float(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(points, points[1:])))

    def trim(self, points: Sequence[Point], share: TrimRange) -> list[Point]:
        if share.is_full:
            return list(points)
        if share.end <= share.start:
            return []
        return cut(points, share.start, share.end)

    def outline(self, kind: str, box: tuple[float, float, float, float]) -> list[Point]:
        x0, y0, x1, y1 = box
        if kind == "underline":
            return [(x0, y1), (x1, y1)]
        if kind == "arrow":
            mx = (x0 + x1) / 2.0
            return [(mx, max(0.0, y0 - 40.0)), (mx, y0)]
        if kind == "circle":
            cx, cy, rx, ry = (x0 + x1) / 2.0, (y0 + y1) / 2.0, (x1 - x0) / 2.0, (y1 - y0) / 2.0
            return [(cx + rx * math.cos(2 * math.pi * i / 72), cy + ry * math.sin(2 * math.pi * i / 72)) for i in range(73)]
        return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]
