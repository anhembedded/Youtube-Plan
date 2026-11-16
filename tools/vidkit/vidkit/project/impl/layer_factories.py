"""The factories that make the layers of a scene from its file: one class per effect."""
from __future__ import annotations

import dataclasses

from vidkit.core import DictRegistry, MapSource, Registry, Theme, VidkitError
from vidkit.fx import (CARD_STYLES, CardLine, CardPainter, Dateline, DetailGrid, EndCard, FootageLayer, GridCell, Timeline, ImageLayer, InfoCard, LabelCardPainter, Loupe, MapJourney, MapPlate, MicroPush, ObjectCaption, PanTiltReveal, PanelCardPainter, QuestionCard, RidgeSnapper, RulerTimeline, ScaleBracket, SourceTag, SplitCompare, Spotlight, Track, TrackAnimation, TwoLayerCard)
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.video_build import SceneScope

__all__ = ["BracketFactory", "CardFactory", "DatelineFactory", "EndCardFactory", "FootageFactory", "GridFactory", "JourneyFactory", "LoupeFactory", "ObjectCaptionFactory", "PanFactory", "PushFactory", "SpotlightFactory", "SplitFactory", "SourceTagFactory", "TimelineFactory", "TrackFactory", "standard_layer_registry"]


def need(spec: dict, key: str, scope: SceneScope):
    """The value of `key` in the entry, or a VidkitError that names the scene and the effect."""
    if key not in spec:
        raise VidkitError(f"the {spec.get('fx', 'effect')} entry has no `{key}`", scene=scope.name, fix=f"add `{key}` to the entry")
    return spec[key]


def card_line(item, scope: SceneScope) -> str | CardLine:
    """A line of a card: a plain string, `"---"` (a divider) or `{"text": "...", "style": "title|strong|body|accent|rule"}`; a wrong style is a VidkitError naming the scene."""
    if isinstance(item, str):
        return CardLine("", "rule") if item.strip() == "---" else item
    if not isinstance(item, dict) or item.get("style", "strong") not in CARD_STYLES:
        raise VidkitError(f"a card line must be a string or {{\"text\", \"style\"}} with a style of {', '.join(CARD_STYLES)}: {item!r}", scene=scope.name,
                          fix='write the line as "text" or {"text": "...", "style": "title"}')
    return CardLine(str(item.get("text", "")), item.get("style", "strong"))


def span_of(spec: dict, scope: SceneScope) -> tuple[float, float]:
    """`span` of an entry as scene seconds; the whole scene and the overlap with the next one when it is not given."""
    start, end = spec.get("span", [0, scope.seconds + 1.0])      # by default the effect lasts through the join into the next scene
    return (scope.at(start), scope.at(end))


def two_of(spec: dict, scope: SceneScope, key: str) -> tuple:
    """The two values of `key` (the two pictures of FX-06 and FX-16); another count is a VidkitError that names the scene, not a bare ValueError.

    >>> two_of.__name__
    'two_of'
    """
    value = need(spec, key, scope)
    if not isinstance(value, (list, tuple)) or len(value) != 2:
        raise VidkitError(f"the {spec.get('fx', 'effect')} entry needs exactly two `{key}`, got {value!r}", scene=scope.name, fix=f"write two `{key}`, the one above and the one below")
    return tuple(value)


def box_of(spec: dict, scope: SceneScope, key: str = "box") -> tuple[float, float, float, float]:
    box = need(spec, key, scope)
    if len(box) != 4:
        raise VidkitError(f"`{key}` needs four numbers (x0, y0, x1, y1)", scene=scope.name, fix="write the box in picture pixels")
    return tuple(float(v) for v in box)


class PushFactory(LayerFactory):
    """FX-01: `{"fx": "FX-01", "picture": "VA-01", "dz": 0.03, "max_zoom": 1.1, "backdrop": [18, 22, 26]}`: the picture fitted into the frame with a slow push that stops at `max_zoom`; `backdrop` is the colour around it (the picture's own corner colour when left out).

    >>> PushFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        picture = scope.pictures[need(spec, "picture", scope)]
        if "backdrop" in spec:
            picture = dataclasses.replace(picture, backdrop=tuple(int(v) for v in spec["backdrop"]))
        return ImageLayer(picture, span_of(spec, scope), scope.source, MicroPush(float(spec.get("dz", 0.03)), max_zoom=float(spec["max_zoom"]) if "max_zoom" in spec else None), scope.sampler)


class PanFactory(LayerFactory):
    """FX-02: `{"fx": "FX-02", "camera": "main", "backdrop": [18, 22, 26]}`: the picture seen through the scene's camera `main` (cameras are listed at the scene level); `backdrop` is the colour
    around the picture where the camera looks past its edge (the picture's own corner colour when left out).

    >>> PanFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        camera, picture = scope.cameras[need(spec, "camera", scope)], scope.pictures[need(spec, "picture", scope)]
        if "backdrop" in spec:
            picture = dataclasses.replace(picture, backdrop=tuple(int(v) for v in spec["backdrop"]))
        return PanTiltReveal(picture, camera, scope.sampler, scope.source, span_of(spec, scope))


class SpotlightFactory(LayerFactory):
    """FX-03: `{"fx": "FX-03", "camera": "main", "box": [x0, y0, x1, y1], "span": [from, to]}`.

    >>> SpotlightFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        return Spotlight(scope.cameras[need(spec, "camera", scope)], box_of(spec, scope), span_of(spec, scope), dim=float(spec.get("dim", 0.6)))


class BracketFactory(LayerFactory):
    """FX-04: `{"fx": "FX-04", "camera": "main", "box": [...], "label": "26.8 cm"}`; `"horizontal": false` measures the height of the box instead of its width.

    >>> BracketFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        return ScaleBracket(scope.cameras[need(spec, "camera", scope)], box_of(spec, scope), str(need(spec, "label", scope)), span_of(spec, scope), horizontal=bool(spec.get("horizontal", True)))


class LoupeFactory(LayerFactory):
    """FX-05: `{"fx": "FX-05", "picture": "VA-01", "camera": "main", "box": [...]}`: the ring marks the region the big circle shows.

    >>> LoupeFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        return Loupe(scope.pictures[need(spec, "picture", scope)], scope.cameras[need(spec, "camera", scope)], scope.sampler, box_of(spec, scope), span_of(spec, scope))


class SplitFactory(LayerFactory):
    """FX-06: `{"fx": "FX-06", "pictures": ["VA-01", "VA-08"], "boxes": [[...], [...]]}`: two pictures, one above the other; with `"real_widths": [61, 46.7]` (cm) both
    are at one scale, with `"labels": ["...", "..."]` a measuring line is drawn under each. `"slide"` (seconds the halves take to slide in, 0.6), `"push"` (slow push per second, 0.05) and
    `"margin"` (room around each box, 1.7) are optional; with `"span"` several FX-06 entries in a row change the detail each half shows as the voice moves on (VK-58).

    >>> SplitFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        a, b = two_of(spec, scope, "pictures")
        fa, fb = (tuple(float(v) for v in box) for box in need(spec, "boxes", scope))
        extra = {}
        if "real_widths" in spec:
            extra["real_widths"] = tuple(float(v) for v in spec["real_widths"])
        if "labels" in spec:
            extra["labels"] = tuple(str(v) for v in spec["labels"])
        for key in ("slide", "push", "margin"):
            if key in spec:
                extra[key] = float(spec[key])
        return SplitCompare(scope.pictures[a], scope.pictures[b], fa, fb, scope.sampler, scope.source, span_of(spec, scope), **extra)


class CardFactory(LayerFactory):
    """FX-07, FX-09 and FX-10: `{"fx": "FX-07", "lines": ["...", "..."], "span": [from, to], "y": 0.2, "size": 44}` (`y` and `size` are optional: where the card sits and the size of its text); the class is chosen by the entry's `fx`.

    >>> CardFactory(InfoCard).make.__name__
    'make'
    """

    def __init__(self, card: type, painter: CardPainter | None = None) -> None:
        self._card, self._painter = card, painter

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        kwargs = {k: float(spec[k]) if k == "y" else int(spec[k]) for k in ("y", "size") if k in spec}
        if self._painter is not None:
            kwargs["painter"] = self._painter
        return self._card([card_line(x, scope) for x in need(spec, "lines", scope)], span_of(spec, scope), **kwargs)


class JourneyFactory(LayerFactory):
    """FX-08: `{"fx": "FX-08", "camera": "main", "points": [[x, y], ...], "draw_seconds": 2.0}` or museum map plate.

    The plate gets the `map_source` this factory was given (land and borders); without one it draws no land (the defect of the first real scene, EPIC-013G).

    >>> JourneyFactory().make.__name__
    'make'
    """

    def __init__(self, map_source: MapSource | None = None) -> None:
        self._map_source = map_source

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        if spec.get("style") == "plate" or "window" in spec or "plate" in spec:
            return self._make_plate(spec, scope)
        points = [(float(x), float(y)) for x, y in need(spec, "points", scope)]
        return MapJourney(scope.cameras[need(spec, "camera", scope)], points, span_of(spec, scope), draw_seconds=float(spec.get("draw_seconds", 2.0)))

    def _make_plate(self, spec: dict, scope: SceneScope) -> Layer:
        window = tuple(float(v) for v in need(spec, "window", scope))
        places = spec.get("places", ())
        route = spec.get("route", spec.get("points", ()))
        rivers = spec.get("rivers", ())
        border_policy = str(spec.get("border_policy", "none"))
        fig = str(spec.get("fig", "FIG. 1"))
        title = str(spec.get("title", ""))
        subtitle = str(spec.get("subtitle", ""))
        footer = str(spec.get("footer", ""))
        source = str(spec.get("source", "Natural Earth"))
        map_box = tuple(float(v) for v in spec["map_box"]) if "map_box" in spec else None
        return MapPlate(span_of(spec, scope), window, map_source=self._map_source, places=places, route=route,
                        rivers=rivers, border_policy=border_policy, fig=fig, title=title,
                        subtitle=subtitle, footer=footer, source=source, map_box=map_box)


class GridFactory(LayerFactory):
    """FX-16: `{"fx": "FX-16", "pictures": ["VA-01", "VA-04"], "focus": [x0, y0, x1, y1], "cells": [{"box": [x0, y0, x1, y1], "label": "ROBE", "at": {"say": "robe"}}, ...]}`: the
    first picture above (`focus` is its box), the second in the cells below, one cell for each detail, filled in at its `at`; `margin` per cell or for all, `columns` (2), `split`
    (0.5, the share of the height for the picture above), `slide` (seconds to fade a cell in, 0.4) and `since` (the second the push of the top picture counts from) are optional (VK-60).

    >>> GridFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        a, b = two_of(spec, scope, "pictures")
        cells = [GridCell(box_of(c, scope), str(need(c, "label", scope)), scope.at(need(c, "at", scope)), float(c["margin"]) if "margin" in c else None)
                 for c in need(spec, "cells", scope)]
        extra = {k: float(spec[k]) for k in ("split", "slide", "push", "margin") if k in spec}
        if "since" in spec:
            extra["since"] = scope.at(spec["since"])
        if "columns" in spec:
            extra["columns"] = int(spec["columns"])
        return DetailGrid(scope.pictures[a], box_of(spec, scope, "focus"), scope.pictures[b], cells, scope.sampler, scope.source, span_of(spec, scope), **extra)


class FootageFactory(LayerFactory):
    """FX-17: `{"fx": "FX-17", "clip": "VA-41", "from": 6.0, "span": [0, 8], "fit": "cover", "focus": [0.5, 0.5], "speed": 1.0, "push": 0.02, "grain": 0.06, "vignette": 0.3, "fade": 0.5}`:
    the video file named by `clips` of the scene file plays from clip second `from` for the length of the span (times `speed`); a span longer than the clip has is a VidkitError
    that says how long it can be. `fade` is one number or `[in, out]` seconds. The layer paints the whole frame, so it is the bottom layer (VK-63).

    >>> FootageFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        va = need(spec, "clip", scope)
        if va not in scope.clips or scope.footage is None or scope.fps is None:
            raise VidkitError(f"the {spec.get('fx', 'FX-17')} entry names the clip {va}, which `clips` of the scene file does not list", scene=scope.name,
                              fix='add "clips": {"%s": "../clips/<file>.mp4"} to the scene file, relative to the images folder' % va)
        span, speed = span_of(spec, scope), float(spec.get("speed", 1.0))
        seconds, start = (span[1] - span[0]) * speed, float(spec.get("from", 0.0))
        if seconds <= 0 or start < 0:
            raise VidkitError(f"the {spec.get('fx', 'FX-17')} entry plays {seconds:g} s from {start:g} s", scene=scope.name, fix="use a `span` that ends after it starts, a `speed` above 0 and a `from` of 0 or more")
        clip = scope.footage.open(scope.clips[va], start, seconds + 1.0 / scope.fps, float(scope.fps))
        have = clip.frames / clip.fps
        if have < seconds - 1.0 / scope.fps - 1e-6:
            raise VidkitError(f"the {spec.get('fx', 'FX-17')} entry plays {seconds:.2f} s of {va} from {start:g} s but the clip has only {have:.2f} s from there", scene=scope.name,
                              fix=f"shorten the span to {have / speed:.2f} s, lower `speed` or start `from` earlier")
        fade = spec.get("fade", 0.0)
        fade = (float(fade[0]), float(fade[1])) if isinstance(fade, (list, tuple)) else (float(fade), float(fade))
        extra = {k: float(spec[k]) for k in ("push", "grain", "vignette") if k in spec}
        if "fit" in spec:
            extra["fit"] = str(spec["fit"])
        if "focus" in spec:
            extra["focus"] = (float(spec["focus"][0]), float(spec["focus"][1]))
        return FootageLayer(clip, scope.sampler, scope.source, span, speed=speed, fade=fade, seed=int(spec.get("seed", 0)), **extra)


class TrackFactory(LayerFactory):
    """FX-18: `{"fx": "FX-18", "camera": "main", "picture": "VA-20", "tracks": [{"points": [[x, y], ...], "start": 2.0, "until": {"say": "..."}, "kind": "trail", "colour": [200, 40, 30], "width": 5,
    "head": 8, "linger": 2, "tail": 0.35, "snap": 0.012}, ...]}`: ships (`trail`) and shots (`shot`) that move along their tracks over the chart seen through the scene's camera `main`.
    `start` and `until` are scene seconds or `say` moments; `snap` (a share of the picture width, off when left out) lays hand-read points on the printed line, and needs the `picture`
    the camera shows. Only `points`, `start` and `until` are required (VK-66).

    >>> TrackFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        snapper = RidgeSnapper(scope.pictures[need(spec, "picture", scope)]) if any("snap" in t for t in need(spec, "tracks", scope)) else None
        return TrackAnimation(scope.cameras[need(spec, "camera", scope)], [self._track(t, scope, snapper) for t in spec["tracks"]], span_of(spec, scope))

    @staticmethod
    def _track(entry: dict, scope: SceneScope, snapper) -> Track:
        points = [(float(x), float(y)) for x, y in need(entry, "points", scope)]
        if "snap" in entry:
            points = snapper.snap(points, float(entry["snap"]))
        extra = {k: float(entry[k]) for k in ("width", "head", "linger", "tail") if k in entry}
        if "colour" in entry:
            extra["colour"] = tuple(int(v) for v in entry["colour"])
        return Track(tuple(points), scope.at(need(entry, "start", scope)), scope.at(need(entry, "until", scope)), str(entry.get("kind", "trail")), **extra)


class TimelineFactory(LayerFactory):
    """FX-15: `{"fx": "FX-15", "entries": [["heading", "line"], ...], "figure": ["2,000+", "YEARS"]}` or ruler style.

    >>> TimelineFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        if spec.get("style") == "ruler" or "start_year" in spec or "ruler" in spec:
            return self._make_ruler(spec, scope)
        entries = [(str(h), str(t)) for h, t in need(spec, "entries", scope)]
        figure = tuple(spec["figure"]) if "figure" in spec else None
        return Timeline(entries, span_of(spec, scope), figure)

    @staticmethod
    def _make_ruler(spec: dict, scope: SceneScope) -> Layer:
        start_yr = float(need(spec, "start_year", scope))
        end_yr = float(need(spec, "end_year", scope))
        title = str(spec.get("title", ""))
        fig = str(spec.get("fig", spec.get("figure", "")))
        subtitle = str(spec.get("subtitle", ""))
        footer = str(spec.get("footer", ""))
        events = spec.get("events", ())
        dimensions = spec.get("dimensions", ())
        silences = spec.get("silences", ())
        scale_break = spec.get("break", spec.get("scale_break", None))
        major_step = float(spec.get("major_step", 20.0))
        minor_step = float(spec.get("minor_step", 5.0))
        y = float(spec.get("y", 0.60))
        return RulerTimeline(span_of(spec, scope), start_yr, end_yr, title=title, fig=fig,
                             subtitle=subtitle, footer=footer, events=events, dimensions=dimensions,
                             silences=silences, scale_break=scale_break, major_step=major_step,
                             minor_step=minor_step, y=y)


class SourceTagFactory(LayerFactory):
    """FX-19: `{"fx": "FX-19", "category": "record", "text": "NARA Record Group 472", "country": "HOA KỲ"}`.

    >>> SourceTagFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        cat = need(spec, "category", scope)
        text = need(spec, "text", scope)
        country = str(spec.get("country", ""))
        badge = spec.get("badge")
        y = float(spec.get("y", 0.08))
        x = float(spec["x"]) if "x" in spec else None
        size = int(spec.get("size", 36))
        return SourceTag(cat, text, span_of(spec, scope), country=country, badge=badge, y=y, x=x, size=size)


class DatelineFactory(LayerFactory):
    """FX-20: `{"fx": "FX-20", "text": "VỊNH BẮC BỘ · ĐÊM 2 THÁNG 8, 1964"}`.

    >>> DatelineFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        text = need(spec, "text", scope)
        y = float(spec.get("y", 0.12))
        x = float(spec["x"]) if "x" in spec else None
        size = int(spec.get("size", 42))
        align = str(spec.get("align", "center"))
        return Dateline(text, span_of(spec, scope), y=y, x=x, size=size, align=align)


class ObjectCaptionFactory(LayerFactory):
    """FX-22: `{"fx": "FX-22", "name": "Nam tuần đồ", "lines": ["Bảo tàng Metropolitan, New York", "Số hiệu 1979.5a–d · Ảnh từ bảo tàng"], "span": [0.3, 7.5], "top": 0.105}`: the object's name and
    the lines under it at the top left, plain text without a box (D-121).

    >>> ObjectCaptionFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        extra = {"top": float(spec["top"])} if "top" in spec else {}
        return ObjectCaption(str(need(spec, "name", scope)), span_of(spec, scope), tuple(str(x) for x in spec.get("lines", ())), **extra)


class EndCardFactory(LayerFactory):
    """FX-21: `{"fx": "FX-21", "title": "NAM TUẦN ĐỒ", "eyebrow": "HỒ SƠ BẢO TÀNG", "subtitle": "...", "fields": [["TÁC GIẢ", "Vương Huy"]], "museum": "...", "credit": "...", "promise": "...", "follow": "Follow Objects of Asia"}`.

    >>> EndCardFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        fields = [(str(a), str(b)) for a, b in spec.get("fields", ())]
        keys = {k: str(spec[k]) for k in ("eyebrow", "subtitle", "museum", "credit", "promise", "follow") if k in spec}
        extra = {"bottom": float(spec["bottom"])} if "bottom" in spec else {}
        return EndCard(str(need(spec, "title", scope)), span_of(spec, scope), fields=fields, **keys, **extra)


CARDS = (("FX-07", InfoCard), ("FX-09", QuestionCard), ("FX-10", TwoLayerCard))


def standard_layer_registry(theme: Theme | None = None, map_source: MapSource | None = None) -> Registry:
    """The layer factories of the catalogue by effect ID (FX-01 to FX-10, FX-15 to FX-21); a new effect is one more `register` call (VK-14).

    >>> standard_layer_registry().names()[:3]
    ['FX-01', 'FX-02', 'FX-03']
    """
    registry = DictRegistry()
    for fx_id, factory in (("FX-01", PushFactory), ("FX-02", PanFactory), ("FX-03", SpotlightFactory), ("FX-04", BracketFactory), ("FX-05", LoupeFactory),
                           ("FX-06", SplitFactory), ("FX-15", TimelineFactory), ("FX-16", GridFactory), ("FX-17", FootageFactory),
                           ("FX-18", TrackFactory), ("FX-19", SourceTagFactory), ("FX-20", DatelineFactory), ("FX-21", EndCardFactory), ("FX-22", ObjectCaptionFactory)):
        registry.register(fx_id, factory)
    registry.register("FX-08", lambda: JourneyFactory(map_source))
    painter = LabelCardPainter() if theme and theme.card_style == "label" else None
    for fx_id, card in CARDS:
        registry.register(fx_id, lambda card=card, painter=painter: CardFactory(card, painter=painter))
    return registry
