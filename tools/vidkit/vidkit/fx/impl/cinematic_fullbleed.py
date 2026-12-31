"""Native cinematic full-bleed picture layer (split cleanly per D-251 / EPIC-057E).

Skin-safe by construction: never sharpens, caps zoom/grain with explicit
warnings (never silent), and separates camera math (`cinematic_camera.py`)
and lower-third typography (`cinematic_typography.py`).
"""
from __future__ import annotations

import functools
import math
from collections.abc import Mapping

from PIL import Image, ImageChops, ImageEnhance

from vidkit.core import Canvas, Crop, Ctx, ImagePatch, ImageSampler, Picture, PictureReference, Span, VidkitError
from vidkit.scene import Layer, LayerKind

from .cinematic_camera import camera_ease, clamp_with_note, validate_easing, zoom_cap, zoom_range
from .cinematic_depth import REFERENCE_HEIGHT, as_depth_plate, composite_depth
from .cinematic_options import validate_camera_options, validate_light_options, validate_particle_options
from .cinematic_particles import default_particle_options, legacy_foreground_sprite, particle_frame, particle_tile, practical_light, repeat_particle_tile
from .cinematic_typography import CinematicTypography
from .drawing import ease
from .surface_texture import apply_grain, grain_tile, vignette_mask

__all__ = ["CinematicFullbleed", "CinematicTypography", "camera_ease", "effective_grain", "zoom_cap"]

MAX_GRAIN = 0.015
FOREGROUNDS = ("none", "warm-bokeh", "candle-bokeh", "dust", "sun-dust", "rain", "mist", "red-glow")
GRADES = (
    ("amber-teal", (0.018, 0.972, (0.018, 0.004, -0.020), (-0.004, 0.003, 0.010), 1.0, 1.0)),
    ("warm-home", (0.020, 0.968, (0.030, 0.008, -0.026), (0.004, 0.001, -0.006), 1.03, 1.01)),
    ("redlight-teal", (0.014, 0.978, (0.026, -0.004, -0.018), (-0.010, 0.004, 0.018), 1.05, 1.0)),
    ("rain-teal", (0.020, 0.966, (-0.010, 0.002, 0.014), (-0.012, 0.004, 0.020), 1.0, 1.0)),
    ("wedding-amber", (0.016, 0.976, (0.034, 0.010, -0.028), (0.002, 0.001, -0.004), 1.06, 1.02)),
    ("wedding-night", (0.014, 0.972, (0.018, 0.002, -0.016), (-0.008, 0.003, 0.014), 0.99, 1.0)),
    ("dawn", (0.026, 0.962, (0.022, 0.008, -0.010), (-0.006, 0.002, 0.012), 1.0, 1.02)),
)


def _grade_map() -> dict[str, tuple]:
    return dict(GRADES)


def effective_grain(value: float) -> float:
    """Normalise legacy grain values to the skin-safe native amount.

    >>> effective_grain(5), effective_grain(0.01), effective_grain(-1)
    (0.015, 0.01, 0.0)
    """
    return max(0.0, min(MAX_GRAIN, float(value)))


def _grade_lut(grade: str = "amber-teal") -> list[int]:
    lift, slope, highlight, shadow, _sat, _bright = _grade_map()[grade]
    lut: list[int] = []
    for channel in range(3):
        for v in range(256):
            x = v / 255.0
            val = lift + slope * x + (x - 0.5) * highlight[channel] + (1.0 - x) * shadow[channel]
            lut.append(max(0, min(255, round(val * 255))))
    return lut


@functools.lru_cache(maxsize=64)
def _lut_for(flicker_factor: float, grade: str = "amber-teal") -> tuple[int, ...]:
    step = round((flicker_factor - 1.0) / 0.002)
    factor = 1.0 + step * 0.002
    base = _grade_lut(grade)
    return tuple(base if step == 0 else [max(0, min(255, round(v * factor))) for v in base])


class CinematicFullbleed(Layer):
    """A full-frame still with restrained camera, living light and grade.

    >>> CinematicFullbleed.zoom_range("memory-pull", 1.18, 1.05)
    (1.14, 1.05)
    """

    kind = LayerKind.IMAGE
    text = ""
    zoom_range = staticmethod(zoom_range)

    def __init__(self, picture: Picture | PictureReference, span: Span | tuple[float, float], source: str,
                 sampler: ImageSampler, focal: tuple[float, float] = (0.5, 0.38),
                 camera: Mapping | None = None, foreground: str = "none", flicker: bool = False,
                 grade: str = "amber-teal", grain: float = 0.01, vignette: str | float = "soft",
                 letterbox_ratio: float = 0.0444, camera_seconds: float | None = None, depth: tuple = (),
                 master_id: str = "", particle_options: Mapping | None = None, light_options: Mapping | None = None,
                 particle_index: int | None = None, legacy_particles: bool = False,
                 focal_from: tuple[float, float] | None = None, focal_to: tuple[float, float] | None = None,
                 span_offset: float = 0.0, total_seconds: float | None = None) -> None:
        self._validate_style(foreground, grade)
        self._clamp_warnings: list[str] = []
        self._picture, self._span, self._source, self._sampler = picture, Span.from_value(span), source, sampler
        self._span_offset = float(span_offset)
        self._total_seconds = float(total_seconds) if total_seconds else None
        self._setup_camera(dict(camera or {}), focal, camera_seconds, focal_from, focal_to)
        self._setup_look(foreground, flicker, grade, grain, vignette, letterbox_ratio,
                         light_options, particle_options, particle_index, legacy_particles)
        self._depth = tuple(as_depth_plate(e) for e in depth)
        self.master_id = master_id
        self._fg_cache: dict[tuple[str, int, int], Image.Image] = {}
        self._plate_cache: dict = {}
        self._vig_cache: dict[tuple[int, int], Image.Image] = {}
        self._black_cache: dict[tuple[int, int], Image.Image] = {}
        self._bar_cache: dict[tuple[int, int], tuple[Image.Image, Image.Image]] = {}

    @staticmethod
    def _validate_style(foreground: str, grade: str) -> None:
        if foreground not in FOREGROUNDS:
            raise VidkitError(f"cinematic-fullbleed foreground {foreground!r} is not known",
                              fix=f"use one of {', '.join(FOREGROUNDS)}")
        grades = _grade_map()
        if grade not in (*grades, "none"):
            raise VidkitError(f"cinematic-fullbleed grade {grade!r} is not known",
                              fix=f"use one of {', '.join((*grades, 'none'))}")

    def _setup_look(self, foreground, flicker, grade, grain, vignette, letterbox_ratio,
                    light_options, particle_options, particle_index, legacy_particles) -> None:
        self._light_options = validate_light_options(light_options)
        self._particle_options = validate_particle_options(particle_options)
        self._legacy_particles = bool(legacy_particles)
        self._particle_index = particle_index
        self._foreground, self._flicker, self._grade = foreground, bool(flicker), grade
        self._grade_params = _grade_map().get(grade)
        self._grain = clamp_with_note("grain", grain, 0.0, MAX_GRAIN, self._clamp_warnings)
        self._grain_tile = grain_tile(self._grain, 906) if self._grain > 0 else None
        raw_vig = 0.16 if vignette == "soft" else float(vignette)
        self._vignette = clamp_with_note("vignette", raw_vig, 0.0, 0.25, self._clamp_warnings)
        self._letterbox = clamp_with_note("letterbox_ratio", letterbox_ratio, 0.0, 0.0704, self._clamp_warnings)

    def _setup_camera(self, cam, focal, camera_seconds, focal_from=None, focal_to=None) -> None:
        validate_camera_options(cam)
        self._camera_seconds = camera_seconds
        self.continuity = cam.get("continuity", "")
        if not isinstance(self.continuity, str):
            raise VidkitError("camera.continuity must be a group name")
        self.picture_identity = self._picture
        self._focal = self._clamp_focal("focal", focal)
        self._focal_from = self._clamp_focal("focal_from", focal_from or focal)
        self._focal_to = self._clamp_focal("focal_to", focal_to or focal)
        self._move = str(cam.get("move", "quiet-hold"))
        self._easing = validate_easing(cam.get("easing", "smooth"))
        raw_zf, raw_zt = float(cam.get("zoom_from", 1.0)), float(cam.get("zoom_to", 1.03))
        self._zoom = zoom_range(self._move, raw_zf, raw_zt)
        if self._zoom != (raw_zf, raw_zt):
            self._clamp_warnings.append(f"zoom {raw_zf:g}->{raw_zt:g} clamped to {self._zoom[0]:g}->{self._zoom[1]:g}")
        px = clamp_with_note("pan_x", cam.get("pan_x", 0.0), -0.03, 0.03, self._clamp_warnings)
        py = clamp_with_note("pan_y", cam.get("pan_y", 0.0), -0.02, 0.02, self._clamp_warnings)
        self._pan = (px, py)

    def _clamp_focal(self, label: str, value: tuple[float, float]) -> tuple[float, float]:
        fx = clamp_with_note(f"{label}[0]", value[0], 0.0, 1.0, self._clamp_warnings)
        fy = clamp_with_note(f"{label}[1]", value[1], 0.0, 1.0, self._clamp_warnings)
        return (fx, fy)

    @property
    def clamp_warnings(self) -> tuple[str, ...]:
        """Explicit messages for any parameter clamped to a skin-safe limit (RF-05)."""
        return tuple(self._clamp_warnings)

    @property
    def moving(self) -> bool:
        return True

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return self._source

    @property
    def detail(self) -> str:
        return (f"cinematic-fullbleed move={self._move} zoom={self._zoom[0]:g}->{self._zoom[1]:g} "
                f"foreground={self._foreground} grain={self._grain:g} grade={self._grade}")

    def camera_progress(self, t: float) -> float:
        duration = max(0.01, self._total_seconds or self._camera_seconds or (self._span[1] - self._span[0]))
        progress = max(0.0, min(1.0, (self._span_offset + (t - self._span[0])) / duration))
        return progress if self._easing == "linear" else camera_ease(progress) if self._easing == "through" else ease(progress)

    def depth_progress_at(self, t: float) -> float:
        u = self.camera_progress(t)
        zoom = self._zoom[0] + (self._zoom[1] - self._zoom[0]) * u
        pan = self._pan[0] * (u - 0.5)
        return max(-1.0, min(1.0, (zoom - 1.0) / 0.12 + pan / 0.06))

    def camera_state_at(self, t: float, frame_size: tuple[int, int]) -> tuple:
        u = self.camera_progress(t)
        zoom = self._zoom[0] + (self._zoom[1] - self._zoom[0]) * u
        crop = self.crop_at(t, frame_size)
        iw, ih = self._picture.size
        ch = crop.width * frame_size[1] / frame_size[0]
        return (t, u, zoom, crop, (crop.left + crop.width / 2) / iw,
                (crop.top + ch / 2) / ih, self.depth_progress_at(t), self.master_id)

    def depth_offsets(self, t: float, size: tuple[int, int]) -> tuple[float, ...]:
        """Actual per-plate horizontal offsets in output pixels matching composite_depth."""
        u = self.camera_progress(t)
        scale_y = size[1] / REFERENCE_HEIGHT
        offsets = [plate.shift_at(u) * scale_y for plate in self._depth]
        if offsets:
            crop = self.crop_at(t, size)
            scale = size[0] / crop.width
            offsets[0] = max((crop.left + crop.width - self._depth[0].picture.size[0]) * scale,
                             min(crop.left * scale, offsets[0]))
        return tuple(offsets)

    def depth_scales(self, t: float) -> tuple[float, ...]:
        """Per-plate scale factor at scene time ``t`` matching composite_depth (RF-12)."""
        u = self.camera_progress(t)
        return tuple(plate.scale_at(u) for plate in self._depth)

    def crop_at(self, t: float, frame_size: tuple[int, int]) -> Crop:
        iw, ih = self._picture.size
        aspect = frame_size[0] / frame_size[1]
        base_w = min(float(iw), ih * aspect)
        u = self.camera_progress(t)
        crop_w = base_w / (self._zoom[0] + (self._zoom[1] - self._zoom[0]) * u)
        crop_h = crop_w / aspect
        fx = self._focal_from[0] + (self._focal_to[0] - self._focal_from[0]) * u
        fy = self._focal_from[1] + (self._focal_to[1] - self._focal_from[1]) * u
        left = min(max((fx + self._pan[0] * (u - 0.5)) * iw - crop_w / 2, 0.0), max(0.0, iw - crop_w))
        top = min(max((fy + self._pan[1] * (u - 0.5)) * ih - crop_h / 2, 0.0), max(0.0, ih - crop_h))
        return Crop(left, top, crop_w)

    def _base_frame(self, size: tuple[int, int], t: float, ctx: Ctx) -> Image.Image:
        if self._depth:
            _, u, _, crop, _, _, progress, _ = self.camera_state_at(t, size)
            particle = self._foreground_layer(size, t) if self._particle_index is not None and self._foreground != "none" else None
            return composite_depth(Image.new("RGB", size, (0, 0, 0)), self._depth, crop,
                                   size, progress, ctx, particle, self._particle_index,
                                   u=u, plate_cache=self._plate_cache)
        return self._sampler.sample(self._picture, self.crop_at(t, size), size).image.convert("RGB")

    def _apply_grade_and_vignette(self, frame: Image.Image, size: tuple[int, int], t: float) -> Image.Image:
        factor = 1.0 + 0.008 * math.sin(t * 7.3) * math.sin(t * 2.9 + 1.7) if self._flicker else 1.0
        if self._grade != "none":
            frame = frame.point(list(_lut_for(factor, self._grade)))
            _lift, _slope, _hi, _shadow, saturation, brightness = self._grade_params
            if saturation != 1.0:
                frame = ImageEnhance.Color(frame).enhance(saturation)
            if brightness != 1.0:
                frame = ImageEnhance.Brightness(frame).enhance(brightness)
        elif self._flicker:
            frame = ImageEnhance.Brightness(frame).enhance(factor)
        if self._light_options is not None:
            threshold, radius, strength = self._light_options
            frame = practical_light(frame, threshold, radius * size[1] / REFERENCE_HEIGHT, strength)
        if self._foreground != "none" and self._particle_index is None:
            frame = ImageChops.screen(frame, self._foreground_layer(size, t))
        if self._vignette > 0:
            mask = self._vig_cache.get(size) or vignette_mask(size, self._vignette)
            black = self._black_cache.get(size) or Image.new("RGB", size, (0, 0, 0))
            self._vig_cache, self._black_cache = {size: mask}, {size: black}
            frame = Image.composite(black, frame, mask)
        return frame

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        frame = self._base_frame(canvas.size, t, ctx)
        frame = self._apply_grade_and_vignette(frame, canvas.size, t)
        if self._grain_tile is not None:
            frame = apply_grain(frame, self._grain_tile, int(t * 24))
        canvas.paste(frame.convert("RGBA"), (0, 0))
        self._draw_letterbox(canvas)

    def _foreground_layer(self, size: tuple[int, int], t: float) -> Image.Image:
        w, h = size
        key = (self._foreground, w, h)
        if not self._legacy_particles:
            options = self._particle_options or default_particle_options(self._foreground)
            tile = self._fg_cache.get(key)
            if tile is None:
                scale = h / REFERENCE_HEIGHT
                tile = repeat_particle_tile(particle_tile(
                    self._foreground, size, options["count"], options["seed"],
                    (options["radius"][0] * scale, options["radius"][1] * scale), options["blur"] * scale))
                self._fg_cache = {key: tile}
            speed = tuple(v * h / REFERENCE_HEIGHT for v in options["speed"])
            return particle_frame(tile, t, speed, options["strength"], options["exclusions"], size)
        sprite = self._fg_cache.get(key) or legacy_foreground_sprite(self._foreground, w, h)
        self._fg_cache = {key: sprite}
        scale = max(0.5, w / 854.0)
        pad_x, pad_y = round(120 * scale), round(64 * scale)
        speed = (22 if self._foreground == "rain" else 5) * scale
        ox, oy = int((t * speed * 0.6) % pad_x), int((t * speed) % pad_y)
        return sprite.crop((pad_x - ox, pad_y - oy, pad_x - ox + w, pad_y - oy + h))

    def _draw_letterbox(self, canvas: Canvas) -> None:
        if self._letterbox <= 0:
            return
        w, h = canvas.size
        bar = round(self._letterbox * h)
        if bar <= 0:
            return
        strips = self._bar_cache.get(canvas.size)
        if strips is None:
            feather = max(2, round(0.0093 * h))
            alpha = Image.new("L", (1, bar + feather), 0)
            for y in range(bar + feather):
                edge = y - bar
                alpha.putpixel((0, y), 242 if edge <= 0 else round(242 * max(0.0, 1.0 - edge / feather)))
            top = Image.new("RGBA", (w, bar + feather), (0, 0, 0, 0))
            top.putalpha(alpha.resize((w, bar + feather)))
            strips = (top, top.transpose(Image.FLIP_TOP_BOTTOM))
            self._bar_cache = {canvas.size: strips}
        canvas.composite(ImagePatch(strips[0], (0, 0)))
        canvas.composite(ImagePatch(strips[1], (0, h - strips[1].height)))

    def clear_cache(self) -> None:
        self._fg_cache.clear()
        self._plate_cache.clear()
        self._vig_cache.clear()
        self._black_cache.clear()
        self._bar_cache.clear()
        self._sampler.clear_cache()
