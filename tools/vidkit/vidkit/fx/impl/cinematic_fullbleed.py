"""Native cinematic full-bleed picture and typography layers.

The picture layer is deliberately skin-safe: it never sharpens, never adds
local contrast/clarity, caps both zoom and grain, and uses only a gentle
amber/teal grade.  Oil-painting texture already present in a source picture
therefore stays in the source; the renderer does not plaster another layer
of texture over faces and hands.
"""
from __future__ import annotations

import functools
import math
import random
from collections.abc import Mapping

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

from vidkit.core import Canvas, Crop, Ctx, ImagePatch, ImageSampler, Picture, PictureReference, Span, TextStyle, VidkitError
from vidkit.scene import Layer, LayerKind

from .drawing import ease, fade
from .cinematic_depth import composite_depth, depth_phase, REFERENCE_HEIGHT
from .cinematic_particles import particle_tile, particle_frame, practical_light, repeat_particle_tile
from .cinematic_options import validate_particle_options, validate_light_options
from .surface_texture import apply_grain, grain_tile, vignette_mask

__all__ = ["CinematicFullbleed", "CinematicTypography", "effective_grain", "zoom_cap"]

ZOOM_CAPS = (("establishing-push", 1.06), ("profile-drift", 1.06), ("pan", 1.06), ("memory-pull", 1.06), ("pull-back", 1.06), ("quiet-hold", 1.04), ("ending-hold", 1.05), ("macro-push", 1.12))
MAX_GRAIN = 0.015          # sigma ~= 1 grey level: film feel, not skin texture
FOREGROUNDS = ("none", "warm-bokeh", "candle-bokeh", "dust", "sun-dust", "rain", "mist", "red-glow")


def zoom_cap(move: str) -> float:
    """The highest zoom a camera move may use in the cinematic layer.

    >>> zoom_cap("profile-drift"), zoom_cap("macro-push"), zoom_cap("unknown")
    (1.06, 1.12, 1.06)
    """
    return dict(ZOOM_CAPS).get(move, 1.06)


def effective_grain(value: float) -> float:
    """Normalise legacy grain values to the skin-safe native amount.

    The retired project renderer wrote ``grain: 5`` for ffmpeg temporal
    noise.  Native vidkit grain is a 0..1 amount; anything at or above the
    cap is clamped instead of being interpreted as five times full noise.

    >>> effective_grain(5), effective_grain(0.01), effective_grain(-1)
    (0.015, 0.01, 0.0)
    """
    return max(0.0, min(MAX_GRAIN, float(value)))


def _grade_lut() -> list[int]:
    """Gentle amber highlights / teal shadows with lifted blacks.

    Contrast is intentionally almost neutral.  There is no S-curve strong
    enough to carve pores or impasto ridges out of a face.
    """
    lut: list[int] = []
    for channel in range(3):
        for v in range(256):
            x = v / 255.0
            lifted = 0.018 + 0.972 * x                    # blacks never crush to mud
            warm = (x - 0.5) * (0.018 if channel == 0 else -0.020 if channel == 2 else 0.004)
            teal_shadow = (1.0 - x) * (0.010 if channel == 2 else -0.004 if channel == 0 else 0.003)
            lut.append(max(0, min(255, round((lifted + warm + teal_shadow) * 255))))
    return lut


@functools.lru_cache(maxsize=16)
def _lut_for(flicker_factor: float) -> tuple[int, ...]:
    """The grade LUT with living-light brightness folded in (one point pass).

    Quantised to 0.2% steps so a long film reuses a handful of tables.
    """
    step = round((flicker_factor - 1.0) / 0.002)
    factor = 1.0 + step * 0.002
    base = _grade_lut()
    return tuple(base if step == 0 else [max(0, min(255, round(v * factor))) for v in base])




class CinematicFullbleed(Layer):
    """A full-frame still with restrained camera, living light and grade.

    >>> CinematicFullbleed.zoom_range("memory-pull", 1.13, 1.05)
    (1.06, 1.05)
    """

    kind = LayerKind.IMAGE
    text = ""

    def __init__(self, picture: Picture | PictureReference, span: Span | tuple[float, float], source: str,
                 sampler: ImageSampler, focal: tuple[float, float] = (0.5, 0.38),
                 camera: Mapping | None = None, foreground: str = "none", flicker: bool = False,
                 grade: str = "amber-teal", grain: float = 0.01, vignette: str | float = "soft",
                 letterbox_ratio: float = 0.0444, camera_seconds: float | None = None, depth: tuple = (), master_id: str = "", particle_options: Mapping | None = None, light_options: Mapping | None = None, particle_index: int | None = None) -> None:
        if foreground not in FOREGROUNDS:
            raise VidkitError(f"cinematic-fullbleed foreground {foreground!r} is not known",
                              fix=f"use one of {', '.join(FOREGROUNDS)}")
        if grade not in ("amber-teal", "none"):
            raise VidkitError(f"cinematic-fullbleed grade {grade!r} is not known", fix='use "amber-teal" or "none"')
        cam = dict(camera or {})
        self._picture, self._span, self._source, self._sampler = picture, Span.from_value(span), source, sampler
        self._setup_camera(cam, focal, camera_seconds)
        self._light_options = validate_light_options(light_options)
        self._particle_options = validate_particle_options(particle_options)
        if foreground in ("mist", "red-glow") and self._particle_options is None:
            raise VidkitError("mist and red-glow need particle_options", fix="set particle_options to an object")
        self._particle_index = particle_index
        self._depth = tuple(depth)
        self.master_id = master_id
        self._foreground, self._flicker, self._grade = foreground, bool(flicker), grade
        self._grain = effective_grain(grain)
        self._grain_tile = grain_tile(self._grain, 906) if self._grain > 0 else None
        self._vignette = 0.16 if vignette == "soft" else max(0.0, min(0.25, float(vignette)))
        self._letterbox = max(0.0, min(0.0704, float(letterbox_ratio)))  # share of frame height; cap keeps picture dominant
        self._fg_cache: dict[tuple[str, int, int], Image.Image] = {}
        self._vig_cache: dict[tuple[int, int], Image.Image] = {}
        self._black_cache: dict[tuple[int, int], Image.Image] = {}
        self._bar_cache: dict[tuple[int, int], tuple[Image.Image, Image.Image]] = {}

    def _setup_camera(self, cam, focal, camera_seconds):
        self._camera_seconds = camera_seconds
        self.continuity = cam.get("continuity", "")
        if not isinstance(self.continuity, str):
            raise VidkitError("camera.continuity must be a group name")
        self.picture_identity = self._picture
        self._focal = (min(1.0, max(0.0, float(focal[0]))), min(1.0, max(0.0, float(focal[1]))))
        self._move = str(cam.get("move", "quiet-hold"))
        self._easing = cam.get("easing", "smooth")
        if self._easing not in ("smooth", "linear"):
            raise VidkitError(f"unknown cinematic camera easing {self._easing!r}",
                              fix='use "smooth" or "linear"')
        self._zoom = self.zoom_range(self._move, float(cam.get("zoom_from", 1.0)), float(cam.get("zoom_to", 1.03)))
        # Pan is also capped: a travelling crop magnifies one side of a face
        # and makes a still feel like a slide being dragged.
        self._pan = (max(-0.03, min(0.03, float(cam.get("pan_x", 0.0)))),
                     max(-0.02, min(0.02, float(cam.get("pan_y", 0.0)))))

    @staticmethod
    def zoom_range(move: str, zoom_from: float, zoom_to: float) -> tuple[float, float]:
        cap = zoom_cap(move)
        return (max(1.0, min(cap, float(zoom_from))), max(1.0, min(cap, float(zoom_to))))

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
        duration = max(0.01, self._camera_seconds or (self._span[1] - self._span[0]))
        progress = max(0.0, min(1.0, (t - self._span[0]) / duration))
        return progress if self._easing == "linear" else ease(progress)

    def depth_offsets(self, t: float, size: tuple[int, int]) -> tuple[float, ...]:
        """Actual per-plate horizontal offsets in output pixels."""
        progress = depth_phase(self.crop_at(t, size), size, self._picture.size) if self._depth else 0.0
        offsets = [layer[1] * size[1] / REFERENCE_HEIGHT * progress for layer in self._depth]
        if offsets:
            crop = self.crop_at(t, size)
            scale = size[0] / crop.width
            offsets[0] = max((crop.left + crop.width - self._depth[0][0].size[0]) * scale,
                             min(crop.left * scale, offsets[0]))
        return tuple(offsets)

    def crop_at(self, t: float, frame_size: tuple[int, int]) -> Crop:
        """The focal-aware cover crop at scene time ``t`` (zoom already capped)."""
        iw, ih = self._picture.size
        w, h = frame_size
        aspect = w / h
        base_w = min(float(iw), ih * aspect)
        u = self.camera_progress(t)
        zoom = self._zoom[0] + (self._zoom[1] - self._zoom[0]) * u
        crop_w = base_w / zoom
        crop_h = crop_w / aspect
        cx = (self._focal[0] + self._pan[0] * (u - 0.5)) * iw
        cy = (self._focal[1] + self._pan[1] * (u - 0.5)) * ih
        left = min(max(cx - crop_w / 2, 0.0), max(0.0, iw - crop_w))
        top = min(max(cy - crop_h / 2, 0.0), max(0.0, ih - crop_h))
        return Crop(left, top, crop_w)

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        frame = self._sampler.sample(self._picture, self.crop_at(t, canvas.size), canvas.size).image.convert("RGB")
        if self._depth:
            progress = depth_phase(self.crop_at(t, canvas.size), canvas.size, self._picture.size)
            particle = self._foreground_layer(canvas.size, t) if self._particle_index is not None and self._foreground != "none" else None
            frame = composite_depth(frame, self._depth, self.crop_at(t, canvas.size),
                                    canvas.size, progress, ctx, particle, self._particle_index,
                                    u=self.camera_progress(t))
        # One point pass only: no saturation/contrast/sharpen stack on skin.
        # The LUT warms highlights, cools shadows, lifts crushed blacks, and
        # carries the sub-one-percent living-light flicker when asked.
        factor = 1.0 + 0.008 * math.sin(t * 7.3) * math.sin(t * 2.9 + 1.7) if self._flicker else 1.0
        if self._grade == "amber-teal":
            frame = frame.point(list(_lut_for(factor)))
        elif self._flicker:
            frame = ImageEnhance.Brightness(frame).enhance(factor)
        if self._light_options is not None:
            threshold, radius, strength = self._light_options
            frame = practical_light(frame, threshold, radius * canvas.size[1] / REFERENCE_HEIGHT, strength)
        if self._foreground != "none" and self._particle_index is None:
            frame = ImageChops.screen(frame, self._foreground_layer(canvas.size, t))
        if self._vignette > 0:
            mask = self._vig_cache.get(canvas.size)
            if mask is None:
                mask = vignette_mask(canvas.size, self._vignette)
                self._vig_cache = {canvas.size: mask}
            black = self._black_cache.get(canvas.size)
            if black is None:
                black = Image.new("RGB", canvas.size, (0, 0, 0))
                self._black_cache = {canvas.size: black}
            frame = Image.composite(black, frame, mask)
        if self._grain_tile is not None:
            frame = apply_grain(frame, self._grain_tile, int(t * 24))
        canvas.paste(frame.convert("RGBA"), (0, 0))
        self._draw_letterbox(canvas)

    def _foreground_layer(self, size: tuple[int, int], t: float) -> Image.Image:
        """Very soft procedural foreground; alpha is capped so faces stay clean."""
        w, h = size
        if self._particle_options is not None:
            options = self._particle_options
            key = (self._foreground, w, h)
            tile = self._fg_cache.get(key)
            if tile is None:
                scale = h / REFERENCE_HEIGHT
                tile = particle_tile(self._foreground, size, options["count"], options["seed"],
                    (options["radius"][0] * scale, options["radius"][1] * scale), options["blur"] * scale)
                tile = repeat_particle_tile(tile)
                self._fg_cache = {key: tile}
            speed = tuple(v * h / REFERENCE_HEIGHT for v in options["speed"])
            return particle_frame(tile, t, speed, options["strength"], options["exclusions"], size)
        key = (self._foreground, w, h)
        sprite = self._fg_cache.get(key)
        if sprite is None:
            sprite = self._build_foreground_sprite(w, h)
            self._fg_cache = {key: sprite}
        scale = max(0.5, w / 854.0)
        pad_x, pad_y = round(120 * scale), round(64 * scale)
        speed = (22 if self._foreground == "rain" else 5) * scale
        ox = int((t * speed * 0.6) % pad_x)
        oy = int((t * speed) % pad_y)
        return sprite.crop((pad_x - ox, pad_y - oy, pad_x - ox + w, pad_y - oy + h))

    def _build_foreground_sprite(self, w: int, h: int) -> Image.Image:
        if True:
            scale = max(0.5, w / 854.0)
            pad_x, pad_y = round(120 * scale), round(64 * scale)
            ov = Image.new("RGBA", (w + pad_x, h + pad_y), (0, 0, 0, 0))
            draw = ImageDraw.Draw(ov)
            rng = random.Random(906 + sum(ord(c) for c in self._foreground))
            if self._foreground in ("warm-bokeh", "candle-bokeh"):
                for _ in range(18):
                    x, y = rng.uniform(0, ov.width), rng.uniform(0, ov.height)
                    r = rng.uniform(18, 58) * scale
                    alpha = rng.randint(7, 20)
                    colour = (255, 176, 92, alpha) if self._foreground == "warm-bokeh" else (255, 205, 130, alpha)
                    draw.ellipse((x - r, y - r, x + r, y + r), fill=colour)
                ov = ov.filter(ImageFilter.GaussianBlur(14 * scale))
            elif self._foreground in ("dust", "sun-dust"):
                for _ in range(64):
                    x, y = rng.uniform(0, ov.width), rng.uniform(0, ov.height)
                    r = rng.uniform(0.7, 2.0) * scale
                    alpha = rng.randint(10, 30) if self._foreground == "sun-dust" else rng.randint(7, 20)
                    draw.ellipse((x - r, y - r, x + r, y + r), fill=(255, 232, 190, alpha))
                ov = ov.filter(ImageFilter.GaussianBlur(1.4 * scale))
            elif self._foreground == "rain":
                for _ in range(110):
                    x, y = rng.uniform(0, ov.width), rng.uniform(0, ov.height)
                    length = rng.uniform(14, 32) * scale
                    draw.line((x, y, x - length * 0.22, y + length),
                              fill=(205, 225, 235, rng.randint(18, 42)), width=max(1, round(scale)))
                ov = ov.filter(ImageFilter.GaussianBlur(0.7 * scale))
            # Screen-blend sprite: premultiply by alpha once, at low strength.
            raw = ov.convert("RGBA")
            rgb = Image.new("RGB", raw.size, (0, 0, 0))
            rgb.paste(raw.convert("RGB"), (0, 0), raw.getchannel("A").point(lambda a: round(a * 0.55)))
            return rgb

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
        self._vig_cache.clear()
        self._black_cache.clear()
        self._bar_cache.clear()
        self._sampler.clear_cache()


class CinematicTypography(Layer):
    """Title/chapter/ending words as a lower-third, never a paper plate.

    ``span_offset``/``total_seconds`` let the timeline compiler split one
    overlay across several video beats while the fade still follows the
    overlay's own clock.

    >>> CinematicTypography((0.0, 4.0), "CHƯƠNG HAI", kicker="x").amount(2.0)
    1.0
    """

    kind = LayerKind.TEXT
    glyph_only = True

    def __init__(self, span: Span | tuple[float, float], title: str, kicker: str = "", subtitle: str = "",
                 span_offset: float = 0.0, total_seconds: float | None = None, align: str = "left") -> None:
        self._span = Span.from_value(span)
        self._title, self._kicker, self._subtitle = title, kicker, subtitle
        self._offset = float(span_offset)
        self._total = float(total_seconds) if total_seconds else max(0.01, self._span[1] - self._span[0])
        self._align = align if align in ("left", "center") else "left"

    @property
    def span(self) -> Span:
        return self._span

    @property
    def source(self) -> str:
        return ""

    @property
    def text(self) -> str:
        return " ".join(p for p in (self._kicker, self._title, self._subtitle) if p)

    @property
    def moving(self) -> bool:
        return True

    def amount(self, t: float) -> float:
        local = self._offset + (t - self._span[0])
        return fade(local, 0.0, self._total, min(0.7, self._total / 3))

    def draw(self, canvas: Canvas, t: float, ctx: Ctx) -> None:
        a = self.amount(t)
        if a <= 0 or not self._title:
            return
        w, h = canvas.size
        k = w * 0.0005208  # design px at reference width, as a share of frame width
        # A soft lower scrim only; no card, no paper, no hard plate edge.
        scrim_h = round(h * 0.30)
        scrim = Image.new("RGBA", (w, scrim_h), (5, 4, 3, 0))
        alpha = Image.linear_gradient("L").resize((w, scrim_h)).point(lambda v: round(v * 0.52 * a))
        scrim.putalpha(alpha)
        canvas.composite(ImagePatch(scrim, (0, h - scrim_h)))
        title_font = ctx.fonts.load_role("serif_semibold", max(20, round(58 * k)))
        small_font = ctx.fonts.load_role("sans_bold", max(11, round(22 * k)))
        sub_font = ctx.fonts.load_role("serif", max(13, round(30 * k)))
        title_w, _ = ctx.text.measure([self._title], title_font)
        x = w // 2 if self._align == "center" else round(112 * k) + title_w / 2
        base = h - round(118 * k)
        if self._kicker:
            canvas.composite(ctx.text.render_lines(canvas.size, [self._kicker], small_font,
                                                   (x, base - round(74 * k)),
                                                   TextStyle((232, 196, 150), round(235 * a), (0, 0, 0), max(1, round(2 * k))), 1.1))
            rule_w = round(92 * k)
            rule_x = round(x - title_w / 2) if self._align == "left" else round(x - rule_w / 2)
            rule = Image.new("RGBA", (rule_w, max(1, round(3 * k))), (196, 64, 48, round(235 * a)))
            canvas.composite(ImagePatch(rule, (rule_x, base - round(48 * k))))
        canvas.composite(ctx.text.render_lines(canvas.size, [self._title], title_font, (x, base),
                                               TextStyle((246, 238, 224), round(248 * a), (0, 0, 0), max(1, round(2 * k))), 1.1))
        if self._subtitle:
            canvas.composite(ctx.text.render_lines(canvas.size, [self._subtitle], sub_font,
                                                   (x, base + round(58 * k)),
                                                   TextStyle((226, 214, 196), round(235 * a), (0, 0, 0), max(1, round(2 * k))), 1.1))
