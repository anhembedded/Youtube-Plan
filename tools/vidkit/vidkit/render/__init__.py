"""render: turns scenes into frames and files (SAD section 4)."""
from .contracts.encoder import Encoder
from .contracts.scene_renderer import SceneRenderer
from .contracts.stopwatch import Stopwatch
from .impl.frame_scene_renderer import FrameSceneRenderer
from .impl.monotonic_stopwatch import MonotonicStopwatch
from .impl.parallel_scene_renderer import ParallelSceneRenderer
from .models.errors import RenderError

__all__ = ["Encoder", "FrameSceneRenderer", "MonotonicStopwatch", "ParallelSceneRenderer", "RenderError", "SceneRenderer", "Stopwatch"]
