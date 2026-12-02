"""NullFactory: the `null` layer, a handle other layers follow (VK-128)."""
from __future__ import annotations

from vidkit.scene import Layer, NullLayer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import span_of

__all__ = ["NullFactory"]


class NullFactory(LayerFactory):
    """Makes a `NullLayer` for `{"fx": "null", "id": "...", "keys": [...]}`; it draws nothing.

    >>> NullFactory.make.__name__
    'make'
    """

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        from .scene_file_reader import parse_layer_spec
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        return NullLayer(span_of(spec, scope))
