"""The frame of a picture clip in ratios of the picture, never in pixels (VK-164)."""
from __future__ import annotations

from dataclasses import dataclass

from .errors import TimelineError

__all__ = ["ANCHORS", "EditFrame", "check_box"]

ANCHORS = ("center", "left", "right", "top", "bottom")


def check_box(box: tuple[float, float, float, float]) -> None:
    """Raises `TL-07` unless `box` is `(x0, y0, x1, y1)` with `0 <= x0 < x1 <= 1` and `0 <= y0 < y1 <= 1`.

    >>> check_box((0.1, 0.1, 0.9, 0.9))
    """
    x0, y0, x1, y1 = box
    if not (0 <= x0 < x1 <= 1 and 0 <= y0 < y1 <= 1):
        raise TimelineError(f"a box is [x0, y0, x1, y1] as ratios of the picture with x0 < x1 and y0 < y1, got {list(box)}", code="TL-07",
                            fix="write four numbers from 0 to 1 with the left and top smaller than the right and bottom")


@dataclass(frozen=True)
class EditFrame:
    """What to show of a picture: a `box` or a `focus` subject (not both), `zoom` (1 or more) and `anchor`. A field left `None` is not written:
    `move` takes it from `frame`.

    >>> EditFrame(focus="gemma", zoom=1.2).zoom
    1.2
    """
    box: tuple[float, float, float, float] | None = None
    focus: str | None = None
    zoom: float | None = None
    anchor: str | None = None

    def __post_init__(self) -> None:
        if self.box is not None and self.focus is not None:
            raise TimelineError("a frame has a box or a focus, not both", code="TL-07", fix="keep `box` or `focus`")
        if self.box is not None:
            check_box(self.box)
        if self.zoom is not None and not self.zoom >= 1:
            raise TimelineError(f"zoom is {self.zoom}, it must be 1 or more", code="TL-07", fix="write a zoom of 1 or more (1 shows the whole box)")
        if self.anchor is not None and self.anchor not in ANCHORS:
            raise TimelineError(f"anchor is {self.anchor!r}", code="TL-07", fix=f"use one of {', '.join(ANCHORS)}")

    def inherit(self, base: "EditFrame") -> "EditFrame":
        """This frame with every field it does not write taken from `base`; a `box` or `focus` written here replaces both of `base`.

        >>> EditFrame(zoom=1.3).inherit(EditFrame(focus="a", zoom=1.0)).focus
        'a'
        """
        chosen = self if (self.box is not None or self.focus is not None) else base
        return EditFrame(chosen.box, chosen.focus, self.zoom if self.zoom is not None else base.zoom, self.anchor if self.anchor is not None else base.anchor)
