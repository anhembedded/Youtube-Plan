"""Layer factories of the text and label effects of the museum look: source tag, dateline, object caption, mini map and end card (FX-19 to FX-23)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import CardStyle, Dateline, EndCard, MiniMap, ObjectCaption, SourceTag
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.caption_layer_specs import DatelineLayerSpec, EndCardLayerSpec, MiniMapLayerSpec, ObjectCaptionLayerSpec, SourceTagLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import lookup, span_of
from .gap_factories import options_of
from .scene_file_reader import parse_layer_spec

__all__ = ["DatelineFactory", "EndCardFactory", "MiniMapFactory", "ObjectCaptionFactory", "SourceTagFactory"]


class SourceTagFactory(LayerFactory):
    """FX-19: archive source tag."""

    def __init__(self, style: CardStyle | None = None) -> None:
        self._style = style

    def make(self, spec: SourceTagLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.category:
            raise VidkitError("the FX-19 entry has no `category`", scene=scope.name, fix="add `category` to the entry")
        if not spec.text:
            raise VidkitError("the FX-19 entry has no `text`", scene=scope.name, fix="add `text` to the entry")
        return SourceTag(spec.category, spec.text, span_of(spec, scope), country=spec.country, badge=spec.badge, y=spec.y, x=spec.x, edge=spec.edge, size=spec.size, style=self._style, panel=spec.panel)


class DatelineFactory(LayerFactory):
    """FX-20: historical dateline / location tag."""

    def __init__(self, style: CardStyle | None = None) -> None:
        self._style = style

    def make(self, spec: DatelineLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.text:
            raise VidkitError("the FX-20 entry has no `text`", scene=scope.name, fix="add `text` to the entry")
        return Dateline(spec.text, span_of(spec, scope), y=spec.y, x=spec.x, size=spec.size, align=spec.align, style=self._style)


class ObjectCaptionFactory(LayerFactory):
    """FX-22: museum object detail caption or literary chapter label (PRO-026)."""

    def make(self, spec: ObjectCaptionLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.name:
            raise VidkitError("the FX-22 entry has no `name`", scene=scope.name, fix="add `name` to the entry")
        extra = {"top": spec.top} if spec.top is not None else {}
        extra.update(options_of(spec, scope, numbers=("edge", "tracking", "rule_opacity", "scrim", "drift_px"), pairs=("at",), colours=("accent", "text_colour")))
        for key in ("align", "size", "style"):
            if spec.extra.get(key) is not None:
                extra[key] = spec.extra[key]
        return ObjectCaption(spec.name, span_of(spec, scope), spec.lines, **extra)


class MiniMapFactory(LayerFactory):
    """FX-23: geographic minimap locator."""

    def make(self, spec: MiniMapLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.picture:
            raise VidkitError("the FX-23 entry has no `picture`", scene=scope.name, fix="add `picture` to the entry")
        if not spec.camera and spec.view is None:
            raise VidkitError("the FX-23 entry has no `camera`", scene=scope.name, fix="add `camera` to the entry")
        extra = {}
        if spec.width is not None:
            extra["width"] = spec.width
        if spec.top is not None:
            extra["top"] = spec.top
        if spec.align is not None:
            extra["align"] = spec.align
        camera = lookup(scope.cameras, spec.camera, "camera", scope) if spec.camera else None
        picture = lookup(scope.pictures, spec.picture, "picture", scope)
        return MiniMap(camera, picture, span_of(spec, scope), spec.labels, view=spec.view, **extra)


class EndCardFactory(LayerFactory):
    """FX-21: closing credits / end card."""

    def make(self, spec: EndCardLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.title:
            raise VidkitError("the FX-21 entry has no `title`", scene=scope.name, fix="add `title` to the entry")
        keys = {}
        for k in ("eyebrow", "subtitle", "museum", "credit", "promise", "follow"):
            v = getattr(spec, k, "")
            if v:
                keys[k] = v
        extra = {"bottom": spec.bottom} if spec.bottom is not None else {}
        return EndCard(spec.title, span_of(spec, scope), fields=list(spec.fields), **keys, **extra)
