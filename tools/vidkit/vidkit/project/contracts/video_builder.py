"""The abstract builder of a whole video from a project, and the abstract factories of its parts."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.scene import Layer, Transition

from ..models.scene_model import BaseLayerSpec
from ..models.video_build import BuiltVideo, SceneScope
from ..models.video_project import VideoProject

__all__ = ["LayerFactory", "MomentResolver", "TransitionFactory", "VideoBuilder"]


class VideoBuilder(ABC):
    """Builds the scene, the sound cues and the timing of a video from its project.

    >>> sorted(VideoBuilder.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, project: VideoProject) -> BuiltVideo:
        """The video described by the project's scene file, the script, the subtitles and the voice; `VidkitError` naming the file and the scene on any problem."""


class MomentResolver(ABC):
    """Turns a time written in a scene file into seconds of the scene.

    >>> sorted(MomentResolver.__abstractmethods__)
    ['at']
    """

    @abstractmethod
    def at(self, scene: str, moment: object) -> float:
        """A number is seconds from the start of the scene; `"end"` is the end of the scene; `{"say": phrase, "plus": seconds}` is the moment the phrase is said
        (plus an offset). `VidkitError` naming the scene when it cannot be resolved."""


class LayerFactory(ABC):
    """Makes one kind of layer (one effect) from its entry in a scene file.

    >>> sorted(LayerFactory.__abstractmethods__)
    ['make']
    """

    @abstractmethod
    def make(self, spec: BaseLayerSpec, scope: SceneScope) -> Layer:
        """The layer; `VidkitError` naming the scene and the missing or wrong field."""


class TransitionFactory(ABC):
    """Makes one kind of transition from its entry in a scene file.

    >>> sorted(TransitionFactory.__abstractmethods__)
    ['make']
    """

    @abstractmethod
    def make(self, spec: dict, blender) -> Transition:
        """The transition."""
