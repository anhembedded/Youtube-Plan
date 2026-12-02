"""The abstract build manifest of a video project (VK-31)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from vidkit.core import DeliveryPlan, MediaFacts
from vidkit.qa import CheckRow, Finding, Levels

from ..models.video_project import VideoProject

__all__ = ["BuildManifest"]


class BuildManifest(ABC):
    """The record of one build: which inputs it was made from and what came out. It lives next to `project.json`, in Git, while the video does not (D-056).

    >>> sorted(BuildManifest.__abstractmethods__)
    ['check', 'write']
    """

    @abstractmethod
    def write(self, project: VideoProject, video: Path, facts: MediaFacts, levels: Levels, rows: Sequence[CheckRow], sampler: str | None = None,
              delivery: DeliveryPlan | None = None, srt: Path | None = None) -> Path:
        """Write `build-manifest.json` in the project folder and return it: schema version, time, the file and a hash of each input, and the file, size, length,
        loudness and hash of the output, its container and how its subtitles are delivered (`delivery`, `srt`), with the ids of the checks that were not `PASS`. Paths are written with `/`."""

    @abstractmethod
    def check(self, project: VideoProject) -> list[Finding]:
        """Findings when the manifest is out of date with its inputs (the voice, the subtitles, the script, the scene file or the project file changed after the
        build), when it has no schema number or a newer one than this tool reads, or when it is not valid JSON; no findings when there is no manifest (nothing was built)."""
