"""One cell of a detail grid (FX-16)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import VidkitError

__all__ = ["GridCell"]


@dataclass(frozen=True)
class GridCell:
    """The detail one cell shows: its `box` in picture pixels, the `label` under it, the scene second `at` which it appears, and the room around the box (`margin`, times
    the box; `None` takes the effect's own).

    >>> GridCell((0, 0, 10, 10), "ROBE", 2.0).label
    'ROBE'
    """
    box: tuple[float, float, float, float]
    label: str
    at: float
    margin: float | None = None

    def __post_init__(self) -> None:
        if not (self.box[2] > self.box[0] and self.box[3] > self.box[1]):
            raise VidkitError(f"FX-16: the box {self.box} of the cell {self.label!r} has no size", fix="give a box (x0, y0, x1, y1) with x1 > x0 and y1 > y0, in picture pixels")
        if self.at < 0 or (self.margin is not None and self.margin <= 0):
            raise VidkitError(f"FX-16: the cell {self.label!r} appears at {self.at} s with margin {self.margin}", fix="use a time of 0 or more and a margin above 0")
