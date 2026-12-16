"""Ports: where a plate of the timeline comes from, how the timeline is turned into the view the rules read, and the lint of the timeline (VK-178)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from vidkit.qa import Finding, TimelineView
from vidkit.timeline import EditTimeline, PlacedClip

from ..models.niche_pack import NichePack
from ..models.video_build import BuiltVideo
from ..models.video_project import VideoProject

__all__ = ["OriginResolver", "TimelineLinter", "TimelineViewBuilder"]


class OriginResolver(ABC):
    """Finds the `VA-nn` or `VF-nn` a plate is made from.

    >>> sorted(OriginResolver.__abstractmethods__)
    ['resolve']
    """

    @abstractmethod
    def resolve(self, plate: str, file: str | None) -> str | None:
        """The origin of plate `plate`, read from its row of the asset register and then from the name of its `file`; `None` when neither names one."""


class TimelineViewBuilder(ABC):
    """Turns a placed timeline into the `TimelineView` the timeline rules read.

    >>> sorted(TimelineViewBuilder.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], sizes: dict[str, tuple[int, int]], frame: tuple[int, int], file: str, origins: OriginResolver) -> TimelineView:
        """The view of `spec` as placed on a video of `frame` pixels; `sizes` are the pixels of each picture, `file` names the timeline in findings."""


class TimelineLinter(ABC):
    """Lints the timeline a video was built from, with the limits of the niche.

    >>> sorted(TimelineLinter.__abstractmethods__)
    ['findings']
    """

    @abstractmethod
    def findings(self, built: BuiltVideo, project: VideoProject, pack: NichePack) -> list[Finding]:
        """The findings of the timeline rules the pack switched on; empty when none is on or the build kept no plan."""
