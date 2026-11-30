"""The abstract handling of the files that go with one built video: the delivery SRT and the delivery record (VK-103, VK-104)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import SubtitleTrack

from ..models.video_project import VideoProject

__all__ = ["DeliveryFiles"]


class DeliveryFiles(ABC):
    """Prepares the subtitle file of a build under a temporary name and puts it in place only when the video was made.

    >>> sorted(DeliveryFiles.__abstractmethods__)
    ['check_audio_only', 'commit', 'discard', 'open', 'prepare']
    """

    @abstractmethod
    def prepare(self, project: VideoProject, suffix: str, setup: tuple, seconds: float) -> None:
        """Read the cues, decide the plan, and remember the names and the fingerprint; `AudioError` when somebody speaks and no cue is inside the video."""

    @abstractmethod
    def check_audio_only(self, video: Path) -> None:
        """`VidkitError` when `video` cannot take a new sound and track as it is; writes nothing."""

    @abstractmethod
    def open(self) -> SubtitleTrack | None:
        """Write the temporary subtitle file and return the track to mux (`None` without speech)."""

    @abstractmethod
    def discard(self) -> None:
        """Remove the temporary subtitle file, if one is left."""

    @abstractmethod
    def commit(self) -> SubtitleTrack | None:
        """Put the subtitle file in place, remove the stale ones and keep the record."""
