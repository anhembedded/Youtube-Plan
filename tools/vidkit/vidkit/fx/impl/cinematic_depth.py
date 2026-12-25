"""Compositing of registered RGBA depth plates using a single clip clock."""
from __future__ import annotations

from PIL import Image, ImageChops

from vidkit.core import Affine, Crop, Ctx, Picture, PictureReference, VidkitError

from .drawing import warp_in

REFERENCE_HEIGHT = 720


def depth_plate_spec(picture: Picture | PictureReference, parallax_px: float,
                     opacity: float = 1.0, blend: str = "normal",
                     scale_from: float = 1.0, scale_to: float | None = None,
                     anchor: tuple[float, float] | None = None) -> tuple:
    """Build a normalised 7-tuple depth plate spec (keeps fx/impl VK-49 compliant).

    >>> depth_plate_spec("p", 12)[1:4]
    (12, 1.0, 'normal')
    """
    return (picture, parallax_px, opacity, blend, scale_from,
            scale_from if scale_to is None else scale_to, anchor)


def as_plate_spec(entry: tuple) -> tuple:
    """Normalise a 4..7-element tuple into a canonical 7-tuple depth plate spec.

    >>> as_plate_spec(("p", 12, 0.8, "screen"))[4:]
    (1.0, 1.0, None)
    """
    if len(entry) < 4:
        raise VidkitError("depth plate tuple must have at least 4 elements (picture, parallax_px, opacity, blend)")
    scale_from = entry[4] if len(entry) >= 5 else 1.0
    return (entry[0], entry[1], entry[2], entry[3], scale_from,
            entry[5] if len(entry) >= 6 else scale_from,
            entry[6] if len(entry) >= 7 else None)


def resolve_plate(picture: Picture | PictureReference) -> Picture:
    """Narrow seam resolving a Picture or lazy PictureReference without flattening alpha."""
    return picture.resolve() if hasattr(picture, "resolve") else picture


def depth_phase(crop: Crop, size: tuple[int, int], source_size: tuple[int, int]) -> float:
    """Legacy crop-derived phase helper kept for backward compatibility."""
    width, height = source_size
    neutral_width = min(width, height * size[0] / size[1])
    zoom = (neutral_width / crop.width - 1) / 0.12
    pan = ((crop.left + crop.width / 2) / width - 0.5) / 0.10
    return max(-1.0, min(1.0, zoom + pan))


def _blend_plate(result: Image.Image, plate: Image.Image, opacity: float, blend: str) -> Image.Image:
    if opacity != 1:
        plate.putalpha(plate.getchannel("A").point(lambda a: round(a * opacity)))
    if blend == "screen":
        screened = ImageChops.screen(result.convert("RGB"), plate.convert("RGB"))
        return Image.composite(screened, result.convert("RGB"), plate.getchannel("A")).convert("RGBA")
    result.alpha_composite(plate)
    return result


def _cached_plate(picture, size: tuple[int, int], plate_cache: dict | None) -> tuple[Image.Image, float]:
    """Return (image, coord_scale) pre-scaled for draft output overscan (VK-PERF-01)."""
    overscan = 1.25
    target_w = min(picture.size[0], max(1, round(size[0] * overscan)))
    target_h = min(picture.size[1], max(1, round(size[1] * overscan)))
    prescaled = target_w < picture.size[0] and target_h < picture.size[1]
    key = (id(picture), (target_w, target_h) if prescaled else picture.size)
    cached = plate_cache.get(key) if plate_cache is not None else None
    if cached is not None:
        return cached
    img = resolve_plate(picture).image
    if prescaled:
        ratio = max(target_w / img.size[0], target_h / img.size[1])
        new_size = (min(img.size[0], max(1, round(img.size[0] * ratio))),
                    min(img.size[1], max(1, round(img.size[1] * ratio))))
        if new_size != img.size:
            img = img.resize(new_size, Image.Resampling.BILINEAR)
            value = (img, new_size[0] / picture.size[0])
        else:
            value = (img, 1.0)
    else:
        value = (img, 1.0)
    if plate_cache is not None:
        plate_cache[key] = value
    return value


def _layer_transform(entry: tuple, crop: Crop, size: tuple[int, int], u: float,
                     coord_scale: float, is_bg: bool, pic_size: tuple[int, int]) -> Affine:
    _, parallax_px, _, _, scale_from, scale_to, anchor = as_plate_spec(entry)
    base_scale = size[0] / crop.width
    layer_scale = base_scale * (scale_from + (scale_to - scale_from) * u)
    # VK-DEPTH-01/02: exact signed travel from u=0 (-0.5) to u=1 (+0.5) at 720p.
    shift = parallax_px * (size[1] / REFERENCE_HEIGHT) * (u - 0.5)
    cw, ch = crop.width, crop.width * size[1] / size[0]
    ax = anchor[0] * pic_size[0] if anchor is not None else crop.left + cw / 2
    ay = anchor[1] * pic_size[1] if anchor is not None else crop.top + ch / 2
    scr_x = (ax - crop.left) * base_scale
    scr_y = (ay - crop.top) * base_scale
    tx = scr_x - ax * layer_scale + shift
    ty = scr_y - ay * layer_scale
    if is_bg:
        # VK-DEPTH-04: clamp both horizontal and vertical axes to prevent border exposure.
        tx = max(size[0] - pic_size[0] * layer_scale, min(0.0, tx))
        ty = max(size[1] - pic_size[1] * layer_scale, min(0.0, ty))
    inv = layer_scale / coord_scale
    return Affine(inv, 0, tx, 0, inv, ty)


def depth_motion_report(layers: tuple, size: tuple[int, int]) -> list[dict]:
    """Machine-readable report of declared vs actual depth travel @ 720p (VK-QC-01)."""
    rows = []
    for index, entry in enumerate(layers):
        _, parallax_px, opacity, blend, scale_from, scale_to, anchor = as_plate_spec(entry)
        rows.append({
            "index": index, "parallax_px": parallax_px,
            "shift_start_720": round(-0.5 * parallax_px, 3),
            "shift_end_720": round(0.5 * parallax_px, 3),
            "actual_travel_720": round(parallax_px, 3),
            "scale_from": scale_from, "scale_to": scale_to,
            "anchor": list(anchor) if anchor is not None else None,
            "opacity": opacity, "blend": blend,
        })
    return rows


def composite_depth(base: Image.Image, layers: tuple, crop: Crop,
                    size: tuple[int, int], progress: float, ctx: Ctx,
                    particle: Image.Image | None = None, particle_index: int | None = None,
                    u: float | None = None, plate_cache: dict | None = None) -> Image.Image:
    """Composite ordered plates using a single clip clock ``u`` for scale and parallax."""
    result = base.convert("RGBA")
    clock = u if u is not None else max(0.0, min(1.0, (progress + 1.0) / 2.0))
    for index, entry in enumerate(layers):
        spec = as_plate_spec(entry)
        picture, _, opacity, blend = spec[:4]
        if index == particle_index and particle is not None:
            result = ImageChops.screen(result.convert("RGB"), particle).convert("RGBA")
        img, coord_scale = _cached_plate(picture, size, plate_cache)
        transform = _layer_transform(spec, crop, size, clock, coord_scale, index == 0, picture.size)
        plate = warp_in(ctx, transform, img, size)
        result = _blend_plate(result, plate, opacity, blend)
    return result.convert("RGB")
