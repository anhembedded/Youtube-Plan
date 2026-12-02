"""The factories that make the layers of a scene from its file: one class per effect."""
from __future__ import annotations

import dataclasses
from typing import Any

from vidkit.core import DictRegistry, MapSource, Registry, Theme, VidkitError
from vidkit.fx import (ArtilleryFlash, BareCardPainter, CardPainter, DarkMapStyle, DetailGrid, DocumentHighlight, EditorialCardPainter, FootageLayer, GridCell, HighlightMark, Timeline, ImageLayer, InfoCard, LabelCardPainter, LabelCardStyle, Loupe, MapJourney, MapPlate, MapStyle, MicroPush, PanelCardPainter, PanelCardStyle, PanTiltReveal, PaperMapStyle, QuestionCard, RidgeSnapper, RulerTimeline, ScaleBracket, SplitCompare, Spotlight, Track, TrackAnimation, TwoLayerCard)
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import (BaseLayerSpec, BracketLayerSpec, CardLayerSpec, FootageLayerSpec, GridLayerSpec, JourneyLayerSpec, LoupeLayerSpec,
                                  PanLayerSpec, PushLayerSpec, SplitLayerSpec, SpotlightLayerSpec, TimelineLayerSpec, TrackLayerSpec)
from ..models.war_layer_specs import ArtilleryFlashLayerSpec, DocumentHighlightLayerSpec
from ..models.video_build import SceneScope
from .card_factory import CardFactory
from .caption_factories import DatelineFactory, EndCardFactory, MiniMapFactory, ObjectCaptionFactory, SourceTagFactory
from .entry_source_lines import paired_sources
from .gap_factories import CellGridFactory, EditorialTitleFactory, NightGradeFactory, SonarRingsFactory, options_of
from .plate_options import map_style_named, plate_options
from .factory_helpers import box_of, highlight_mark, lookup, need, span_of, subjects_of, two_of
from .motion_bridge import open_motion_clip
from .null_factory import NullFactory
from .adjust_factory import AdjustFactory
from .effect_factory import EffectFactory
from .particles_factory import ParticlesFactory
from .scene_file_reader import parse_layer_spec

__all__ = ["ArtilleryFlashFactory", "BracketFactory", "CardFactory", "DatelineFactory", "DocumentHighlightFactory", "EndCardFactory", "FootageFactory", "GridFactory", "JourneyFactory", "LoupeFactory", "MiniMapFactory", "ObjectCaptionFactory", "PanFactory", "PushFactory", "SpotlightFactory", "SplitFactory", "SourceTagFactory", "TimelineFactory", "TrackFactory", "standard_layer_registry"]


class PushFactory(LayerFactory):
    """FX-01: slow push zoom on a picture."""

    def make(self, spec: PushLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.picture:
            raise VidkitError("the FX-01 entry has no `picture`", scene=scope.name, fix="add `picture` to the entry")
        picture = lookup(scope.pictures, spec.picture, "picture", scope)
        if spec.backdrop is not None:
            picture = dataclasses.replace(picture, backdrop=spec.backdrop)
        return ImageLayer(picture, span_of(spec, scope), scope.source, MicroPush(spec.dz, max_zoom=spec.max_zoom),
                          scope.sampler, transparent=bool(spec.extra.get("transparent", False)), subjects=subjects_of(scope, spec.picture))


class PanFactory(LayerFactory):
    """FX-02: picture seen through a camera."""

    def make(self, spec: PanLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.camera:
            raise VidkitError("the FX-02 entry has no `camera`", scene=scope.name, fix="add `camera` to the entry")
        if not spec.picture:
            raise VidkitError("the FX-02 entry has no `picture`", scene=scope.name, fix="add `picture` to the entry")
        camera = lookup(scope.cameras, spec.camera, "camera", scope)
        picture = lookup(scope.pictures, spec.picture, "picture", scope)
        if spec.backdrop is not None:
            picture = dataclasses.replace(picture, backdrop=spec.backdrop)
        return PanTiltReveal(picture, camera, scope.sampler, scope.source, span_of(spec, scope),
                             transparent=bool(spec.extra.get("transparent", False)), subjects=subjects_of(scope, spec.picture))


class SpotlightFactory(LayerFactory):
    """FX-03: dim outside a highlighted box."""

    def make(self, spec: SpotlightLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.camera:
            raise VidkitError("the FX-03 entry has no `camera`", scene=scope.name, fix="add `camera` to the entry")
        camera = lookup(scope.cameras, spec.camera, "camera", scope)
        return Spotlight(camera, box_of(spec, scope), span_of(spec, scope), dim=spec.dim)


class BracketFactory(LayerFactory):
    """FX-04: dimension bracket with measurement text."""

    def make(self, spec: BracketLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.camera:
            raise VidkitError("the FX-04 entry has no `camera`", scene=scope.name, fix="add `camera` to the entry")
        if not spec.label:
            raise VidkitError("the FX-04 entry has no `label`", scene=scope.name, fix="add `label` to the entry")
        camera = lookup(scope.cameras, spec.camera, "camera", scope)
        return ScaleBracket(camera, box_of(spec, scope), spec.label, span_of(spec, scope), horizontal=spec.horizontal)


class LoupeFactory(LayerFactory):
    """FX-05: circular loupe zoom on a region of a picture, or of what the frame shows when the entry has no `picture` (VK-81)."""

    def make(self, spec: LoupeLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        extra = options_of(spec, scope, numbers=("size", "zoom_in", "edge", "room"), pairs=("anchor",))
        if not spec.picture and not spec.camera:
            if "to_box" in spec.extra:
                extra["to_box"] = box_of(spec.extra, scope, "to_box")
            return Loupe(None, None, None, box_of(spec, scope), span_of(spec, scope), **extra)
        if not spec.picture:
            raise VidkitError("the FX-05 entry has no `picture`", scene=scope.name, fix="add `picture` to the entry")
        if not spec.camera:
            raise VidkitError("the FX-05 entry has no `camera`", scene=scope.name, fix="add `camera` to the entry")
        picture = lookup(scope.pictures, spec.picture, "picture", scope)
        camera = lookup(scope.cameras, spec.camera, "camera", scope)
        return Loupe(picture, camera, scope.sampler, box_of(spec, scope), span_of(spec, scope), **extra)


class SplitFactory(LayerFactory):
    """FX-06: split compare between two pictures."""

    def make(self, spec: SplitLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if len(spec.pictures) != 2:
            raise VidkitError(f"the FX-06 entry needs exactly two `pictures`, got {spec.pictures!r}", scene=scope.name, fix="write two `pictures`, the one above and the one below")
        a, b = spec.pictures[0], spec.pictures[1]
        pic_a = lookup(scope.pictures, a, "picture", scope)
        pic_b = lookup(scope.pictures, b, "picture", scope)
        if not spec.boxes or len(spec.boxes) != 2:
            raise VidkitError("the FX-06 entry has no `boxes`", scene=scope.name, fix="add `boxes` to the entry")
        fa, fb = spec.boxes[0], spec.boxes[1]
        extra = {}
        if spec.real_widths is not None:
            extra["real_widths"] = spec.real_widths
        if spec.labels is not None:
            extra["labels"] = spec.labels
        if spec.reveal_under:
            extra["reveal_under"] = spec.reveal_under
        extra["slide"] = spec.slide
        extra["layout"] = spec.layout
        extra["sources"] = paired_sources(spec, scope)
        extra["marks"] = [(self._mark_half(m, scope), highlight_mark(m, scope)) for m in spec.marks]
        extra["push"] = spec.push
        extra["margin"] = spec.margin
        if spec.label_gap is not None:
            extra["label_gap"] = spec.label_gap
        if spec.fade_out is not None:
            extra["fade_out"] = spec.fade_out
        return SplitCompare(pic_a, pic_b, fa, fb, scope.sampler, scope.source, span_of(spec, scope), **extra)


    @staticmethod
    def _mark_half(entry, scope: SceneScope) -> int:
        """Which picture a mark is on: `on` 0 (the first) or 1 (the second)."""
        on = entry.get("on") if isinstance(entry, dict) else getattr(entry, "on", None)
        if on not in (0, 1):
            raise VidkitError(f"an FX-06 mark has `on` {on!r}", scene=scope.name, fix='add `"on": 0` for the first picture or `"on": 1` for the second to the mark')
        return on


class JourneyFactory(LayerFactory):
    """FX-08: map journey route animation."""

    def __init__(self, map_source: MapSource | None = None, style: MapStyle | None = None) -> None:
        self._map_source = map_source
        self._style = style

    def make(self, spec: JourneyLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if spec.style == "plate" or spec.window is not None:
            return self._make_plate(spec, scope)
        if not spec.points:
            raise VidkitError("the FX-08 entry has no `points`", scene=scope.name, fix="add `points` to the entry")
        if not spec.camera:
            raise VidkitError("the FX-08 entry has no `camera`", scene=scope.name, fix="add `camera` to the entry")
        camera = lookup(scope.cameras, spec.camera, "camera", scope)
        return MapJourney(camera, list(spec.points), span_of(spec, scope), draw_seconds=spec.draw_seconds)

    def _make_plate(self, spec: JourneyLayerSpec, scope: SceneScope) -> Layer:
        if spec.window is None:
            raise VidkitError("the FX-08 plate entry has no `window`", scene=scope.name, fix="add `window` to the entry")
        route = spec.routes if spec.routes else spec.points
        return MapPlate(span_of(spec, scope), spec.window, map_source=self._map_source, places=spec.places, route=route,
                        rivers=spec.rivers, border_policy=spec.border_policy, fig=spec.fig, title=spec.title,
                        subtitle=spec.subtitle, footer=spec.footer, source=spec.source_name, map_box=spec.map_box, route_label=spec.route_label,
                        push=spec.push, zoom_from=spec.zoom_from, route_span=spec.route_span, relief=spec.relief,
                        **plate_options(spec, scope, self._style))


class GridFactory(LayerFactory):
    """FX-16: multi-cell detail grid."""

    def make(self, spec: GridLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if len(spec.pictures) != 2:
            raise VidkitError(f"the FX-16 entry needs exactly two `pictures`, got {spec.pictures!r}", scene=scope.name, fix="write two `pictures`, the one above and the one below")
        pic_a = lookup(scope.pictures, spec.pictures[0], "picture", scope)
        pic_b = lookup(scope.pictures, spec.pictures[1], "picture", scope)
        if not spec.cells:
            raise VidkitError("the FX-16 entry has no `cells`", scene=scope.name, fix="add `cells` to the entry")
        cells = [self._cell(c, scope) for c in spec.cells]
        extra = {}
        if spec.split is not None:
            extra["split"] = spec.split
        if spec.slide is not None:
            extra["slide"] = spec.slide
        if spec.push is not None:
            extra["push"] = spec.push
        if spec.margin is not None:
            extra["margin"] = spec.margin
        if spec.since is not None:
            extra["since"] = scope.at(spec.since)
        if spec.columns is not None:
            extra["columns"] = spec.columns
        return DetailGrid(pic_a, spec.focus, pic_b, cells, scope.sampler, scope.source, span_of(spec, scope), **extra)

    @staticmethod
    def _cell(c: Any, scope: SceneScope) -> GridCell:
        if isinstance(c, dict):
            box = box_of(c, scope)
            label = str(need(c, "label", scope))
            at = scope.at(need(c, "at", scope))
            margin = float(c["margin"]) if "margin" in c else None
            return GridCell(box, label, at, margin)
        box = (float(c.box[0]), float(c.box[1]), float(c.box[2]), float(c.box[3]))
        label = str(c.label)
        at = scope.at(c.at)
        return GridCell(box, label, at, c.margin)


class FootageFactory(LayerFactory):
    """FX-17: B-roll video clip."""

    def make(self, spec: FootageLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        va = spec.clip
        if not va:
            raise VidkitError("the FX-17 entry has no `clip`", scene=scope.name, fix="add `clip` to the entry")
        if (va not in scope.clips and va not in scope.motions) or scope.fps is None or (va in scope.clips and scope.footage is None):
            raise VidkitError(f"the FX-17 entry names the clip {va}, which `clips` of the scene file does not list", scene=scope.name,
                              fix='add "clips": {"%s": "../clips/<file>.mp4"} to the scene file, relative to the images folder' % va)
        span, speed = span_of(spec, scope), spec.speed
        seconds, start = (span[1] - span[0]) * speed, spec.from_sec
        if seconds <= 0 or start < 0:
            raise VidkitError(f"the FX-17 entry plays {seconds:g} s from {start:g} s", scene=scope.name, fix="use a `span` that ends after it starts, a `speed` above 0 and a `from` of 0 or more")
        clip = open_motion_clip(va, start, seconds, scope) if va in scope.motions else scope.footage.open(scope.clips[va], start, seconds + 1.0 / scope.fps, float(scope.fps))
        have = clip.frames / clip.fps
        if have < seconds - 1.0 / scope.fps - 1e-6:
            raise VidkitError(f"the FX-17 entry plays {seconds:.2f} s of {va} from {start:g} s but the clip has only {have:.2f} s from there", scene=scope.name,
                              fix=f"shorten the span to {have / speed:.2f} s, lower `speed` or start `from` earlier")
        extra = {}
        if spec.push is not None:
            extra["push"] = spec.push
        if spec.grain is not None:
            extra["grain"] = spec.grain
        if spec.vignette is not None:
            extra["vignette"] = spec.vignette
        if spec.fit is not None:
            extra["fit"] = spec.fit
        if spec.focus is not None:
            extra["focus"] = spec.focus
        rect = spec.rect if spec.rect is not None else (spec.box if spec.box is not None and all(0.0 <= v <= 1.0 for v in spec.box) else None)
        if rect is not None:
            extra["rect"] = rect
            extra["border"] = spec.border
        return FootageLayer(clip, scope.sampler, scope.source, span, speed=speed, fade=spec.fade, seed=spec.seed, transparent=spec.transparent, **extra)


class TrackFactory(LayerFactory):
    """FX-18: animated tracks and trails."""

    def make(self, spec: TrackLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.camera:
            raise VidkitError("the FX-18 entry has no `camera`", scene=scope.name, fix="add `camera` to the entry")
        if not spec.tracks:
            raise VidkitError("the FX-18 entry has no `tracks`", scene=scope.name, fix="add `tracks` to the entry")
        has_snap = any((t.get("snap") if isinstance(t, dict) else getattr(t, "snap", None)) is not None for t in spec.tracks)
        snapper = None
        if has_snap:
            if not spec.picture:
                raise VidkitError("the FX-18 entry has no `picture`", scene=scope.name, fix="add `picture` to the entry")
            snapper = RidgeSnapper(lookup(scope.pictures, spec.picture, "picture", scope))
        camera = lookup(scope.cameras, spec.camera, "camera", scope)
        return TrackAnimation(camera, [self._track(t, scope, snapper) for t in spec.tracks], span_of(spec, scope))

    @staticmethod
    def _track(entry: Any, scope: SceneScope, snapper) -> Track:
        if isinstance(entry, dict):
            points = [(float(x), float(y)) for x, y in need(entry, "points", scope)]
            if "snap" in entry and snapper is not None:
                points = snapper.snap(points, float(entry["snap"]))
            extra = {k: float(entry[k]) for k in ("width", "head", "linger", "tail") if k in entry}
            if "colour" in entry:
                extra["colour"] = tuple(int(v) for v in entry["colour"])
            return Track(tuple(points), scope.at(need(entry, "start", scope)), scope.at(need(entry, "until", scope)), str(entry.get("kind", "trail")), **extra)
        points = list(entry.points)
        if getattr(entry, "snap", None) is not None and snapper is not None:
            points = snapper.snap(points, float(entry.snap))
        extra = {}
        for k in ("width", "head", "linger", "tail"):
            v = getattr(entry, k, None)
            if v is not None:
                extra[k] = float(v)
        if getattr(entry, "colour", None) is not None:
            extra["colour"] = tuple(int(v) for v in entry.colour)
        return Track(tuple(points), scope.at(entry.start), scope.at(entry.until), str(getattr(entry, "kind", "trail")), **extra)


class TimelineFactory(LayerFactory):
    """FX-15: visual timeline or ruler timeline."""

    def make(self, spec: TimelineLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if spec.style == "ruler" or spec.start_year is not None:
            if "cursor" in spec.extra or "orientation" in spec.extra:
                raise VidkitError("FX-15 ruler timelines do not support cursor or orientation", scene=scope.name,
                                  fix="use entries with orientation: horizontal for a moving horizontal cursor")
            return self._make_ruler(spec, scope)
        if not spec.entries:
            raise VidkitError("the FX-15 entry has no `entries`", scene=scope.name, fix="add `entries` to the entry")
        entries = [(str(h), str(t)) for h, t in spec.entries]
        extra = {}
        if "cursor" in spec.extra:
            cursor = spec.extra["cursor"]
            if not isinstance(cursor, (tuple, list)) or len(cursor) != 2:
                raise VidkitError("FX-15 cursor needs two moments", scene=scope.name, fix="use [start, end]")
            extra["cursor"] = tuple(scope.at(v) for v in cursor)
        return Timeline(entries, span_of(spec, scope), spec.figure, orientation=spec.extra.get("orientation", "vertical"), **extra)

    @staticmethod
    def _make_ruler(spec: TimelineLayerSpec, scope: SceneScope) -> Layer:
        if spec.start_year is None:
            raise VidkitError("the FX-15 entry has no `start_year`", scene=scope.name, fix="add `start_year` to the entry")
        if spec.end_year is None:
            raise VidkitError("the FX-15 entry has no `end_year`", scene=scope.name, fix="add `end_year` to the entry")
        return RulerTimeline(span_of(spec, scope), spec.start_year, spec.end_year, title=spec.title, fig=spec.fig,
                             subtitle=spec.subtitle, footer=spec.footer, events=spec.events, dimensions=spec.dimensions,
                             silences=spec.silences, scale_break=spec.scale_break, major_step=spec.major_step,
                             minor_step=spec.minor_step, y=spec.y)


class DocumentHighlightFactory(LayerFactory):
    """FX-24: timed underline, highlight, and box annotations on documents."""
    def make(self, spec: DocumentHighlightLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.marks:
            raise VidkitError("the FX-24 entry has no `marks`", scene=scope.name, fix="add `marks` to the entry")
        return DocumentHighlight(lookup(scope.cameras, spec.camera, "camera", scope) if spec.camera else None, [highlight_mark(m, scope) for m in spec.marks],
                                 span_of(spec, scope), dim=spec.dim, edge=spec.edge)


class ArtilleryFlashFactory(LayerFactory):
    """FX-25: timed muzzle/horizon flash bursts."""
    def make(self, spec: ArtilleryFlashLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.bursts:
            raise VidkitError("the FX-25 entry has no `bursts`", scene=scope.name, fix="add `bursts` to the entry")
        return ArtilleryFlash([scope.at(b) for b in spec.bursts], span_of(spec, scope), peak=spec.peak, decay=spec.decay,
                              center=spec.center, colour=spec.colour, edge=spec.edge, **self._horizon(spec, scope))

    @staticmethod
    def _horizon(spec: ArtilleryFlashLayerSpec, scope: SceneScope) -> dict:
        """The keys of flashes on a horizon (`horizon`, `spots`, `salvo`, `size`, `label`), only those the entry has."""
        out = options_of(spec, scope, numbers=("horizon", "size"))
        if "spots" in spec.extra:
            out["spots"] = [float(x) for x in spec.extra["spots"]]
        if "salvo" in spec.extra:
            out["salvo"] = int(spec.extra["salvo"])
        if "label" in spec.extra:
            out["label"] = spec.extra["label"]
        return out


CARDS = (("FX-07", InfoCard), ("FX-09", QuestionCard), ("FX-10", TwoLayerCard))


def standard_layer_registry(theme: Theme | None = None, map_source: MapSource | None = None) -> Registry:
    """The layer factories of the catalogue by effect ID (FX-01 to FX-10, FX-15 to FX-25)."""
    registry = DictRegistry()
    for fx_id, factory in (("FX-01", PushFactory), ("FX-02", PanFactory), ("FX-03", SpotlightFactory), ("FX-04", BracketFactory), ("FX-05", LoupeFactory),
                           ("FX-06", SplitFactory), ("FX-15", TimelineFactory), ("FX-16", GridFactory), ("FX-17", FootageFactory),
                           ("FX-18", TrackFactory), ("FX-21", EndCardFactory), ("FX-22", ObjectCaptionFactory), ("FX-23", MiniMapFactory),
                           ("FX-24", DocumentHighlightFactory), ("FX-25", ArtilleryFlashFactory), ("FX-26", NightGradeFactory), ("FX-27", SonarRingsFactory),
                           ("FX-28", CellGridFactory), ("FX-29", EditorialTitleFactory)):
        registry.register(fx_id, factory)
    map_style = map_style_named(theme.map_style if theme is not None else "paper")
    registry.register("FX-08", lambda ms=map_style: JourneyFactory(map_source, style=ms))
    style_name = theme.card_style if theme is not None else "panel"
    painter = EditorialCardPainter() if style_name == "editorial" else LabelCardPainter() if style_name == "label" else PanelCardPainter()
    card_style = LabelCardStyle() if style_name == "label" else PanelCardStyle()
    registry.register("null", NullFactory)
    registry.register("adjust", AdjustFactory)
    registry.register("effect", EffectFactory)
    registry.register("particles", ParticlesFactory)
    registry.register("FX-19", lambda s=card_style: SourceTagFactory(style=s))
    registry.register("FX-20", lambda s=card_style: DatelineFactory(style=s))
    for fx_id, card in CARDS:
        registry.register(fx_id, lambda card=card, painter=painter: CardFactory(card, painter=painter))
    return registry
