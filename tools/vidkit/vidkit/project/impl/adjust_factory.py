"""AdjustFactory: the `adjust` layer, a grade or blur over everything below it (VK-129)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.scene import AdjustSpec, AdjustmentLayer, Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import checked_make, span_of

__all__ = ["AdjustFactory"]


class AdjustFactory(LayerFactory):
    """Makes an `AdjustmentLayer` from `{"fx": "adjust", "brightness": 0.8, ...}`; a `look` name was already replaced by its numbers from the pack.

    >>> AdjustFactory.make.__name__
    'make'
    """

    @checked_make
    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        from .scene_file_reader import parse_layer_spec
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        extra = spec.extra
        if "look" in extra:
            raise VidkitError(f"`look: {extra['look']}` was not found in `pack.looks`", scene=scope.name, fix="define the look under `looks` in the niche `pack.json` or write the numbers inline")
        values = {}
        for key in ("brightness", "contrast", "saturation", "blur", "tint_amount", "strength"):
            if key in extra:
                values[key] = float(extra[key])
        tint = tuple(int(c) for c in extra.get("tint", (0, 0, 0)))
        return AdjustmentLayer(span_of(spec, scope), AdjustSpec(tint=tint, **values))
