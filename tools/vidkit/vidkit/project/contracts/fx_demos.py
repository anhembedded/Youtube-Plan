"""The abstract set of effect demos and the abstract maker of demo clips."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..models.fx_demo import FxDemo

__all__ = ["FxDemoSpecs", "FxDemoSuite"]


class FxDemoSpecs(ABC):
    """Knows which demos exist: for each effect a scene and its sounds.

    >>> sorted(FxDemoSpecs.__abstractmethods__)
    ['demos']
    """

    @abstractmethod
    def demos(self, images: Path, sounds: Path) -> list[FxDemo]:
        """The demos, built from the pictures in `images` and the sound files in `sounds`; `VidkitError` when a file is missing."""


class FxDemoSuite(ABC):
    """Renders every demo to a clip with its sounds.

    >>> sorted(FxDemoSuite.__abstractmethods__)
    ['build']
    """

    @abstractmethod
    def build(self, images: Path, sounds: Path, out: Path) -> list[Path]:
        """Write one `.mkv` per demo into `out` and return their paths, in the order of the effect catalogue."""
