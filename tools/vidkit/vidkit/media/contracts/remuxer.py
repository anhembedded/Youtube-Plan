"""Contract for muxing a new audio track onto an existing video stream (EPIC-021B, VK-85)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from vidkit.core import SubtitleTrack

__all__ = ["MediaRemuxer"]


class MediaRemuxer(ABC):
    """Replace the audio stream and the subtitle track of a video file while keeping the video stream intact.

    >>> hasattr(MediaRemuxer, "remux_audio")
    True
    """

    @abstractmethod
    def remux_audio(self, video_in: Path, audio_in: Path, video_out: Path, seconds: float, subtitle: SubtitleTrack | None = None) -> None:
        """Mux `audio_in` and `subtitle` (none: no track) onto `video_in`'s video stream, cut at `seconds`, and write `video_out`."""
