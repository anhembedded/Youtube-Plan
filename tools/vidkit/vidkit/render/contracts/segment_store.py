"""The abstract store of rendered scene segments (VK-147, VK-148)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator

from vidkit.core import Composition

__all__ = ["SegmentStore", "SegmentWriter"]


class SegmentWriter(ABC):
    """Takes the raw RGB frames of one segment; the segment exists only after `commit`.

    >>> sorted(SegmentWriter.__abstractmethods__)
    ['abort', 'commit', 'write']
    """

    @abstractmethod
    def write(self, raw: bytes) -> None:
        """Append one frame (width x height x 3 bytes)."""

    @abstractmethod
    def commit(self) -> None:
        """Finish the segment so `read` finds it; raises `VidkitError` when the tool that stores it fails."""

    @abstractmethod
    def abort(self) -> None:
        """Drop an unfinished segment without leaving a file behind."""


class SegmentStore(ABC):
    """Keeps frames of scenes without loss under a key, so an unchanged scene is read back instead of drawn again.

    >>> sorted(SegmentStore.__abstractmethods__)
    ['clear', 'contains', 'delete', 'prune', 'read', 'writer']
    """

    @abstractmethod
    def contains(self, key: str) -> bool:
        """Whether a finished segment is stored under `key`."""

    @abstractmethod
    def delete(self, key: str) -> None:
        """Remove the segment under `key`, if present."""

    @abstractmethod
    def writer(self, key: str, composition: Composition) -> SegmentWriter:
        """A writer for a new segment of `composition.width` x `composition.height` frames at `composition.fps`."""

    @abstractmethod
    def read(self, key: str, composition: Composition, frames: int) -> Iterator[bytes]:
        """The `frames` raw RGB frames stored under `key`, equal to what was written; `VidkitError` when the segment is missing or short."""

    @abstractmethod
    def prune(self, max_bytes: int) -> int:
        """Delete the segments not used for longest until the store holds at most `max_bytes`; returns how many bytes were freed."""

    @abstractmethod
    def clear(self) -> int:
        """Delete every segment; returns how many bytes were freed."""
