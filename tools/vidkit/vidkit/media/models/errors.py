"""Errors of the media module."""
from __future__ import annotations

from vidkit.core import VidkitError

__all__ = ["MediaError"]


class MediaError(VidkitError):
    """ffmpeg or ffprobe is missing or failed.

    >>> str(MediaError("ffmpeg failed", file="x.mp4", fix="read the message above"))
    'ffmpeg failed (file: x.mp4) - fix: read the message above'
    """
