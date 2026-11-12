"""The abstract loader and checker of a video project."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.qa import Finding

from ..models.video_project import VideoProject

__all__ = ["ProjectChecker", "ProjectLoader"]


class ProjectLoader(ABC):
    """Reads the project file of a video folder.

    >>> sorted(ProjectLoader.__abstractmethods__)
    ['load']
    """

    @abstractmethod
    def load(self, video_folder: Path) -> VideoProject:
        """The project of the video in `video_folder`; `VidkitError` (naming the file and the field) when the file is missing or wrong."""


class ProjectChecker(ABC):
    """Checks that a project is complete before anything is built.

    >>> sorted(ProjectChecker.__abstractmethods__)
    ['check']
    """

    @abstractmethod
    def check(self, project: VideoProject) -> list[Finding]:
        """Findings (empty when the project is complete): an input that is missing, an asset register that does not match the files."""
