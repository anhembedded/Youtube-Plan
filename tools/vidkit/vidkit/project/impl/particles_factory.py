"""ParticlesFactory: the `particles` layer, a seeded field of dust, embers, snow or rain (VK-133)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import ParticleField, StandardParticlePresets, preset_from
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import BaseLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import checked_make, span_of

__all__ = ["ParticlesFactory"]


class ParticlesFactory(LayerFactory):
    """Makes a `ParticleField` from `{"fx": "particles", "preset": "snow", "count": 120, "seed": 7, "region": [0, 0, 1, 1]}`; a preset the pack defines arrives as `preset_def`.

    >>> ParticlesFactory.make.__name__
    'make'
    """

    @checked_make
    def make(self, spec: BaseLayerSpec | dict, scope: SceneScope) -> Layer:
        from .scene_file_reader import parse_layer_spec
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        e, pointer = spec.extra, f"{scope.name}/particles"
        name = str(e.get("preset", ""))
        if not name:
            raise VidkitError("the `particles` layer has no `preset`", scene=scope.name, fix="add `\"preset\": \"snow\"` (dust, embers, snow, rain, or one from `pack.particle_presets`)")
        defined = {name: preset_from(name, e["preset_def"])} if isinstance(e.get("preset_def"), dict) else {}
        preset = StandardParticlePresets(defined).get(name, pointer)
        region = tuple(float(v) for v in e.get("region", (0.0, 0.0, 1.0, 1.0)))
        return ParticleField(span_of(spec, scope), preset, int(e.get("count", preset.count)), int(e.get("seed", 0)), region)
