"""The abstract maker of a new video project (VK-53)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..models.scaffold import ScaffoldRequest

__all__ = ["ProjectScaffolder"]


class ProjectScaffolder(ABC):
    """Creates the folder of a new video project with its files, ready for `video-check`.

    >>> sorted(ProjectScaffolder.__abstractmethods__)
    ['create']
    """

    @abstractmethod
    def create(self, request: ScaffoldRequest) -> list[Path]:
        """Make `produce/VP-nnn_<lang>/` in the video folder (the number is the next free one of the repository), with `project.json`, `scenes.json` (unless the scene file is
        shared) and `README.md`, add its row to the niche's `Videos/README.md` when that file has a table of projects, and return the files made. `VidkitError` naming the path
        and a fix when the video folder is missing, the niche cannot be told or the shared scene file does not exist."""
