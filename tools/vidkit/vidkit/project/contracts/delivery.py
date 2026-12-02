"""The abstract policy that decides how a video delivers its subtitles (VK-104, D-186)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.core import DeliveryPlan

from ..models.video_project import VideoProject

__all__ = ["DeliveryPolicy"]


class DeliveryPolicy(ABC):
    """Decides from a project how its speech is delivered and what the delivery subtitle file is called.

    >>> sorted(DeliveryPolicy.__abstractmethods__)
    ['plan', 'srt_name']
    """

    @abstractmethod
    def plan(self, project: VideoProject) -> DeliveryPlan:
        """The plan of the project; `VidkitError` naming how to fix it for a square frame, or a language with no subtitle code when there is speech."""

    @abstractmethod
    def srt_name(self, name: str, suffix: str, plan: DeliveryPlan) -> str:
        """The file name of the delivery SRT of a build of project `name` whose outputs carry `suffix`."""
