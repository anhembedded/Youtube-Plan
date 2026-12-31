"""Factories for the cinematic word layers: `cinematic-fullbleed`,
`title-typography` and `chapter-typography`.

These are word layers beside the comic words, not catalogue `FX-nn` effects:
a timeline writes them by name and every key rides in `extra`. The picture
layer is skin-safe by construction (see `vidkit.fx.CinematicFullbleed`):
zoom and grain are capped there, so a timeline cannot re-introduce the
magnified impasto / temporal-noise texture the owner rejected.
"""
from __future__ import annotations

import math

from PIL import ImageFilter

from vidkit.core import Picture, PictureReference, Span, VidkitError
from vidkit.fx import CinematicFullbleed, CinematicTypography, depth_plate_spec
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.video_build import SceneScope
from .factory_helpers import checked_make, lookup, span_of
from .scene_file_reader import parse_layer_spec

__all__ = ["ChapterTypographyFactory", "CinematicFullbleedFactory", "TitleTypographyFactory"]


def _extra(spec) -> dict:
    return dict(getattr(spec, "extra", {}) or {})


def _validate_role_order(roles: list[str], scope) -> None:
    """Enforce background+ -> subject+ -> foreground* order (VK-DEPTH-05)."""
    rank = {"background": 0, "subject": 1, "foreground": 2}
    if not roles or roles[0] != "background":
        raise VidkitError("the first depth layer must be background", scene=scope.name)
    if "subject" not in roles:
        raise VidkitError("depth_stack requires at least one subject layer", scene=scope.name)
    last = 0
    for role in roles:
        cur = rank[role]
        if cur < last:
            raise VidkitError("depth roles must be ordered background -> subject -> foreground", scene=scope.name)
        last = cur


def _depth_params(item, role, scope):
    parallax, opacity = float(item.get("parallax_px", 0)), float(item.get("opacity", 1))
    blur = float(item.get("blur_px", 0))
    scale_from = float(item.get("scale_from", 1.0))
    scale_to = float(item.get("scale_to", scale_from))
    raw_anchor = item.get("scale_anchor")
    anchor = None
    if raw_anchor is not None:
        if not isinstance(raw_anchor, (list, tuple)) or len(raw_anchor) != 2:
            raise VidkitError("depth scale_anchor must be [x, y] in 0..1", scene=scope.name)
        ax, ay = float(raw_anchor[0]), float(raw_anchor[1])
        if not (0.0 <= ax <= 1.0 and 0.0 <= ay <= 1.0):
            raise VidkitError("depth scale_anchor must be [x, y] in 0..1", scene=scope.name)
        anchor = (ax, ay)
    cap = 36 if role == "foreground" else 24
    if not math.isfinite(blur) or not 0 <= blur <= 24:
        raise VidkitError("depth blur_px must be between 0 and 24", scene=scope.name)
    blend = item.get("blend", "normal")
    if not math.isfinite(parallax) or abs(parallax) > cap or not math.isfinite(opacity) or not 0 <= opacity <= 1 or blend not in ("normal", "screen"):
        raise VidkitError("invalid depth parallax, opacity or blend", scene=scope.name)
    raw_from, raw_to = item.get("parallax_from"), item.get("parallax_to")
    p_from = float(raw_from) if raw_from is not None else None
    p_to = float(raw_to) if raw_to is not None else None
    for value in (p_from, p_to):
        if value is not None and (not math.isfinite(value) or abs(value) > cap):
            raise VidkitError(f"depth parallax_from/parallax_to must be within +/-{cap}", scene=scope.name)
    if not all(math.isfinite(s) and 0.85 <= s <= 1.25 for s in (scale_from, scale_to)):
        raise VidkitError("depth scale_from/scale_to must be between 0.85 and 1.25", scene=scope.name)
    return parallax, blur, opacity, blend, scale_from, scale_to, anchor, p_from, p_to


class _BlurredPicture(PictureReference):
    """Lazy Gaussian-blurred depth plate so build_scene() does not pin decoded RGBA bitmaps."""

    def __init__(self, source: Picture | PictureReference, radius: float) -> None:
        self._source, self._radius = source, radius

    @property
    def size(self) -> tuple[int, int]:
        return self._source.size

    def with_backdrop(self, colour) -> PictureReference:
        target = self._source.with_backdrop(colour) if hasattr(self._source, "with_backdrop") else self._source
        return _BlurredPicture(target, self._radius)

    def resolve(self) -> Picture:
        resolved = self._source.resolve() if hasattr(self._source, "resolve") else self._source
        blurred = resolved.image.convert("RGBa").filter(ImageFilter.GaussianBlur(self._radius)).convert("RGBA")
        return Picture(blurred, resolved.backdrop, path=resolved.path)


def _depth_layers(extra, picture, scope):
    raw = extra.get("depth_stack")
    if raw is None:
        return ()
    if not isinstance(raw, list) or len(raw) < 2:
        raise VidkitError("depth needs at least two layers", scene=scope.name, fix="add background and subject layers")
    allowed = {"picture", "role", "parallax_px", "parallax_from", "parallax_to", "opacity", "blend", "blur_px", "scale_from", "scale_to", "scale_anchor"}
    layers, roles = [], []
    for index, item in enumerate(raw):
        if not isinstance(item, dict) or not isinstance(item.get("picture"), str):
            raise VidkitError("each depth layer needs a picture", scene=scope.name)
        unknown = set(item) - allowed
        if unknown:
            raise VidkitError(f"unsupported depth keys: {sorted(unknown)}", scene=scope.name)
        role = item.get("role", "background" if index == 0 else "subject")
        if role not in ("background", "subject", "foreground"):
            raise VidkitError(f"invalid depth role {role!r}", scene=scope.name)
        roles.append(role)
        raw_plate = lookup(scope.pictures, item["picture"], "picture", scope)
        if raw_plate.size != picture.size:
            raise VidkitError("depth layer size must match master", scene=scope.name)
        if index:
            resolved = raw_plate.resolve() if hasattr(raw_plate, "resolve") else raw_plate
            if resolved.image.mode != "RGBA":
                raise VidkitError("depth subject and foreground need RGBA", scene=scope.name,
                                  fix="export the layer as an RGBA PNG")
        parallax, blur, opacity, blend, s_from, s_to, anchor, p_from, p_to = _depth_params(item, role, scope)
        # VK-DEPTH-08: blur_px is specified in 720p reference units and scaled to plate height.
        eff_blur = blur * (raw_plate.size[1] / 720.0)
        plate = _BlurredPicture(raw_plate, eff_blur) if eff_blur else raw_plate
        layers.append(depth_plate_spec(plate, parallax, opacity, blend, s_from, s_to, anchor, p_from, p_to))
    _validate_role_order(roles, scope)
    _validate_background(layers[0], scope)
    return tuple(layers)


def _validate_background(layer, scope):
    background, opacity, blend = layer.picture, layer.opacity, layer.blend
    if opacity != 1 or blend != "normal":
        raise VidkitError("depth background must be opaque and normal blend", scene=scope.name,
                          fix="use an opaque filled background plate")
    source = background._source if isinstance(background, _BlurredPicture) else background
    resolved_bg = source.resolve() if hasattr(source, "resolve") else source
    bg_img = resolved_bg.image if resolved_bg.image.mode == "RGBA" else resolved_bg.image.convert("RGBA")
    if bg_img.getchannel("A").getextrema() != (255, 255):
        raise VidkitError("depth background has transparent pixels", scene=scope.name,
                          fix="supply an opaque filled background plate")

def _particle_index(particle_between, extra, scope):
    if particle_between not in ("top", "subject-foreground"):
        raise VidkitError("invalid particle_between", scene=scope.name)
    if particle_between != "subject-foreground":
        return None
    stack = extra.get("depth_stack") or []
    roles = [item.get("role", "background" if i == 0 else "subject") for i, item in enumerate(stack)]
    if "subject" not in roles or "foreground" not in roles or roles.index("foreground") <= max(i for i, role in enumerate(roles) if role == "subject"):
        raise VidkitError("particle_between needs subject then foreground depth roles", scene=scope.name)
    return roles.index("foreground")


class CinematicFullbleedFactory(LayerFactory):
    """`cinematic-fullbleed`: one still, full frame, restrained camera.

    Keys: `picture` (required), `focal`/`focal_from`/`focal_to` [x, y]
    ratios (focal path = motivated reframe inside one master), `camera`
    {move, zoom_from, zoom_to, pan_x, pan_y, easing smooth/linear/through},
    `foreground` (none/warm-bokeh/candle-bokeh/dust/sun-dust/rain/mist/
    red-glow), `particle_options`, `light_options`, `depth_stack`, `flicker`,
    `grade` (amber-teal/warm-home/redlight-teal/rain-teal/wedding-amber/
    wedding-night/dawn/none), `grain` (0..1 amount; legacy values above
    1 are read as ffmpeg noise strength and capped), `vignette`
    (`soft` or 0..0.25), `letterbox_ratio` (share of frame height; legacy `letterbox_px_1080` still read).
    """

    @checked_make
    def make(self, spec, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        extra = _extra(spec)
        picture_name = extra.get("picture")
        if not picture_name:
            raise VidkitError("the cinematic-fullbleed entry has no `picture`", scene=scope.name,
                              fix="add `picture` naming a picture of the scene")
        picture = lookup(scope.pictures, picture_name, "picture", scope)
        focal = extra.get("focal") or (0.5, 0.38)
        camera = extra.get("camera") or {}
        span = span_of(spec, scope)
        camera_seconds = None
        if spec.span is None:
            camera_seconds = scope.slot_seconds or scope.seconds
            if scope.render_seconds is not None:
                span = Span(0.0, scope.render_seconds)
        depth = _depth_layers(extra, picture, scope)
        particle_index = _particle_index(extra.get("particle_between", "top"), extra, scope)
        return CinematicFullbleed(
            picture, span, scope.source, scope.sampler,
            focal=(float(focal[0]), float(focal[1])),
            camera=camera, camera_seconds=camera_seconds,
            depth=depth, master_id=picture_name,
            particle_options=extra.get("particle_options"), light_options=extra.get("light_options"),
            particle_index=particle_index,
            focal_from=tuple(extra["focal_from"]) if extra.get("focal_from") else None,
            focal_to=tuple(extra["focal_to"]) if extra.get("focal_to") else None,
            span_offset=float(extra.get("span_offset", 0.0)),
            total_seconds=float(extra["total_seconds"]) if extra.get("total_seconds") else None,
            foreground=str(extra.get("foreground", "none")),
            flicker=bool(extra.get("flicker", False)),
            grade=str(extra.get("grade", "amber-teal")),
            grain=float(extra.get("grain", 0.01)),
            vignette=extra.get("vignette", "soft"),
            letterbox_ratio=float(extra["letterbox_ratio"]) if "letterbox_ratio" in extra else float(extra.get("letterbox_px_1080", 48.0)) * 0.0009259,
        )


class _TypographyFactory(LayerFactory):
    """Shared make for the two typography words; subclasses name the keys."""

    @checked_make
    def make(self, spec, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        extra = _extra(spec)
        title = str(extra.get("title", "")).strip()
        if not title:
            raise VidkitError(f"the {spec.fx} entry has no `title`", scene=scope.name,
                              fix="add `title` with the words to show")
        return CinematicTypography(
            span_of(spec, scope), title,
            kicker=str(extra.get("kicker", "")),
            subtitle=str(extra.get("subtitle", "")),
            span_offset=float(extra.get("span_offset", 0.0)),
            total_seconds=float(extra["total_seconds"]) if extra.get("total_seconds") else None,
            align=str(extra.get("align", "left")),
        )


class TitleTypographyFactory(_TypographyFactory):
    """`title-typography`: opening title + subtitle, lower-third serif."""


class ChapterTypographyFactory(_TypographyFactory):
    """`chapter-typography`: kicker (chapter name) + title, lower-third serif."""
