"""The basic cross-dissolve."""
from __future__ import annotations

from vidkit.core import Effect, Frame, FrameBlender

from ..contracts.transition import Transition

__all__ = ["Crossfade"]


class Crossfade(Transition, Effect):
    """Linear mix of two frames through an injected `FrameBlender` (VK-11).

    >>> from vidkit.core import PillowFrameBlender
    >>> from PIL import Image
    >>> Crossfade(PillowFrameBlender()).blend(Image.new("RGBA", (2, 2), (0, 0, 0, 255)), Image.new("RGBA", (2, 2), (200, 0, 0, 255)), 0.5).getpixel((0, 0))
    (100, 0, 0, 255)
    """

    fx_id = "FX-11"
    title = "Crossfade"

    def __init__(self, blender: FrameBlender) -> None:
        self._blender = blender

    def blend(self, a: Frame, b: Frame, u: float) -> Frame:
        return self._blender.blend(a, b, u)
