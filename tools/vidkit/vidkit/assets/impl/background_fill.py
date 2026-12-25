"""Background-fill primitives for manually aligned masks."""
from __future__ import annotations

from PIL import Image, ImageFilter, ImageOps

from vidkit.core import VidkitError

__all__ = ["fill_background"]


def fill_background(master: Image.Image, mask: Image.Image, method: str) -> Image.Image:
    """Fill a masked region using an explicitly selected local method.

    >>> image = Image.new("RGB", (9, 9), "white")
    >>> fill_background(image, Image.new("L", image.size), "blur-fill").size
    (9, 9)
    """
    if master.size != mask.size or mask.mode not in ("L", "1"):
        raise VidkitError("background mask must be grayscale and match the master size")
    if master.convert("RGBA").getchannel("A").getextrema() != (255, 255):
        raise VidkitError("background fill needs an opaque master", fix="supply a filled opaque master")
    rgb = master.convert("RGB")
    selection = mask.convert("L").point(lambda p: 255 if p else 0)
    if method == "blur-fill":
        filled = rgb.filter(ImageFilter.GaussianBlur(max(4, min(rgb.size) / 20)))
    elif method == "clone-mirror":
        mirror_mask = ImageOps.mirror(selection)
        from PIL import ImageChops
        if ImageChops.multiply(selection, mirror_mask).getbbox():
            raise VidkitError("mirror fill samples the masked region", fix="choose another fill method or edit the background manually")
        filled = ImageOps.mirror(rgb)
    elif method == "opencv-inpaint":
        try:
            import cv2
            import numpy as np
        except ImportError as exc:
            raise VidkitError("OpenCV inpaint requires the optional motion dependencies", fix="install the vidkit motion extra") from exc
        dilated = selection.filter(ImageFilter.MaxFilter(5))
        filled = Image.fromarray(cv2.inpaint(np.asarray(rgb), np.asarray(dilated), 5, cv2.INPAINT_TELEA))
    else:
        raise VidkitError(f"unknown background fill method {method!r}")
    return Image.composite(filled, rgb, selection)
