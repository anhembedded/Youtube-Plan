"""Frame mixing with Pillow."""
from __future__ import annotations

from PIL import Image

from ..contracts.frame_blender import FrameBlender
from ..models.types import Frame

__all__ = ["PillowFrameBlender"]


class PillowFrameBlender(FrameBlender):
    """`Image.blend` of two RGBA frames.

    >>> a, b = Image.new("RGBA", (2, 2), (0, 0, 0, 255)), Image.new("RGBA", (2, 2), (200, 100, 50, 255))
    >>> PillowFrameBlender().blend(a, b, 0.5).getpixel((0, 0))
    (100, 50, 25, 255)
    """

    def blend(self, a: Frame, b: Frame, u: float) -> Frame:
        if a.size != b.size:
            raise ValueError(f"cannot blend frames of size {a.size} and {b.size}")
        return Image.blend(a.convert("RGBA"), b.convert("RGBA"), u)
