"""Contract for reading the loudness of a sound file (VK-139, D-199)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..models.envelope_samples import EnvelopeSamples

__all__ = ["EnvelopeAnalyst"]


class EnvelopeAnalyst(ABC):
    """Reads the loudness of a sound file as an `EnvelopeSamples`.

    >>> EnvelopeAnalyst.envelope.__name__
    'envelope'
    """

    @abstractmethod
    def envelope(self, source: Path) -> EnvelopeSamples:
        """The loudness of `source`, scaled so the loudest hop is 1; the same file always gives the same values."""
