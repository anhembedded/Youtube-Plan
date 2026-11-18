"""render: turns scenes into frames and files (SAD section 4)."""
from .contracts.benchmark_runner import BenchmarkRunner
from .contracts.encoder import Encoder
from .contracts.layer_profiler import LayerProfiler
from .contracts.scene_instrumenter import SceneInstrumenter
from .contracts.scene_renderer import SceneRenderer
from .contracts.stopwatch import Stopwatch
from .impl.frame_scene_renderer import FrameSceneRenderer
from .impl.memory_layer_profiler import MemoryLayerProfiler
from .impl.monotonic_stopwatch import MonotonicStopwatch
from .impl.parallel_scene_renderer import ParallelSceneRenderer
from .impl.standard_benchmark_runner import StandardBenchmarkRunner
from .impl.standard_scene_instrumenter import StandardSceneInstrumenter
from .impl.timed_layer import TimedLayer
from .models.errors import RenderError

__all__ = [
    "BenchmarkRunner",
    "Encoder",
    "FrameSceneRenderer",
    "LayerProfiler",
    "MemoryLayerProfiler",
    "MonotonicStopwatch",
    "ParallelSceneRenderer",
    "RenderError",
    "SceneInstrumenter",
    "SceneRenderer",
    "StandardBenchmarkRunner",
    "StandardSceneInstrumenter",
    "Stopwatch",
    "TimedLayer",
]
