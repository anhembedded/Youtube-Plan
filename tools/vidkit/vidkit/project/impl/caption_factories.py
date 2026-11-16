"""Layer factories of the text and label effects of the museum look: source tag, dateline, object caption, mini map and end card (FX-19 to FX-23)."""
from __future__ import annotations

from vidkit.fx import Dateline, EndCard, MiniMap, ObjectCaption, SourceTag
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.video_build import SceneScope
from .factory_helpers import lookup, need, span_of

__all__ = ["DatelineFactory", "EndCardFactory", "MiniMapFactory", "ObjectCaptionFactory", "SourceTagFactory"]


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


class MiniMapFactory(LayerFactory):
    """FX-23: `{"fx": "FX-23", "camera": "main", "picture": "VA-01", "labels": ["THÁI SƠN", "TẾ NAM"], "span": [0.3, "end"], "width": 0.8, "top": 0.078}`: a thin copy of the whole `picture` near
    the top of the frame with a gold window that follows the scene's camera (or, with `"view": [x0, x1]` in picture pixels instead of `camera`, a fixed window); the span is the only on and off switch.

    >>> MiniMapFactory().make.__name__
    'make'
    """

    def make(self, spec: dict, scope: SceneScope) -> Layer:
        extra = {key: float(spec[key]) for key in ("width", "top") if key in spec}
        camera = lookup(scope.cameras, spec["camera"], "camera", scope) if "camera" in spec else None
        view = tuple(float(v) for v in spec["view"]) if "view" in spec else None
        if camera is None and view is None:
            need(spec, "camera", scope)
        return MiniMap(camera, lookup(scope.pictures, need(spec, "picture", scope), "picture", scope), span_of(spec, scope), spec.get("labels"), view=view, **extra)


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
