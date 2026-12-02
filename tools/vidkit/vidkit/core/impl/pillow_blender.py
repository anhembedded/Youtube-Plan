"""Pillow-based RGBA blender supporting normal, multiply, screen, overlay + feathered mask (VK-115)."""
from __future__ import annotations

from PIL import Image, ImageChops, ImageFilter

from ..contracts.blender import Blender
from ..models.errors import VidkitError

__all__ = ["PillowBlender"]


class PillowBlender(Blender):
    """Blends `top` over `base` using Pillow `ImageChops` and optional feathered mask.

    >>> a = Image.new("RGBA", (4, 4), (200, 100, 50, 255))
    >>> b = Image.new("RGBA", (4, 4), (128, 128, 128, 255))
    >>> PillowBlender().blend(a, b, "multiply").size
    (4, 4)
    """

    def blend(self, base: Image.Image, top: Image.Image, mode: str = "normal",
              mask: Image.Image | None = None, feather: float = 0.0) -> Image.Image:
        """Return blended RGBA image of `base` size."""
        if base.size != top.size:
            raise VidkitError("blend images must have equal size", fix="resize top image to match canvas")
        if mode == "normal":
            blended = top.convert("RGBA")
        elif mode == "multiply":
            rgb = ImageChops.multiply(base.convert("RGB"), top.convert("RGB"))
            blended = Image.merge("RGBA", (*rgb.split(), top.convert("RGBA").split()[3]))
        elif mode == "screen":
            rgb = ImageChops.screen(base.convert("RGB"), top.convert("RGB"))
            blended = Image.merge("RGBA", (*rgb.split(), top.convert("RGBA").split()[3]))
        elif mode == "overlay":
            rgb = ImageChops.overlay(base.convert("RGB"), top.convert("RGB"))
            blended = Image.merge("RGBA", (*rgb.split(), top.convert("RGBA").split()[3]))
        else:
            raise VidkitError(f"unknown blend mode {mode!r}", fix="use normal, multiply, screen, or overlay")
        if mask is not None:
            alpha = mask.convert("L")
            if feather > 0.0:
                alpha = alpha.filter(ImageFilter.GaussianBlur(feather))
            r, g, b, a = blended.split()
            blended = Image.merge("RGBA", (r, g, b, ImageChops.multiply(a, alpha)))
        return Image.alpha_composite(base.convert("RGBA"), blended)
