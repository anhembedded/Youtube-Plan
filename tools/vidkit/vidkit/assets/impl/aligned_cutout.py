"""Prepare a manually masked cutout in the master picture's coordinates."""
from __future__ import annotations

from PIL import Image, ImageChops

from vidkit.core import VidkitError

__all__ = ["aligned_cutout"]


def aligned_cutout(master: Image.Image, mask: Image.Image) -> Image.Image:
    """Apply an 8-bit manual mask without cropping or altering source colours.

    >>> image = Image.new("RGB", (1, 1), (10, 20, 30))
    >>> aligned_cutout(image, Image.new("L", (1, 1), 128)).getpixel((0, 0))
    (10, 20, 30, 128)
    """
    if master.size != mask.size:
        raise VidkitError("the cutout mask and master have different sizes",
                          fix="export the mask at the master image dimensions")
    if mask.mode not in ("L", "1"):
        raise VidkitError("the cutout mask must be an 8-bit grayscale image",
                          fix="export the mask as grayscale, with white marking the subject")
    result = master.convert("RGBA")
    result.putalpha(ImageChops.multiply(result.getchannel("A"), mask.convert("L")))
    return result
