"""EffectFactory: the `effect` layer, named light and texture effects over what is below (VK-132)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import EffectLayer, EffectSpec, StandardLightEffects
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import checked_make, span_of

__all__ = ["EffectFactory", "effect_spec_of"]


def effect_spec_of(entry, pointer: str) -> EffectSpec:
    """An `EffectSpec` from `"vignette"` or `{"name": "glow", "radius": 10}`; anything else names the fix.

    >>> effect_spec_of({"name": "glow", "radius": 10}, "p").values
    (('radius', 10.0),)
    """
    if isinstance(entry, str):
        return EffectSpec(entry)
    if not isinstance(entry, dict) or "name" not in entry:
        raise VidkitError(f"an effect at {pointer} is not a name or an object with `name`", fix='write "vignette" or {"name": "glow", "radius": 10}')
    return EffectSpec(str(entry["name"]), tuple(sorted((str(k), _number(k, v, pointer)) for k, v in entry.items() if k != "name")))


def _number(key: str, value, pointer: str) -> float:
    """A number of an effect; `"precision": "float"` is written for 1 and `"8bit"` for 0 (VK-137)."""
    if key == "precision" and value in ("float", "8bit"):
        return 1.0 if value == "float" else 0.0
    try:
        return float(value)
    except (TypeError, ValueError) as e:
        raise VidkitError(f"effect number `{key}` {value!r} at {pointer} is not a number", fix=f"write `{key}` as a number" + (' or "float"' if key == "precision" else "")) from e


class EffectFactory(LayerFactory):
    """Makes an `EffectLayer` from `{"fx": "effect", "effects": ["film-grain", {"name": "glow"}], "strength": 1.0}`.

    >>> EffectFactory.make.__name__
    'make'
    """

    @checked_make
    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        from .scene_file_reader import parse_layer_spec
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        raw = spec.extra.get("effects")
        if not isinstance(raw, list) or not raw:
            raise VidkitError("the `effect` layer has no `effects` list", scene=scope.name, fix='add `"effects": ["vignette", {"name": "glow", "radius": 10}]`')
        catalogue = StandardLightEffects()
        built = [catalogue.make(effect_spec_of(e, f"{scope.name}/effects/{i}"), f"{scope.name}/effects/{i}") for i, e in enumerate(raw)]
        strength = float(spec.extra.get("strength", 1.0))
        if not 0.0 <= strength <= 1.0:
            raise VidkitError(f"`strength` {strength:g} of the `effect` layer is outside 0..1", scene=scope.name, fix="write `strength` between 0 and 1")
        return EffectLayer(span_of(spec, scope), built, strength)
