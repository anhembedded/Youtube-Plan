"""The factory of the text cards FX-07, FX-09 and FX-10."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import CardPainter
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import CardLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import card_emphasis, card_line, span_of
from .scene_file_reader import parse_layer_spec

__all__ = ["CardFactory"]


class CardFactory(LayerFactory):
    """FX-07, FX-09, FX-10: graphical text cards."""

    def __init__(self, card: type, painter: CardPainter | None = None) -> None:
        self._card, self._painter = card, painter

    def make(self, spec: CardLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        if not spec.lines:
            raise VidkitError(f"the {spec.fx} entry has no `lines`", scene=scope.name, fix="add `lines` to the entry")
        kwargs = {}
        if spec.y is not None:
            kwargs["y"] = spec.y
        if spec.size is not None:
            kwargs["size"] = spec.size
        if self._painter is not None:
            kwargs["painter"] = self._painter
        if spec.extra.get("column") is not None:
            kwargs["column"] = spec.extra["column"]
        if spec.opacity is not None:
            kwargs["opacity"] = self._opacity(spec.opacity, scope)
        if "panel" in spec.extra:
            if not isinstance(spec.extra["panel"], bool):
                raise VidkitError(f"the card `panel` must be true or false, got {spec.extra['panel']!r}", scene=scope.name, fix="write panel: false for text with no panel")
            kwargs["panel"] = spec.extra["panel"]
        elif self._painter is not None and type(self._painter).__name__ == "BareCardPainter":
            kwargs["panel"] = False
        if spec.emphasis:
            kwargs["emphasis"] = [self._emphasis(x, scope) for x in spec.emphasis]
        try:
            return self._card([card_line(x, scope) for x in spec.lines], span_of(spec, scope), **kwargs)
        except VidkitError as exc:
            if exc.scene:
                raise
            raise VidkitError(exc.message, file=exc.file, scene=scope.name, second=exc.second, fix=exc.fix) from exc


    @staticmethod
    def _opacity(value, scope: SceneScope) -> float:
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0.0 <= value <= 1.0:
            raise VidkitError(f"the card `opacity` must be a number from 0 to 1, got {value!r}", scene=scope.name, fix="write an opacity between 0 and 1")
        return float(value)

    @staticmethod
    def _emphasis(item, scope: SceneScope):
        try:
            return card_emphasis(item, scope)
        except VidkitError as exc:
            raise VidkitError(exc.message, file=exc.file, scene=exc.scene or scope.name, second=exc.second, fix=exc.fix) from exc
