"""The injected reader for filesystem inputs to a scene fingerprint (VK-145)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

__all__ = ["FileFingerprintReader"]


class FileFingerprintReader(ABC):
    """Returns a stable snapshot of a file or directory without making `scene` perform I/O.

    >>> sorted(FileFingerprintReader.__abstractmethods__)
    ['fingerprint_path']
    """

    @abstractmethod
    def fingerprint_path(self, path: Path) -> str:
        """A digest that changes when relevant file bytes or directory entries change."""
