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
    ['read', 'read_data']
    """

    @abstractmethod
    def read(self, path: Path, lang: str, reporter: Reporter | None = None) -> SceneFileSpec:
        """Parse scenes.json with single-pass validation; raises VidkitError listing all errors."""

    @abstractmethod
    def read_data(self, data: dict, file: str, reporter: Reporter | None = None) -> SceneFileSpec:
        """The spec of scene data already in memory (a compiled timeline); `file` names the source in errors. A scene's optional `join` is the transition into it."""
