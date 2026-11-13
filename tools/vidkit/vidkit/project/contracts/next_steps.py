"""The abstract adviser that tells what to do next with a project (VK-55)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.next_step import NextStep
from ..models.video_project import VideoProject

__all__ = ["NextStepAdvisor"]


class NextStepAdvisor(ABC):
    """Looks at the files of a project and names the one step to take.

    >>> sorted(NextStepAdvisor.__abstractmethods__)
    ['advise']
    """

    @abstractmethod
    def advise(self, project: VideoProject) -> NextStep:
        """The first stage that is not finished, in this order: script, scene file, voice, subtitles, other inputs and asset register, build, review. Never changes a file;
        the command it names uses the folder of the project."""
