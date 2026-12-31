"""Compositing of registered RGBA depth plates using a single clip clock (D-251)."""
from __future__ import annotations

from dataclasses import dataclass

from PIL import Image, ImageChops

from vidkit.core import Affine, Crop, Ctx, Picture, PictureReference, VidkitError

from .drawing import warp_in

REFERENCE_HEIGHT = 720


@dataclass(frozen=True)
class DepthPlate:
    """Single canonical depth-plate specification (replaces variable 4..9-tuples).

    >>> DepthPlate("p", 0.0, 12.0).parallax_px
    12.0
    """

    picture: Picture | PictureReference
    parallax_from: float
    parallax_to: float
    opacity: float = 1.0
    blend: str = "normal"
    scale_from: float = 1.0
    scale_to: float = 1.0
    anchor: tuple[float, float] | None = None

    @property
    def parallax_px(self) -> float:
        return self.parallax_to - self.parallax_from

    def shift_at(self, u: float) -> float:
        """Signed 720p horizontal shift at normalised clock ``u``."""
        return self.parallax_from + (self.parallax_to - self.parallax_from) * u

    def scale_at(self, u: float) -> float:
        """Per-plate scale factor at normalised clock ``u``."""
        return self.scale_from + (self.scale_to - self.scale_from) * u


def as_depth_plate(entry: DepthPlate | tuple) -> DepthPlate:
    """Normalise a ``DepthPlate`` or legacy 4..9-tuple without dropping explicit bounds.

    >>> p = as_depth_plate(("p", 16, 0.8, "screen"))
    >>> (p.parallax_from, p.parallax_to, p.opacity, p.blend)
    (0.0, 16.0, 0.8, 'screen')
    """
    if isinstance(entry, DepthPlate):
        return entry
    if len(entry) < 4:
        raise VidkitError("depth plate tuple must have at least 4 elements (picture, parallax_px, opacity, blend)")
    parallax_px = float(entry[1])
    scale_from = float(entry[4]) if len(entry) >= 5 else 1.0
    scale_to = float(entry[5]) if len(entry) >= 6 else scale_from
    anchor = entry[6] if len(entry) >= 7 else None
    p_from = float(entry[7]) if len(entry) >= 9 else 0.0
    p_to = float(entry[8]) if len(entry) >= 9 else parallax_px
    return DepthPlate(entry[0], p_from, p_to, float(entry[2]), entry[3], scale_from, scale_to, anchor)


def depth_plate_spec(picture: Picture | PictureReference, parallax_px: float,
                     opacity: float = 1.0, blend: str = "normal",
                     scale_from: float = 1.0, scale_to: float | None = None,
                     anchor: tuple[float, float] | None = None,
                     parallax_from: float | None = None,
                     parallax_to: float | None = None) -> DepthPlate:
    """Build a canonical ``DepthPlate`` (origin-anchored ``0 -> parallax_px`` per D-251).

    >>> p = depth_plate_spec("p", 12)
    >>> (p.parallax_from, p.parallax_to, p.opacity, p.blend)
    (0.0, 12.0, 1.0, 'normal')
    """
    p_from = 0.0 if parallax_from is None else float(parallax_from)
    p_to = float(parallax_px) if parallax_to is None else float(parallax_to)
    return DepthPlate(picture, p_from, p_to, float(opacity), blend,
                      float(scale_from), float(scale_from if scale_to is None else scale_to), anchor)


def as_plate_spec(entry: DepthPlate | tuple) -> tuple:
    """Return a backward-compatible 7-tuple view of a depth plate spec.

    >>> as_plate_spec(("p", 12, 0.8, "screen"))[1:]
    (12.0, 0.8, 'screen', 1.0, 1.0, None)
    """
    plate = as_depth_plate(entry)
    return (plate.picture, plate.parallax_px, plate.opacity, plate.blend,
            plate.scale_from, plate.scale_to, plate.anchor)


def plate_shift_bounds(entry: DepthPlate | tuple) -> tuple[float, float]:
    """Return ``(shift_start_720, shift_end_720)`` for a depth plate spec (origin-anchored per D-251).

    >>> plate_shift_bounds(("p", 16, 1.0, "normal"))
    (0.0, 16.0)
    """
    plate = as_depth_plate(entry)
    return (plate.parallax_from, plate.parallax_to)


def plate_shift_px(entry: DepthPlate | tuple, u: float) -> float:
    """Signed 720p horizontal shift at normalised clip clock ``u``.

    >>> plate_shift_px(("p", 16, 1.0, "normal"), 0.5)
    8.0
    """
    return as_depth_plate(entry).shift_at(u)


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


def _layer_transform(plate: DepthPlate, crop: Crop, size: tuple[int, int], u: float,
                     coord_scale: float, is_bg: bool, pic_size: tuple[int, int]) -> Affine:
    base_scale = size[0] / crop.width
    layer_scale = base_scale * plate.scale_at(u)
    shift = plate.shift_at(u) * (size[1] / REFERENCE_HEIGHT)
    cw, ch = crop.width, crop.width * size[1] / size[0]
    ax = plate.anchor[0] * pic_size[0] if plate.anchor is not None else crop.left + cw / 2
    ay = plate.anchor[1] * pic_size[1] if plate.anchor is not None else crop.top + ch / 2
    tx = (ax - crop.left) * base_scale - ax * layer_scale + shift
    ty = (ay - crop.top) * base_scale - ay * layer_scale
    if is_bg:
        tx = max(size[0] - pic_size[0] * layer_scale, min(0.0, tx))
        ty = max(size[1] - pic_size[1] * layer_scale, min(0.0, ty))
    inv = layer_scale / coord_scale
    return Affine(inv, 0, tx, 0, inv, ty)


def depth_motion_report(layers: tuple, size: tuple[int, int]) -> list[dict]:
    """Machine-readable report of declared vs actual depth travel @ 720p (VK-QC-01)."""
    rows = []
    for index, entry in enumerate(layers):
        plate = as_depth_plate(entry)
        rows.append({
            "index": index, "parallax_px": plate.parallax_px,
            "shift_start_720": round(plate.parallax_from, 3),
            "shift_end_720": round(plate.parallax_to, 3),
            "actual_travel_720": round(plate.parallax_px, 3),
            "scale_from": plate.scale_from, "scale_to": plate.scale_to,
            "anchor": list(plate.anchor) if plate.anchor is not None else None,
            "opacity": plate.opacity, "blend": plate.blend,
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
        plate = as_depth_plate(entry)
        if index == particle_index and particle is not None:
            result = ImageChops.screen(result.convert("RGB"), particle).convert("RGBA")
        img, coord_scale = _cached_plate(plate.picture, size, plate_cache)
        transform = _layer_transform(plate, crop, size, clock, coord_scale, index == 0, plate.picture.size)
        warped = warp_in(ctx, transform, img, size)
        result = _blend_plate(result, warped, plate.opacity, plate.blend)
    return result.convert("RGB")
