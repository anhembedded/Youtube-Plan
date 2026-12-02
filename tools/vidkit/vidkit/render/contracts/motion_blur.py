"""Contract for automatic motion blur on fast-moving layers (VK-117, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from PIL import Image

__all__ = ["MotionBlurPolicy"]


class MotionBlurPolicy(ABC):
    """Decides when motion blur applies and blends 3 sub-frames.

    >>> MotionBlurPolicy.should_blur.__name__
    'should_blur'
    """

    @abstractmethod
    def should_blur(self, speed_px_s: float, quality: str = "final") -> bool:
        """True only when `quality != 'preview'` and `speed_px_s` exceeds threshold."""

    @abstractmethod
    def blend_frames(self, frames: tuple[Image.Image, ...]) -> Image.Image:
        """Blend 1 to 3 RGBA frames into one motion-blurred frame."""
