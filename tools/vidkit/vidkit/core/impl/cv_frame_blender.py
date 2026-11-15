"""Frame mixing with OpenCV (EPIC-014E, D-116)."""
from __future__ import annotations

from PIL import Image

try:
    import cv2
    import numpy as np
except ImportError:
    cv2 = None
    np = None

from ..contracts.frame_blender import FrameBlender
from ..models.types import Frame

__all__ = ["CvFrameBlender"]


class CvFrameBlender(FrameBlender):
    """Linear frame blend using OpenCV `cv2.addWeighted` for fast vectorization,
    with zero-dependency fallback to Pillow when cv2 is not present (EPIC-014E, D-116).

    >>> a, b = Image.new("RGBA", (2, 2), (0, 0, 0, 255)), Image.new("RGBA", (2, 2), (200, 100, 50, 255))
    >>> CvFrameBlender().blend(a, b, 0.5).getpixel((0, 0))
    (100, 50, 25, 255)
    """

    def blend(self, a: Frame, b: Frame, u: float) -> Frame:
        if a.size != b.size:
            raise ValueError(f"cannot blend frames of size {a.size} and {b.size}")
        if u <= 0.0:
            return a.convert("RGBA")
        if u >= 1.0:
            return b.convert("RGBA")
        if cv2 is None or np is None:
            return Image.blend(a.convert("RGBA"), b.convert("RGBA"), u)
        arr_a = np.asarray(a.convert("RGBA"))
        arr_b = np.asarray(b.convert("RGBA"))
        res = cv2.addWeighted(arr_a, 1.0 - float(u), arr_b, float(u), 0.0)
        return Image.fromarray(res, "RGBA")
