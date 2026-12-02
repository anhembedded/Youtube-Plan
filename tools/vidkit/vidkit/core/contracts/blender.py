"""Contract for blending and masking RGBA images (VK-115, D-197)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from PIL import Image

__all__ = ["Blender"]


class Blender(ABC):
    """Composites `top` onto `base` with a named blend mode and optional mask.

    >>> Blender.blend.__name__
    'blend'
    """

    @abstractmethod
    def blend(self, base: Image.Image, top: Image.Image, mode: str = "normal",
              mask: Image.Image | None = None, feather: float = 0.0) -> Image.Image:
        """Return blended RGBA image of the same size as `base`."""
