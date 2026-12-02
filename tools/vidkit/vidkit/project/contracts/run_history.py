"""The abstract record of past build times (D-191 3.7, VK-112)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

__all__ = ["RunHistory"]


class RunHistory(ABC):
    """Remembers how long each phase of a build took, so the next build can be estimated.

    >>> sorted(RunHistory.__abstractmethods__)
    ['append', 'latest']
    """

    @abstractmethod
    def latest(self, quality: str, encoder: str, size: str) -> Mapping[str, object] | None:
        """The most recent entry with the same `quality`, `encoder` and `size`; `None` when there is none. Reading writes nothing."""

    @abstractmethod
    def append(self, entry: Mapping[str, object]) -> None:
        """Add one entry `{"quality", "workers", "encoder", "frames", "size", "phases"}` after a finished build."""
