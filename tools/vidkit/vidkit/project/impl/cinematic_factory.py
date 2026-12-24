"""Factories for the cinematic word layers: `cinematic-fullbleed`,
`title-typography` and `chapter-typography`.

These are word layers beside the comic words, not catalogue `FX-nn` effects:
a timeline writes them by name and every key rides in `extra`. The picture
layer is skin-safe by construction (see `vidkit.fx.CinematicFullbleed`):
zoom and grain are capped there, so a timeline cannot re-introduce the
magnified impasto / temporal-noise texture the owner rejected.
"""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import CinematicFullbleed, CinematicTypography
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.video_build import SceneScope
from .factory_helpers import checked_make, lookup, span_of
from .scene_file_reader import parse_layer_spec

__all__ = ["ChapterTypographyFactory", "CinematicFullbleedFactory", "TitleTypographyFactory"]


def _extra(spec) -> dict:
    return dict(getattr(spec, "extra", {}) or {})


class CinematicFullbleedFactory(LayerFactory):
    """`cinematic-fullbleed`: one still, full frame, restrained camera.

    Keys: `picture` (required), `focal` [x, y] ratios, `camera`
    {move, zoom_from, zoom_to, pan_x, pan_y}, `foreground`
    (none/warm-bokeh/candle-bokeh/dust/sun-dust/rain), `flicker`,
    `grade` (amber-teal/none), `grain` (0..1 amount; legacy values above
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
        return CinematicFullbleed(
            picture, span_of(spec, scope), scope.source, scope.sampler,
            focal=(float(focal[0]), float(focal[1])),
            camera=extra.get("camera") or {},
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
