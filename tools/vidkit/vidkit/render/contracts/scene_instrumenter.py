"""The abstract scene instrumenter for profiling layers."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.scene import Scene

from ..contracts.layer_profiler import LayerProfiler
from ..contracts.stopwatch import Stopwatch

__all__ = ["SceneInstrumenter"]


class SceneInstrumenter(ABC):
    """Instruments a scene with timed layers for profiling.

    >>> sorted(SceneInstrumenter.__abstractmethods__)
    ['instrument']
    """

    @abstractmethod
    def instrument(self, scene: Scene, stopwatch: Stopwatch, profiler: LayerProfiler) -> Scene:
        """Returns a wrapped scene whose layers measure draw times."""
