"""Default 3-tap Image.blend motion blur policy (VK-117)."""
from __future__ import annotations

from PIL import Image

from ..contracts.motion_blur import MotionBlurPolicy

__all__ = ["DefaultMotionBlurPolicy"]


class DefaultMotionBlurPolicy(MotionBlurPolicy):
    """Enables 3-tap `Image.blend` at `final` when speed exceeds `threshold_px_s`.

    >>> p = DefaultMotionBlurPolicy(120.0)
    >>> (p.should_blur(150.0, "final"), p.should_blur(150.0, "preview"), p.should_blur(50.0, "final"))
    (True, False, False)
    """

    def __init__(self, threshold_px_s: float = 120.0) -> None:
        self._threshold = threshold_px_s

    def should_blur(self, speed_px_s: float, quality: str = "final") -> bool:
        """Return True only when not in `preview` and speed exceeds threshold."""
        return quality != "preview" and speed_px_s > self._threshold

    def blend_frames(self, frames: tuple[Image.Image, ...]) -> Image.Image:
        """Blend 1..3 RGBA frames with `Image.blend`."""
        if len(frames) == 1:
            return frames[0]
        if len(frames) == 2:
            return Image.blend(frames[0], frames[1], 0.5)
        m = Image.blend(frames[0], frames[1], 0.5)
        return Image.blend(m, frames[2], 1.0 / 3.0)
