"""Instruments scenes recursively with TimedLayers."""
from __future__ import annotations

from vidkit.scene import LayeredScene, Scene, SequentialScene

from ..contracts.layer_profiler import LayerProfiler
from ..contracts.scene_instrumenter import SceneInstrumenter
from ..contracts.stopwatch import Stopwatch
from .timed_layer import TimedLayer

__all__ = ["StandardSceneInstrumenter"]


class StandardSceneInstrumenter(SceneInstrumenter):
    """Wraps LayeredScene layers and SequentialScene sub-scenes with TimedLayer.

    >>> from vidkit.core import Composition
    >>> from vidkit.scene import LayeredScene
    >>> from vidkit.render import MemoryLayerProfiler, MonotonicStopwatch
    >>> s = LayeredScene("sc", Composition(4, 4, 30, 1.0), ())
    >>> inst = StandardSceneInstrumenter()
    >>> res = inst.instrument(s, MonotonicStopwatch(), MemoryLayerProfiler())
    >>> res.name
    'sc'
    """

    def instrument(self, scene: Scene, stopwatch: Stopwatch, profiler: LayerProfiler) -> Scene:
        if isinstance(scene, LayeredScene):
            timed_layers = tuple(TimedLayer(lyr, stopwatch, profiler) for lyr in scene.layers)
            return LayeredScene(scene.name, scene.composition, timed_layers)
        if isinstance(scene, SequentialScene):
            sub_scenes = [self.instrument(sc, stopwatch, profiler) for sc in getattr(scene, "_scenes", ())]
            return SequentialScene(scene.name, scene.composition, sub_scenes, scene.slots, scene.joins, getattr(scene, "_easing", None))
        return scene
