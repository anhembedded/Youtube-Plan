"""The factories of the effects added for the gaps found by the preview frames (VK-81): night grade FX-26, sonar rings FX-27, cell grid FX-28."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import CellGrid, EditorialTitle, NightGrade, SonarRings
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import span_of
from .scene_file_reader import parse_layer_spec

__all__ = ["CellGridFactory", "EditorialTitleFactory", "NightGradeFactory", "SonarRingsFactory", "options_of"]


def options_of(spec: BaseLayerSpec | dict, scope: SceneScope, numbers: tuple[str, ...] = (), pairs: tuple[str, ...] = (), colours: tuple[str, ...] = ()) -> dict:
    """The keys of a scene entry as constructor arguments: `numbers` as floats, `pairs` as two floats, `colours` as three integers; a key that is not there is left out
    (so the effect's own default stands) and a wrong shape is a VidkitError that names the scene and the key.

    >>> options_of({"darken": 1}, None, numbers=("darken",))
    {'darken': 1.0}
    """
    raw = spec if isinstance(spec, dict) else spec.extra
    out: dict = {}
    for key in numbers + pairs + colours:
        if key not in raw:
            continue
        value = raw[key]
        try:
            if key in numbers:
                out[key] = float(value)
            else:
                out[key] = tuple(float(v) if key in pairs else int(v) for v in value)
                if len(out[key]) != (2 if key in pairs else 3):
                    raise ValueError(key)
        except (TypeError, ValueError) as exc:
            raise VidkitError(f"the `{key}` of the entry is {value!r}", scene=getattr(scope, "name", None), fix=f"write `{key}` as {'a number' if key in numbers else 'two numbers' if key in pairs else 'three colour values'}") from exc
    return out


class NightGradeFactory(LayerFactory):
    """FX-26: night grade over the picture drawn before it."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        return NightGrade(span_of(spec, scope), **options_of(spec, scope, numbers=("darken", "desaturate", "tint_strength", "edge"), colours=("tint",)))


class SonarRingsFactory(LayerFactory):
    """FX-27: rings spreading from a point."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        opts = options_of(spec, scope, numbers=("period", "max_radius", "peak", "width", "edge"), pairs=("center",), colours=("colour",))
        if "rings" in spec.extra:
            opts["rings"] = int(spec.extra["rings"])
        return SonarRings(span_of(spec, scope), **opts)


class CellGridFactory(LayerFactory):
    """FX-28: a grid of cells, some lit."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        raw = spec.extra
        opts = options_of(spec, scope, numbers=("step", "gap", "grow", "edge"), colours=("colour",))
        if "box" in raw:
            opts["box"] = tuple(float(v) for v in raw["box"])
        if "first" in raw:
            opts["first"] = scope.at(raw["first"])
        for key in ("total",):
            if key in raw:
                opts[key] = int(raw[key])
        if "lit" in raw:
            opts["lit"] = int(raw["lit"]) if isinstance(raw["lit"], (int, float)) else [int(v) for v in raw["lit"]]
        return CellGrid(span_of(spec, scope), **opts)


class EditorialTitleFactory(LayerFactory):
    """FX-29: full-bleed documentary opening title or literary borderless title/quote card (PRO-026)."""

    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        raw = spec.extra
        title = str(raw.get("title", ""))
        if not title:
            raise VidkitError("the FX-29 entry has no `title`", scene=scope.name, fix="add `title` to the entry")
        opts = options_of(spec, scope, numbers=("x", "y", "edge", "tracking", "sub_tracking", "rule_opacity", "drift_px"), colours=("accent", "text_colour", "background"))
        if "size" in raw:
            opts["size"] = int(raw["size"])
        for key in ("style", "mode"):
            if key in raw:
                opts[key] = str(raw[key])
        for key in ("letterbox_rules", "scrim"):
            if key in raw:
                opts[key] = bool(raw[key])
        return EditorialTitle(title, span_of(spec, scope), eyebrow=str(raw.get("eyebrow", "")),
                              subtitle=str(raw.get("subtitle", "")), **opts)
