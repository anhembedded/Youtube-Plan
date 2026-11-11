"""render: turns scenes into frames and files (SAD section 4)."""
from .contracts.encoder import Encoder
from .contracts.scene_renderer import SceneRenderer
from .impl.frame_scene_renderer import FrameSceneRenderer

__all__ = ["Encoder", "FrameSceneRenderer", "SceneRenderer"]
