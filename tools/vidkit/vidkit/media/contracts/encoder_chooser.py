"""The abstract chooser of the H.264 encoder to run."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["ENCODER_CHOICES", "EncoderChooser"]

ENCODER_CHOICES = ("auto", "cpu", "nvenc", "amf", "qsv")


class EncoderChooser(ABC):
    """Turns what the user asked for (`auto`, `cpu`, `nvenc`, `amf`, `qsv`) into the name of an ffmpeg H.264 encoder that works on this machine (EPIC-014D, D-116).

    >>> sorted(EncoderChooser.__abstractmethods__)
    ['choose']
    """

    @abstractmethod
    def choose(self, preference: str) -> str:
        """`libx264` for `cpu`; for `auto` the first hardware encoder that really encodes here, else `libx264` (never an error); for a named hardware encoder its
        name, or `MediaError` naming the file and the fix when it does not work on this machine."""
