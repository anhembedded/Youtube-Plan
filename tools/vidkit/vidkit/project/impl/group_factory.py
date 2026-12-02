"""GroupFactory: the `group` layer, children drawn together on one sheet (VK-142)."""
from __future__ import annotations

from dataclasses import replace

from vidkit.core import VidkitError
from vidkit.scene import GroupLayer, Layer, StandardParentRegistry

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import span_of

__all__ = ["GroupFactory"]


class GroupFactory(LayerFactory):
    """Makes a `GroupLayer` from `{"fx": "group", "layers": [...]}`; each child is built and wrapped like a layer of the scene, with its own `id` and `parent` names inside the group.

    >>> GroupFactory.make.__name__
    'make'
    """

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        from .intent_wiring import wrap_layer_ai_first
        from .layer_factories import standard_layer_registry
        from .scene_file_reader import parse_layer_spec
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        raw = spec.extra.get("layers")
        if not isinstance(raw, list) or not all(isinstance(c, dict) for c in raw):
            raise VidkitError("`group` needs `layers`, a list of layer entries", scene=scope.name, fix='write `{"fx": "group", "layers": [{"fx": "FX-01", ...}]}`')
        registry, parents, children = standard_layer_registry(), StandardParentRegistry(), []
        for i, entry in enumerate(raw):
            child = parse_layer_spec(entry)
            if child.fx == "group":
                raise VidkitError(f"a group inside a group at layers/{i}", scene=scope.name, fix="put the layers in one group, or in two groups side by side")
            layer = registry.get(child.fx)().make(child, replace(scope, source=child.source) if child.source else scope)
            children.append(wrap_layer_ai_first(layer, child, scope, parents, f"{scope.name}/group/layers/{i}"))
        return GroupLayer(span_of(spec, scope), children)
