"""Errors of the media module."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["MediaError", "ToolNotFound"]


class MediaError(VidkitError):
    """ffmpeg or ffprobe is missing or failed.

    >>> str(MediaError("ffmpeg failed", file="x.mp4", fix="read the message above"))
    'ffmpeg failed (file: x.mp4) - fix: read the message above'
    """


class ToolNotFound(MediaError):
    """ffmpeg or ffprobe is not on PATH.

    >>> issubclass(ToolNotFound, MediaError)
    True
    """
