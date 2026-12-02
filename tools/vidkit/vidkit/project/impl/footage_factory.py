"""FootageFactory: FX-17, a B-roll video clip with speed, freeze, reverse and time maps (VK-63, VK-134)."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import FootageLayer
from vidkit.scene import Layer

from ..contracts.video_builder import LayerFactory
from ..models.scene_model import FootageLayerSpec
from ..models.video_build import SceneScope
from .factory_helpers import checked_make, span_of
from .footage_remap import remapper_of
from .motion_bridge import open_motion_clip
from .scene_file_reader import parse_layer_spec

__all__ = ["FootageFactory"]


class FootageFactory(LayerFactory):
    """FX-17: B-roll video clip."""

    @checked_make
    def make(self, spec: FootageLayerSpec | dict, scope: SceneScope) -> Layer:
        if isinstance(spec, dict):
            spec = parse_layer_spec(spec)
        va = spec.clip
        if not va:
            raise VidkitError("the FX-17 entry has no `clip`", scene=scope.name, fix="add `clip` to the entry")
        if (va not in scope.clips and va not in scope.motions) or scope.fps is None or (va in scope.clips and scope.footage is None):
            raise VidkitError(f"the FX-17 entry names the clip {va}, which `clips` of the scene file does not list", scene=scope.name,
                              fix='add "clips": {"%s": "../clips/<file>.mp4"} to the scene file, relative to the images folder' % va)
        span, speed = span_of(spec, scope), spec.speed
        remap = remapper_of(spec.extra, span[1] - span[0], speed, scope.name, scope.at, span[0])
        seconds, start = (remap.max_source(span[1] - span[0]) if remap else (span[1] - span[0]) * speed), spec.from_sec
        if seconds <= 0 or start < 0:
            raise VidkitError(f"the FX-17 entry plays {seconds:g} s from {start:g} s", scene=scope.name, fix="use a `span` that ends after it starts, a `speed` above 0 and a `from` of 0 or more")
        clip = open_motion_clip(va, start, seconds, scope) if va in scope.motions else scope.footage.open(scope.clips[va], start, seconds + 1.0 / scope.fps, float(scope.fps))
        have = clip.frames / clip.fps
        if have < seconds - 1.0 / scope.fps - 1e-6:
            raise VidkitError(f"the FX-17 entry plays {seconds:.2f} s of {va} from {start:g} s but the clip has only {have:.2f} s from there", scene=scope.name,
                              fix=f"shorten the span to {have / speed:.2f} s, lower `speed` or start `from` earlier")
        extra = {}
        if spec.push is not None:
            extra["push"] = spec.push
        if spec.grain is not None:
            extra["grain"] = spec.grain
        if spec.vignette is not None:
            extra["vignette"] = spec.vignette
        if spec.fit is not None:
            extra["fit"] = spec.fit
        if spec.focus is not None:
            extra["focus"] = spec.focus
        rect = spec.rect if spec.rect is not None else (spec.box if spec.box is not None and all(0.0 <= v <= 1.0 for v in spec.box) else None)
        if rect is not None:
            extra["rect"] = rect
            extra["border"] = spec.border
        return FootageLayer(clip, scope.sampler, scope.source, span, speed=speed, fade=spec.fade, seed=spec.seed, transparent=spec.transparent, remap=remap, **extra)

