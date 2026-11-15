"""Lays a hand-given line on the dark line printed in a picture (FX-18)."""
from __future__ import annotations

import math
from collections.abc import Sequence

from PIL import Image, ImageFilter

from vidkit.core import Picture, VidkitError

from ..contracts.track_snapper import TrackSnapper

__all__ = ["RidgeSnapper"]

STEP = 4            # work pixels between two points of the densified line
SMOOTH = 25         # points averaged to smooth the sideways shifts
PULL = 0.6          # work pixels of darkness one pixel of distance costs: the nearest ridge wins a tie


class RidgeSnapper(TrackSnapper):
    """Looks for the printed line in a copy of the picture reduced to `work_width` pixels, dark marks blurred by `blur` so that a dashed line becomes one ridge, and moves the
    given line sideways, point by point, onto the strongest ridge within `reach`; the shifts are averaged along the line so it stays smooth.

    >>> RidgeSnapper(Picture(Image.new("RGBA", (100, 100), (255, 255, 255, 255)), (0, 0, 0))).snap([(10, 10), (90, 10)], 0.05)[0]
    (10.0, 10.0)
    """

    def __init__(self, picture: Picture, work_width: int = 1200, blur: float = 4.0) -> None:
        if work_width < 20 or blur < 0:
            raise VidkitError(f"FX-18: the line finder needs a work width of at least 20 and a blur of 0 or more, got {work_width} and {blur}", fix="use the defaults, 1200 and 4")
        w, h = picture.image.size
        self._scale = work_width / w
        grey = picture.image.convert("L").resize((work_width, max(1, round(h * self._scale))), Image.LANCZOS).point(lambda v: 255 - v)
        self._dark = (grey.filter(ImageFilter.GaussianBlur(blur)) if blur else grey).load()
        self._size = grey.size

    @staticmethod
    def _dense(points: Sequence[tuple[float, float]]) -> list[tuple[float, float]]:
        out: list[tuple[float, float]] = []
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            n = max(1, int(math.hypot(x1 - x0, y1 - y0) // STEP))
            out += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
        return out + [tuple(points[-1])]

    def _shift(self, x: float, y: float, nx: float, ny: float, reach: int) -> int:
        """The sideways shift (work pixels) with the darkest ridge near the point; 0 when nothing in reach lies in the picture."""
        best, shift = -1e9, 0
        for o in range(-reach, reach + 1):
            xi, yi = round(x + nx * o), round(y + ny * o)
            if 0 <= xi < self._size[0] and 0 <= yi < self._size[1] and self._dark[xi, yi] - PULL * abs(o) > best:
                best, shift = self._dark[xi, yi] - PULL * abs(o), o
        return shift

    def snap(self, points: Sequence[tuple[float, float]], reach: float) -> list[tuple[float, float]]:
        if len(points) < 2 or not 0 < reach <= 0.1:
            raise VidkitError(f"FX-18: snapping needs two points and a reach above 0 and at most 0.1 of the picture width, got {len(points)} points and {reach}", fix="use `snap`: 0.012")
        work = self._dense([(x * self._scale, y * self._scale) for x, y in points])
        normals = []
        for i in range(len(work)):
            a, b = work[max(0, i - 1)], work[min(len(work) - 1, i + 1)]
            n = math.hypot(b[0] - a[0], b[1] - a[1]) or 1.0
            normals.append((-(b[1] - a[1]) / n, (b[0] - a[0]) / n))
        reach_px = max(1, round(reach * self._size[0]))
        raw = [self._shift(p[0], p[1], nv[0], nv[1], reach_px) for p, nv in zip(work, normals)]
        half = SMOOTH // 2
        padded = [raw[0]] * half + raw + [raw[-1]] * half
        smooth = [sum(padded[i:i + SMOOTH]) / SMOOTH for i in range(len(raw))]
        return [((p[0] + nv[0] * s) / self._scale, (p[1] + nv[1] * s) / self._scale) for p, nv, s in zip(work, normals, smooth)]
