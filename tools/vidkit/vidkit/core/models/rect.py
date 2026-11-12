"""A rectangle with float edges."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = ["Rect"]


@dataclass(frozen=True)
class Rect:
    """Pixels, float edges. Two rectangles that only touch along an edge do not intersect.

    >>> a = Rect(0, 0, 10, 10)
    >>> (a.intersects(Rect(10, 0, 20, 10)), a.intersection(Rect(5, 5, 20, 20)))
    (False, Rect(x0=5, y0=5, x1=10, y1=10))
    """
    x0: float
    y0: float
    x1: float
    y1: float

    def __post_init__(self) -> None:
        if self.x1 < self.x0 or self.y1 < self.y0:
            raise ValueError("Rect needs x1 >= x0 and y1 >= y0")

    @property
    def width(self) -> float:
        return self.x1 - self.x0

    @property
    def height(self) -> float:
        return self.y1 - self.y0

    def intersects(self, other: "Rect") -> bool:
        return self.x0 < other.x1 and self.x1 > other.x0 and self.y0 < other.y1 and self.y1 > other.y0

    def intersection(self, other: "Rect") -> "Rect | None":
        """The overlap, or `None` when the two do not intersect."""
        if not self.intersects(other):
            return None
        return Rect(max(self.x0, other.x0), max(self.y0, other.y0), min(self.x1, other.x1), min(self.y1, other.y1))

    def clip(self, bounds: "Rect") -> "Rect | None":
        """This rectangle cut to `bounds`, or `None` when nothing is left."""
        return self.intersection(bounds)
