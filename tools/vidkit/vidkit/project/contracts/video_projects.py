"""The abstract loader and checker of a video project."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.qa import Finding

from ..models.video_project import VideoProject

__all__ = ["ProjectChecker", "ProjectLoader"]


class ProjectLoader(ABC):
    """Reads the project file of a project folder.

    >>> sorted(ProjectLoader.__abstractmethods__)
    ['find', 'load']
    """

    @abstractmethod
    def load(self, project_folder: Path) -> VideoProject:
        """The project in `project_folder` (the folder that holds `project.json`); `VidkitError` (naming the file and the field) when the file is missing,
        wrong, or its `id` does not start the folder name."""

    @abstractmethod
    def find(self, video_folder: Path) -> list[Path]:
        """The project folders of a video, sorted by ID: the `VP-*` folders of its `produce` folder that hold a `project.json`."""


class ProjectChecker(ABC):
    """Checks that a project is complete before anything is built.

    >>> sorted(ProjectChecker.__abstractmethods__)
    ['check']
    """

    @abstractmethod
    def check(self, project: VideoProject) -> list[Finding]:
        """Findings (empty when the project is complete): an input that is missing, an asset register that does not match the files."""
