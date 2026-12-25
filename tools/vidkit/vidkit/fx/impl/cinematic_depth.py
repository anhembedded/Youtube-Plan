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
    zoom = (neutral_width / crop.width - 1) / 0.12
    pan = ((crop.left + crop.width / 2) / width - 0.5) / 0.10
    return max(-1.0, min(1.0, zoom + pan))


def composite_depth(base: Image.Image, layers: tuple, crop: Crop,
                    size: tuple[int, int], progress: float, ctx: Ctx,
                    particle: Image.Image | None = None, particle_index: int | None = None,
                    u: float = 0.0) -> Image.Image:
    """Composite ordered plates on an RGB frame, keeping float parallax at 720p.

    Each layer is (picture, parallax_px, opacity, blend) or
    (picture, parallax_px, opacity, blend, scale_from, scale_to).
    """
    result = base.convert("RGBA")
    scale = size[0] / crop.width
    cx, cy = crop.left + crop.width / 2, crop.top + crop.width * size[1] / size[0] / 2
    for index, entry in enumerate(layers):
        picture, parallax_px, opacity, blend = entry[:4]
        scale_from = entry[4] if len(entry) >= 5 else 1.0
        scale_to = entry[5] if len(entry) >= 6 else scale_from
        if index == particle_index and particle is not None:
            result = ImageChops.screen(result.convert("RGB"), particle).convert("RGBA")
        shift = parallax_px * size[1] / REFERENCE_HEIGHT * progress
        layer_scale = scale * (scale_from + (scale_to - scale_from) * u)
        tx = size[0] / 2 - cx * layer_scale + shift
        ty = size[1] / 2 - cy * layer_scale
        if index == 0:
            min_tx = size[0] - picture.size[0] * layer_scale
            tx = max(min_tx, min(0.0, tx))
        transform = Affine(layer_scale, 0, tx, 0, layer_scale, ty)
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
