"""FX-12 and FX-13: transitions between two frames."""
from __future__ import annotations

from PIL import Image

from vidkit.core import Colour, Effect, Frame, FrameBlender
from vidkit.scene import Transition

from .drawing import ease

__all__ = ["SoftOpen", "Wipe"]


class SoftOpen(Transition, Effect):
    """The first frame falls to a dark floor colour and the second rises from it, so the picture never goes fully black. `floor` is a parameter (the
    channel keeps it above luma 26 of 255, a rule of its niche pack).

    >>> SoftOpen(None).fx_id
    'FX-12'
    """
    fx_id, title = "FX-12", "Soft open"

    def __init__(self, blender: FrameBlender, floor: Colour = (30, 30, 30)) -> None:
        self._blender, self._floor = blender, tuple(floor)

    @property
    def min_luma(self) -> float:
        r, g, b = self._floor
        return 0.299 * r + 0.587 * g + 0.114 * b

    def blend(self, a: Frame, b: Frame, u: float) -> Frame:
        if a.size != b.size:
            raise ValueError(f"frames differ in size: {a.size} and {b.size}")
        floor = Image.new("RGBA", a.size, self._floor + (255,))
        if u < 0.5:
            return self._blender.blend(a, floor, ease(u * 2))
        return self._blender.blend(floor, b, ease(u * 2 - 1))


class Wipe(Transition, Effect):
    """The second frame replaces the first from left to right behind a soft edge `softness` wide (a fraction of the frame width).

    >>> Wipe().fx_id
    'FX-13'
    """
    fx_id, title = "FX-13", "Wipe"

    def __init__(self, softness: float = 0.18) -> None:
        if not 0 <= softness <= 1:
            raise ValueError("softness is a fraction of the width, 0..1")
        self._soft = softness

    def blend(self, a: Frame, b: Frame, u: float) -> Frame:
        if a.size != b.size:
            raise ValueError(f"frames differ in size: {a.size} and {b.size}")
        w, h = a.size
        edge = max(1.0, w * self._soft)
        front = (w + edge) * u                              # the edge runs over [front - edge, front]: u = 0 shows only A, u = 1 only B
        row = Image.new("L", (w, 1))
        row.putdata([max(0, min(255, round(255 * (front - x) / edge))) for x in range(w)])
        return Image.composite(b.convert("RGBA"), a.convert("RGBA"), row.resize((w, h)))
