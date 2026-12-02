"""Value object for timed document annotations (FX-24, EPIC-018C)."""
from __future__ import annotations

from dataclasses import dataclass

from vidkit.core import Colour, StandardEasingResolver, VidkitError

from .trim_range import TrimRange

__all__ = ["HighlightMark", "MARK_KINDS"]

MARK_KINDS = ("underline", "highlight", "box", "ring")


@dataclass(frozen=True)
class HighlightMark:
    """One timed annotation on a document picture (in picture pixels and scene seconds).

    >>> HighlightMark((10, 20, 110, 50), start=0.5, kind="underline").kind
    'underline'
    """
    box: tuple[float, float, float, float]
    start: float = 0.0
    until: float | None = None
    kind: str = "underline"
    grow: float = 0.35
    colour: Colour | None = None
    trim: tuple[float, float] | None = None
    write_on: float = 0.0
    ease: str = "smooth"

    def __post_init__(self) -> None:
        if self.trim is not None:
            TrimRange(*self.trim)
        if (self.trim is not None or self.write_on > 0) and self.kind not in ("underline", "box"):
            raise VidkitError(f"FX-24: `trim` and `write_on` work on `underline` and `box` marks, not on {self.kind!r}", fix="use kind underline or box, or remove `trim` and `write_on`")
        if self.write_on > 0:
            StandardEasingResolver().resolve(self.ease, "marks/ease")
        if self.write_on < 0:
            raise VidkitError(f"FX-24: mark write_on must be >= 0, got {self.write_on}", fix="use write_on >= 0 seconds")
        if len(self.box) != 4 or not (self.box[2] > self.box[0] and self.box[3] > self.box[1]):
            raise VidkitError(f"FX-24: mark box {self.box} has no size", fix="give a box [x0, y0, x1, y1] with x1 > x0 and y1 > y0")
        if self.kind not in MARK_KINDS:
            raise VidkitError(f"FX-24: unknown mark kind {self.kind!r}", fix=f"use one of: {', '.join(MARK_KINDS)}")
        if self.grow < 0:
            raise VidkitError(f"FX-24: mark grow must be >= 0, got {self.grow}", fix="use grow >= 0")
        if self.until is not None and self.until <= self.start:
            raise VidkitError(f"FX-24: mark until ({self.until}) must be after start ({self.start})", fix="set until > start")
