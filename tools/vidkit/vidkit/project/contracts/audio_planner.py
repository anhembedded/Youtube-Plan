"""Contract for planning sound cues and loudness for a video project."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.audio import SceneSpan
from vidkit.core import Loudness, SoundCue

from .video_builder import MomentResolver
from ..models.scene_model import SceneFileSpec
from ..models.video_project import VideoProject

__all__ = ["AudioPlanner"]


class AudioPlanner(ABC):
    """Plans sound cues and track loudness from a scene file spec and project.

    >>> sorted(AudioPlanner.__abstractmethods__)
    ['plan_loudness', 'plan_sounds']
    """

    @abstractmethod
    def plan_sounds(self, spec: SceneFileSpec, project: VideoProject, spans: dict[str, SceneSpan],
                    resolver: MomentResolver, file: str) -> tuple[SoundCue, ...]:
        """Plans all sound cues (voice, music bed, scene music, SFX) in timeline seconds."""

    @abstractmethod
    def plan_loudness(self, spec: SceneFileSpec) -> Loudness | None:
        """Determines target loudness from the scene file or niche defaults."""
