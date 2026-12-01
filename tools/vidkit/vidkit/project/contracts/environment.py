"""The abstractions of the environment check: running a tool, and what this machine has for vidkit (D-191 3.6, VK-111)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from vidkit.qa import CheckRow

from ..models.video_project import VideoProject

__all__ = ["EnvironmentProbe", "ToolRunner"]


class ToolRunner(ABC):
    """Runs a command-line tool and gives back what it printed, so a test can put a fake in its place.

    >>> sorted(ToolRunner.__abstractmethods__)
    ['run']
    """

    @abstractmethod
    def run(self, command: Sequence[str]) -> tuple[int, str] | None:
        """`(exit code, first line of the output)`; `None` when the tool is not installed or does not answer."""


class EnvironmentProbe(ABC):
    """Looks at the machine and says what vidkit needs that is not there.

    >>> sorted(EnvironmentProbe.__abstractmethods__)
    ['motion_ready', 'rows']
    """

    @abstractmethod
    def rows(self, project: VideoProject | None = None) -> list[CheckRow]:
        """One `CheckRow` (`ENV-1`...) for each thing vidkit needs: `PASS` with its version, `FLAG` with how to fix it when a required thing is missing, `INFO` when an optional one is. With a
        `project`, also the font files of its niche pack."""

    @abstractmethod
    def motion_ready(self) -> list[str]:
        """What the Remotion part (motion graphics) still lacks, one line for each; empty when it can run."""
