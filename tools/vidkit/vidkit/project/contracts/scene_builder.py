"""Contract for building the visual scene graph and timings for a video project."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.audio import Cue, SceneSpan
from vidkit.scene import SequentialScene

from .video_builder import MomentResolver
from ..models.scene_model import SceneFileSpec
from ..models.video_project import VideoProject

__all__ = ["SceneGraphBuilder"]


class SceneGraphBuilder(ABC):
    """Builds the visual SequentialScene and total duration from a scene file spec.

    >>> sorted(SceneGraphBuilder.__abstractmethods__)
    ['build_scene']
    """

    @abstractmethod
    def build_scene(self, spec: SceneFileSpec, project: VideoProject, spans: dict[str, SceneSpan],
                    resolver: MomentResolver, cues: list[Cue]) -> tuple[SequentialScene, float]:
        """Builds the visual composition and calculates total duration in seconds."""
