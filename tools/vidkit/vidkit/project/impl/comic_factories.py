"""The layer factories of `vidkit.comic` for `scenes.json`: `comic-panel`, `comic-motion`, `comic-bubble`, `comic-sfx`, `comic-manpu` and `comic-fx` (EPIC-040E, VK-156, VK-158, VK-159)."""
from __future__ import annotations

from vidkit.comic import (
    ColorShiftLayer,
    ComicSfxTextLayer,
    DeadpanHoldLayer,
    DiagonalSplitLayer,
    DirectionalSpeedLinesLayer,
    ExtractedBubbleOverlayLayer,
    ImpactBurstLayer,
    ImpactFrameLayer,
    InsetPanelLayer,
    ManpuAnchorSpec,
    ManpuOverlayLayer,
    MasterFrameMotionLayer,
    PanelBreakingLayer,
    PanelSpec,
    PolygonPanelLayout,
    PolygonPoint,
    RadialFocusLinesLayer,
    SfxTextSpec,
    SpeedLinesLayer,
    SpeechBubbleSpec,
    SplitKeyframe,
    VectorSpeechBubbleLayer,
    VerticalGloomLinesLayer,
)
from vidkit.core import Span, VidkitError
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import lookup, span_of
from .gap_factories import options_of
from .scene_file_reader import parse_layer_spec

__all__ = ["ComicBubbleFactory", "ComicFxFactory", "ComicManpuFactory", "ComicMotionFactory", "ComicPanelFactory", "ComicSfxFactory", "COMIC_WORDS"]

COMIC_WORDS = ("comic-panel", "comic-motion", "comic-bubble", "comic-sfx", "comic-manpu", "comic-fx")


def _spec(spec: BaseLayerSpec | dict) -> BaseLayerSpec:
    return parse_layer_spec(spec) if isinstance(spec, dict) else spec


def _fail(word: str, scope: SceneScope, message: str, fix: str) -> VidkitError:
    return VidkitError(f"the {word} entry {message}", scene=scope.name, fix=fix)


def _polygon(raw: dict, scope: SceneScope, word: str) -> tuple[PolygonPoint, ...]:
    points = raw.get("polygon")
    if not isinstance(points, (list, tuple)) or len(points) < 3:
        raise _fail(word, scope, f"needs a `polygon` of at least three points, got {points!r}", "write `polygon` as [[x, y], ...] in frame ratios (0 to 1)")
    try:
        return tuple(PolygonPoint(float(p[0]), float(p[1])) for p in points)
    except (TypeError, ValueError, IndexError) as exc:
        raise _fail(word, scope, f"has a bad `polygon` point: {exc}", "write each point as [x, y] in frame ratios (-0.25 to 1.25)") from exc


def _picture(name: object, key: str, scope: SceneScope, word: str):
    if not isinstance(name, str) or not name:
        raise _fail(word, scope, f"has no `{key}`", f"add `{key}` with a picture id of the scene")
    return lookup(scope.pictures, name, "picture", scope)


def _panel_spec(raw: dict, scope: SceneScope, kind: str, word: str) -> PanelSpec:
    opts = options_of(raw, scope, numbers=("border_width_ratio", "enter_seconds", "zoom", "enter_scale", "exit_seconds", "exit_scale"),
                      pairs=("enter_offset", "focal", "exit_offset"), colours=("border_colour", "gutter_colour"))
    if "placement" in raw:
        opts["placement"] = raw["placement"]
    try:
        return PanelSpec(kind=kind, polygon=_polygon(raw, scope, word), **{k: (tuple(v) if isinstance(v, tuple) else v) for k, v in opts.items()})
    except VidkitError as exc:
        raise VidkitError(exc.message, scene=scope.name, fix=exc.fix) from exc


class ComicPanelFactory(LayerFactory):
    """`comic-panel`: a picture inside a comic panel. `kind` is `polygon` (default), `inset`, `diagonal_split` or `panel_breaking`."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        raw, word = _spec(spec).extra, "comic-panel"
        span, source, kind = span_of(_spec(spec), scope), scope.source or "MasterFrame", raw.get("kind", "polygon")
        if kind == "diagonal_split":
            return self._split(raw, scope, span, source)
        if kind == "inset":
            return InsetPanelLayer(_picture(raw.get("picture"), "picture", scope, word), _panel_spec(raw, scope, "inset", word), span, source)
        panel = PolygonPanelLayout(_picture(raw.get("picture"), "picture", scope, word), _panel_spec(raw, scope, "full_bleed", word), span, source)
        if kind == "panel_breaking":
            return PanelBreakingLayer(panel, _picture(raw.get("cutout"), "cutout", scope, word), span, source)
        if kind != "polygon":
            raise _fail(word, scope, f"has `kind` {kind!r}", "use `kind` polygon, inset, diagonal_split or panel_breaking")
        return panel

    @staticmethod
    def _split_keys(raw: dict, scope: SceneScope) -> tuple[SplitKeyframe, ...]:
        items = raw.get("split_keys")
        if items is None:
            return ()
        if not isinstance(items, (list, tuple)) or not items:
            raise _fail("comic-panel", scope, f"has invalid `split_keys` {items!r}", "write `split_keys` as [{'at': s, 'split_top_x': x0, 'split_bottom_x': x1}, ...]")
        try:
            return tuple(SplitKeyframe.from_mapping(item) for item in items)
        except VidkitError as exc:
            raise VidkitError(exc.message, scene=scope.name, fix=exc.fix) from exc

    @staticmethod
    def _split(raw: dict, scope: SceneScope, span: Span, source: str) -> Layer:
        names = raw.get("pictures")
        if not isinstance(names, (list, tuple)) or len(names) != 2:
            raise _fail("comic-panel", scope, f"with `kind` diagonal_split needs two `pictures`, got {names!r}", "write `pictures` as [left id, right id]")
        opts = options_of(raw, scope, numbers=("split_top_x", "split_bottom_x", "gutter_width_ratio"), colours=("gutter_colour",))
        opts.setdefault("split_top_x", 0.5)
        opts.setdefault("split_bottom_x", 0.5)
        try:
            split_keys = ComicPanelFactory._split_keys(raw, scope)
            return DiagonalSplitLayer(lookup(scope.pictures, names[0], "picture", scope), lookup(scope.pictures, names[1], "picture", scope), span=span, source=source, split_keys=split_keys, **opts)
        except VidkitError as exc:
            raise VidkitError(exc.message, scene=scope.name, fix=exc.fix) from exc


class ComicMotionFactory(LayerFactory):
    """`comic-motion`: a plate with a slow `static`, `breath`, `bob`, `slide_in` or `parallax` motion."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        raw = _spec(spec).extra
        opts = options_of(raw, scope, numbers=("amplitude_ratio", "period_seconds", "span_offset", "total_seconds"))
        if "motion_kind" in raw:
            opts["motion_kind"] = str(raw["motion_kind"])
        try:
            return MasterFrameMotionLayer(_picture(raw.get("picture"), "picture", scope, "comic-motion"), span_of(_spec(spec), scope), source=scope.source or "MasterFrame", **opts)
        except VidkitError as exc:
            raise VidkitError(exc.message, scene=scope.name, fix=exc.fix) from exc


def _target_span(raw: dict, scope: SceneScope) -> Span | None:
    pair = raw.get("target_span")
    if pair is None:
        return None
    if not isinstance(pair, (list, tuple)) or len(pair) != 2:
        raise _fail("comic-bubble", scope, f"has a `target_span` of {pair!r}", "write `target_span` as [start, end], each a number of seconds from the start of the clip or \"end\"")
    return Span(scope.at(pair[0]), scope.at(pair[1]))


def _ratios(value: object, key: str, count: int, scope: SceneScope, word: str) -> tuple[float, ...] | None:
    if value is None:
        return None
    try:
        values = tuple(float(v) for v in value)
    except (TypeError, ValueError):
        values = ()
    if len(values) != count:
        raise _fail(word, scope, f"has `{key}` {value!r}", f"write `{key}` as {count} numbers in frame ratios")
    return values


class ComicBubbleFactory(LayerFactory):
    """`comic-bubble`: a speech bubble drawn by the kit, or with `style` extracted_overlay a cut-out bubble picture (`picture`)."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        raw, word = _spec(spec).extra, "comic-bubble"
        box = _ratios(raw.get("box_ratio"), "box_ratio", 4, scope, word)
        if box is None:
            raise _fail(word, scope, "has no `box_ratio`", "add `box_ratio` as [x0, y0, x1, y1] in frame ratios")
        style = str(raw.get("style", "normal"))
        fields = {"tail_tip_ratio": _ratios(raw.get("tail_tip_ratio"), "tail_tip_ratio", 2, scope, word), "target_phrase": raw.get("target_phrase"), **options_of(raw, scope, numbers=("pop_seconds", "max_font_ratio"))}
        if "text_box_ratio" in raw:
            fields["text_box_ratio"] = _ratios(raw["text_box_ratio"], "text_box_ratio", 4, scope, word)
        if "font_role" in raw:
            if not isinstance(raw["font_role"], str) or not raw["font_role"]:
                raise _fail(word, scope, f"has `font_role` {raw['font_role']!r}", "write `font_role` as a non-empty role name")
            fields["font_role"] = raw["font_role"]
        if "hold_highlight" in raw:
            if not isinstance(raw["hold_highlight"], bool):
                raise _fail(word, scope, f"has `hold_highlight` {raw['hold_highlight']!r}", "write `hold_highlight` as true or false")
            fields["hold_highlight"] = raw["hold_highlight"]
        try:
            bubble = SpeechBubbleSpec(style=style, text=str(raw.get("text", "")), box_ratio=box, **{k: v for k, v in fields.items() if v is not None},
                                      overlay_image_path=None if style != "extracted_overlay" else _overlay_marker(raw))
            span, target = span_of(_spec(spec), scope), _target_span(raw, scope)
            if style == "extracted_overlay":
                return ExtractedBubbleOverlayLayer(_picture(raw.get("picture"), "picture", scope, word), bubble, span, target)
            return VectorSpeechBubbleLayer(bubble, span, target)
        except VidkitError as exc:
            raise VidkitError(exc.message, scene=scope.name, fix=exc.fix) from exc


def _overlay_marker(raw: dict):
    from pathlib import Path
    return Path(str(raw.get("picture", "bubble")))


class ComicSfxFactory(LayerFactory):
    """`comic-sfx`: stylized comic lettering such as `SPLASH!`; QA counts it as disruptive."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        raw = _spec(spec).extra
        anchor = _ratios(raw.get("anchor_ratio"), "anchor_ratio", 2, scope, "comic-sfx")
        if anchor is None:
            raise _fail("comic-sfx", scope, "has no `anchor_ratio`", "add `anchor_ratio` as [x, y] in frame ratios")
        opts = options_of(raw, scope, numbers=("tilt_deg", "scale"))
        if "burst_style" in raw:
            opts["burst_style"] = str(raw["burst_style"])
        try:
            return ComicSfxTextLayer(SfxTextSpec(text=str(raw.get("text", "")), anchor_ratio=anchor, **opts), span_of(_spec(spec), scope))
        except VidkitError as exc:
            raise VidkitError(exc.message, scene=scope.name, fix=exc.fix) from exc


class ComicManpuFactory(LayerFactory):
    """`comic-manpu`: an emotion symbol placed by head units (`U`) beside a head; `picture` supplies the symbol, otherwise it is drawn."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        raw = _spec(spec).extra
        opts = options_of(raw, scope, numbers=("head_height_u_ratio", "size_u", "pulse_hz"), pairs=("head_center_ratio", "offset_u"))
        picture = _picture(raw.get("picture"), "picture", scope, "comic-manpu") if raw.get("picture") else None
        try:
            return ManpuOverlayLayer(ManpuAnchorSpec(kind=str(raw.get("kind", "sweat")), **opts), span_of(_spec(spec), scope), picture)
        except VidkitError as exc:
            raise VidkitError(exc.message, scene=scope.name, fix=exc.fix) from exc


def _parse_count(value: object, scope: SceneScope) -> int:
    try:
        return int(value)
    except (TypeError, ValueError) as exc:
        raise _fail("comic-fx", scope, f"has invalid `count` {value!r}", "write `count` as an integer") from exc


class ComicFxFactory(LayerFactory):
    """`comic-fx`: a signature effect: `speed_lines`, `radial_focus_lines`, `gloom_lines`, `directional_lines`, `impact_burst`, `impact_frame`, `color_shift` or `deadpan_hold`."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        raw, kind = _spec(spec).extra, str(_spec(spec).extra.get("kind", ""))
        span = span_of(_spec(spec), scope)
        common_opt = {"disruptive": bool(raw["disruptive"])} if "disruptive" in raw else {}
        cnt = {"count": _parse_count(raw["count"], scope)} if "count" in raw else {}
        if kind == "speed_lines":
            opts = options_of(raw, scope, pairs=("center_ratio",), colours=("colour",))
            return SpeedLinesLayer(span, **opts, **cnt)
        if kind == "radial_focus_lines":
            opts = options_of(raw, scope, numbers=("inner_radius_ratio", "outer_radius_ratio", "opacity", "fade_in_seconds", "fade_out_seconds"), pairs=("center_ratio",), colours=("colour",))
            return RadialFocusLinesLayer(span, **opts, **common_opt, **cnt, **({"taper": bool(raw["taper"])} if "taper" in raw else {}))
        if kind == "gloom_lines":
            opts = options_of(raw, scope, numbers=("opacity", "drift_ratio", "fade_in_seconds", "fade_out_seconds"), colours=("colour",))
            region = _ratios(raw.get("region_ratio"), "region_ratio", 4, scope, "comic-fx")
            return VerticalGloomLinesLayer(span, **opts, **common_opt, **({"region_ratio": region} if region is not None else {}), **cnt)
        if kind == "directional_lines":
            opts = options_of(raw, scope, numbers=("angle_deg", "opacity", "scroll_speed_ratio", "fade_in_seconds", "fade_out_seconds"), colours=("colour",))
            return DirectionalSpeedLinesLayer(span, **opts, **common_opt, **cnt, **({"taper": bool(raw["taper"])} if "taper" in raw else {}))
        if kind == "impact_burst":
            opts = options_of(raw, scope, numbers=("inner_radius_ratio", "outer_radius_ratio", "opacity", "fade_in_seconds", "fade_out_seconds"), pairs=("center_ratio",), colours=("colour",))
            return ImpactBurstLayer(span, **opts, **common_opt, **cnt, **({"taper": bool(raw["taper"])} if "taper" in raw else {}))
        if kind == "impact_frame":
            return ImpactFrameLayer(span, **options_of(raw, scope, numbers=("opacity",), colours=("flash_colour",)))
        if kind == "color_shift":
            return ColorShiftLayer(span, **options_of(raw, scope, numbers=("opacity",), colours=("tint_colour",)), **common_opt)
        if kind == "deadpan_hold":
            return DeadpanHoldLayer(span, **options_of(raw, scope, numbers=("min_silence_seconds",)))
        raise _fail("comic-fx", scope, f"has `kind` {kind!r}", "use `kind` speed_lines, radial_focus_lines, gloom_lines, directional_lines, impact_burst, impact_frame, color_shift or deadpan_hold")
