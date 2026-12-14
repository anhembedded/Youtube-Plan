"""Port: everything about a timeline that is known before a picture is drawn (VK-165, VK-168, VK-169)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.timeline import EditIssue, EditTimeline, PlacedClip

from ..models.video_project import VideoProject

__all__ = ["TimelineAnalyst"]


class TimelineAnalyst(ABC):
    """Reads the timeline of a project, measures what it names, places every clip on the video and checks the rules.

    >>> sorted(TimelineAnalyst.__abstractmethods__)
    ['analyse']
    """

    @abstractmethod
    def analyse(self, project: VideoProject) -> tuple[EditTimeline, dict[str, float], dict[str, tuple[int, int]], tuple[PlacedClip, ...], tuple[EditIssue, ...]]:
        """`(timeline, lengths, picture sizes, placed clips, issues)`: `lengths` are the seconds of each clip's file by clip id, the sizes the pixels of each picture after its tone. A broken
        rule is an issue, not an exception, so all of them are listed; `placed` is empty when the clips cannot be placed. `VidkitError` when the file cannot be read, a file it names is missing or not in the asset register."""
