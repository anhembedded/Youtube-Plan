"""The abstract video encoder."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
from typing import Iterator

from vidkit.core import Composition

__all__ = ["Encoder"]


class Encoder(ABC):
    """Turns RGB frames (and optional audio) into a video file.

    >>> sorted(Encoder.__abstractmethods__)
    ['encode']
    """

    @abstractmethod
    def encode(self, frames: Iterator[bytes], composition: Composition, audio: Path | None, out: Path) -> None:
        """Write `out`. `frames` yields raw RGB bytes, width x height x 3 each; raises VidkitError when the tool fails."""
