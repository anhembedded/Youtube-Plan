"""Port: the timeline as it was worked out, for a person or a program, without drawing a frame (VK-169)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from ..models import EditIssue, EditTimeline, PlacedClip

__all__ = ["EditTableWriter"]


class EditTableWriter(ABC):
    """One row per clip: track, id, start, end, seconds of the source file; and the issues.

    >>> EditTableWriter.rows.__name__
    'rows'
    """

    @abstractmethod
    def rows(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float]) -> tuple[tuple[str, str, float, float, float | None], ...]:
        """`(track, clip id, start, end, source seconds or None)` in track order, then by start."""

    @abstractmethod
    def text(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float], issues: tuple[EditIssue, ...]) -> str:
        """The table as text, then one line per issue."""

    @abstractmethod
    def data(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float], issues: tuple[EditIssue, ...]) -> dict:
        """The same content as plain data for `--json`: `{"seconds": ..., "clips": [...], "issues": [...]}`."""
