"""Contract for reading and validating scene files."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import Reporter

from ..models.scene_model import SceneFileSpec

__all__ = ["SceneReader"]


class SceneReader(ABC):
    """Parses and validates a scenes.json file into an immutable SceneFileSpec.

    >>> sorted(SceneReader.__abstractmethods__)
    ['read']
    """

    @abstractmethod
    def read(self, path: Path, lang: str, reporter: Reporter | None = None) -> SceneFileSpec:
        """Parse scenes.json with single-pass validation; raises VidkitError listing all errors."""
