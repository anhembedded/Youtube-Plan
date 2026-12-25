"""Compositing of registered RGBA depth plates using the cinematic camera crop."""
from __future__ import annotations

from PIL import Image, ImageChops

from vidkit.core import Affine, Crop, Ctx, Picture, PictureReference

from .drawing import warp_in

REFERENCE_HEIGHT = 720


def depth_phase(crop: Crop, size: tuple[int, int], source_size: tuple[int, int]) -> float:
    """Map the rendered crop to bounded parallax on a shared master clock."""
    width, height = source_size
    neutral_width = min(width, height * size[0] / size[1])
    zoom = (neutral_width / crop.width - 1) / 0.04
    pan = ((crop.left + crop.width / 2) / width - 0.5) / 0.03
    return max(-1.0, min(1.0, zoom + pan))


def composite_depth(base: Image.Image, layers: tuple, crop: Crop,
                    size: tuple[int, int], progress: float, ctx: Ctx,
                    particle: Image.Image | None = None, particle_index: int | None = None) -> Image.Image:
    """Composite ordered plates on an RGB frame, keeping float parallax at 720p.

    Each layer is (picture, parallax_px, opacity, blend). Pictures share master
    coordinates. Background coverage must be checked by the caller.
    """
    result = base.convert("RGBA")
    scale = size[0] / crop.width
    for index, (picture, parallax_px, opacity, blend) in enumerate(layers):
        if index == particle_index and particle is not None:
            result = ImageChops.screen(result.convert("RGB"), particle).convert("RGBA")
        shift = parallax_px * size[1] / REFERENCE_HEIGHT * progress
        if index == 0:
            min_shift = (crop.left + crop.width - picture.size[0]) * scale
            max_shift = crop.left * scale
            shift = max(min_shift, min(max_shift, shift))
        transform = Affine(scale, 0, -crop.left * scale + shift,
                           0, scale, -crop.top * scale)
        plate_pic = picture.resolve() if hasattr(picture, "resolve") else picture
        plate = warp_in(ctx, transform, plate_pic.image, size)
        if opacity != 1:
            plate.putalpha(plate.getchannel("A").point(lambda a: round(a * opacity)))
        if blend == "screen":
            screened = ImageChops.screen(result.convert("RGB"), plate.convert("RGB"))
            result = Image.composite(screened, result.convert("RGB"), plate.getchannel("A")).convert("RGBA")
        else:
            result.alpha_composite(plate)
    return result.convert("RGB")
