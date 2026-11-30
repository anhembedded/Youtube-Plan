"""The abstract record of how the subtitles of a build were delivered (VK-104, D-186)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence
from pathlib import Path

from vidkit.audio import Cue
from vidkit.core import DeliveryPlan

__all__ = ["DeliveryRecord"]


class DeliveryRecord(ABC):
    """Remembers what of a build's picture depends on the subtitles, so a new sound is only muxed onto a picture it still fits.

    >>> sorted(DeliveryRecord.__abstractmethods__)
    ['fingerprint', 'read', 'write']
    """

    @abstractmethod
    def fingerprint(self, plan: DeliveryPlan, setup: tuple, cues: Sequence[Cue]) -> str:
        """Of speech, burned and the cue times; with words in the picture also of the style of each scene and the words."""

    @abstractmethod
    def read(self, path: Path) -> str | None:
        """The fingerprint kept at `path`; `None` when there is none that can be read."""

    @abstractmethod
    def write(self, path: Path, fingerprint: str) -> None:
        """Keep the fingerprint at `path`."""
