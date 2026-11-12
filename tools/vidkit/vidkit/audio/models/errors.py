"""The error of the audio module."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["AudioError"]


class AudioError(VidkitError):
    """A subtitle file, script table or alignment that cannot be read.

    >>> str(AudioError("no cues", file="a.srt", fix="check the file"))
    'no cues (file: a.srt) - fix: check the file'
    """
