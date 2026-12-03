"""GroupFactory: the `group` layer, children drawn together on one sheet (VK-142)."""
from __future__ import annotations

import difflib
from dataclasses import replace

from vidkit.core import VidkitError
from vidkit.scene import GroupLayer, Layer, StandardParentRegistry

from ..contracts.video_builder import LayerFactory
from ..models.scene_keys import COMMON_LAYER_KEYS, FX_KEYS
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
        where = f"{scope.name}/group"
        if not isinstance(raw, list) or not raw or not all(isinstance(c, dict) for c in raw):
            raise VidkitError("`group` needs `layers`, a non-empty list of layer entries", scene=scope.name, pointer=where, fix='write `{"fx": "group", "layers": [{"fx": "FX-01", ...}]}`')
        registry, parents, children = standard_layer_registry(), StandardParentRegistry(), []
        for i, entry in enumerate(raw):
            at = f"{where}/layers/{i}"
            child = parse_layer_spec(entry)
            self._check_child(child, entry, scope, at, registry)
            origin = scope.origin
            child_origin = (origin[0], origin[1] + f"/layers/{i}" if origin[2] else origin[1], origin[2]) if origin else None
            child_scope = replace(scope, source=child.source or scope.source, origin=child_origin)
            layer = registry.get(child.fx)().make(child, child_scope)
            children.append(wrap_layer_ai_first(layer, child, scope, parents, at, in_group=True))
        return GroupLayer(span_of(spec, scope), children)

    @staticmethod
    def _check_child(child: BaseLayerSpec, entry: dict, scope: SceneScope, at: str, registry) -> None:
        """A child must be a known layer that is not a group, and every key it writes must be one that layer reads."""
        if child.fx == "group":
            raise VidkitError("a group inside a group", scene=scope.name, pointer=at, fix="put the layers in one group, or in two groups side by side")
        try:
            registry.get(child.fx)
        except Exception as e:
            raise VidkitError(f"unknown layer `fx: {child.fx}` in a group", scene=scope.name, pointer=at, fix="use an `fx` from `video-describe`") from e
        allowed = {k.name for k in COMMON_LAYER_KEYS} | {k.name for k in dict(FX_KEYS).get(child.fx, ())}
        for key in entry:
            if key not in allowed:
                near = difflib.get_close_matches(key, allowed, n=1, cutoff=0.6)
                raise VidkitError(f"key {key!r} is not read by `fx: {child.fx}`", scene=scope.name, pointer=f"{at}/{key}", fix=f"did you mean {near[0]!r}?" if near else f"allowed keys: {', '.join(sorted(allowed))}")
