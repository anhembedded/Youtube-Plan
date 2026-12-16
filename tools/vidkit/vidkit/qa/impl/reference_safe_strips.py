"""The strips of a pack, scaled from the reference frame of the theme to the frame being checked."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.core import Rect

from ..contracts.safe_strips import SafeStrips

__all__ = ["REFERENCE_SIDES", "ReferenceSafeStrips"]

REFERENCE_SIDES = ("top", "bottom", "left", "right")


class ReferenceSafeStrips(SafeStrips):
    """A strip of `n` pixels of the reference frame is `n * width / reference_width` pixels of a frame of that `width` (the same scale on both axes, as the `Theme` scales a layout).

    >>> [(side, round(r.height)) for side, r in ReferenceSafeStrips(1920).strips((1080, 1920), {"top": 512, "bottom": 887})]
    [('top', 288), ('bottom', 499)]
    """

    def __init__(self, reference_width: float) -> None:
        if reference_width <= 0:
            raise ValueError("reference_width must be above 0")
        self._reference_width = reference_width

    def strips(self, size: tuple[int, int], area: Mapping[str, float]) -> list[tuple[str, Rect]]:
        w, h = size
        k = w / self._reference_width
        a = {side: area.get(side, 0) * k for side in REFERENCE_SIDES}
        found = [("top", Rect(0, 0, w, a["top"])), ("bottom", Rect(0, h - a["bottom"], w, h)), ("left", Rect(0, 0, a["left"], h)), ("right", Rect(w - a["right"], 0, w, h))]
        return [(side, r) for side, r in found if r.x1 > r.x0 and r.y1 > r.y0]
