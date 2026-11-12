"""The affine implementation of Transform: float coefficients, no rounding between frames (VK-04)."""
from __future__ import annotations

import math
from dataclasses import dataclass

from PIL import Image

from ..contracts.transform import Transform
from ..models.rect import Rect

__all__ = ["Affine"]


@dataclass(frozen=True)
class Affine(Transform):
    """The map `x' = a*x + b*y + c`, `y' = d*x + e*y + f` from source pixels to frame pixels.

    >>> Affine.translate(0.25, 0).apply_point(1, 1)
    (1.25, 1)
    >>> Affine.scale(2, 2, cx=1, cy=1).apply_point(2, 1)
    (3, 1)
    """
    a: float = 1.0
    b: float = 0.0
    c: float = 0.0
    d: float = 0.0
    e: float = 1.0
    f: float = 0.0

    @staticmethod
    def translate(dx: float, dy: float) -> "Affine":
        """Move by `dx`, `dy` pixels (floats, never rounded)."""
        return Affine(1, 0, dx, 0, 1, dy)

    @staticmethod
    def scale(sx: float, sy: float | None = None, cx: float = 0.0, cy: float = 0.0) -> "Affine":
        """Scale by `sx`, `sy` (default `sx`) about the point `cx`, `cy`."""
        sy = sx if sy is None else sy
        return Affine(sx, 0, cx - sx * cx, 0, sy, cy - sy * cy)

    @staticmethod
    def rotate(degrees: float, cx: float = 0.0, cy: float = 0.0) -> "Affine":
        """Turn by `degrees` about the point `cx`, `cy` (counter-clockwise on screen, where y points down).

        >>> p = Affine.rotate(90).apply_point(1, 0)
        >>> (round(p[0], 9), round(p[1], 9))
        (0.0, -1.0)
        """
        r = math.radians(degrees); c, s = math.cos(r), math.sin(r)
        return Affine(c, s, cx - c * cx - s * cy, -s, c, cy + s * cx - c * cy)

    def map_rect(self, rect: Rect) -> Rect:
        """The bounding box of the four mapped corners.

        >>> Affine.scale(2).map_rect(Rect(1, 1, 2, 3))
        Rect(x0=2.0, y0=2.0, x1=4.0, y1=6.0)
        """
        pts = [self.apply_point(x, y) for x in (rect.x0, rect.x1) for y in (rect.y0, rect.y1)]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        return Rect(min(xs), min(ys), max(xs), max(ys))

    def then(self, other: "Affine") -> "Affine":
        """Apply `self` first, then `other`."""
        return Affine(other.a * self.a + other.b * self.d, other.a * self.b + other.b * self.e, other.a * self.c + other.b * self.f + other.c,
                      other.d * self.a + other.e * self.d, other.d * self.b + other.e * self.e, other.d * self.c + other.e * self.f + other.f)

    def apply_point(self, x: float, y: float) -> tuple[float, float]:
        """Map one point."""
        return (self.a * x + self.b * y + self.c, self.d * x + self.e * y + self.f)

    def inverse(self) -> "Affine":
        """The map back; raises ValueError when the map is singular."""
        det = self.a * self.e - self.b * self.d
        if det == 0:
            raise ValueError("a singular affine map has no inverse")
        return Affine(self.e / det, -self.b / det, (self.b * self.f - self.c * self.e) / det,
                      -self.d / det, self.a / det, (self.c * self.d - self.a * self.f) / det)

    def warp(self, image: Image.Image, size: tuple[int, int]) -> Image.Image:
        """Resample into a transparent RGBA image of `size`; alpha is premultiplied while resampling so edges stay clean, and a shrink of 2 or more averages blocks first so thin lines do not alias. The block size comes from the square root of the determinant, so a strongly stretched map is only approximately filtered, and sharpness steps where the shrink crosses 1/2, 1/3 and so on (skeleton limits, EPIC-009B).

        >>> out = Affine.translate(1.5, 0).warp(Image.new("RGBA", (4, 4), (255, 0, 0, 255)), (8, 4))
        >>> (out.size, out.getpixel((0, 0))[3], out.getpixel((7, 0))[3])
        ((8, 4), 0, 0)
        """
        pre = image.convert("RGBa")
        factor = int(1 / math.sqrt(abs(self.a * self.e - self.b * self.d))) if self.a * self.e - self.b * self.d else 1
        m = self
        if factor >= 2:                      # shrinking by 2 or more: average blocks first, or the resampling aliases
            pre = pre.reduce(factor)
            m = Affine.scale(factor).then(self)
        inv = m.inverse()
        out = pre.transform(size, Image.Transform.AFFINE, (inv.a, inv.b, inv.c, inv.d, inv.e, inv.f), Image.Resampling.BICUBIC)
        return out.convert("RGBA")
