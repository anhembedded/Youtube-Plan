"""The ffmpeg arguments of a subtitle track in a Matroska file, shared by the encoder and the remuxer (VK-103, D-186)."""
from __future__ import annotations

from vidkit.core import SubtitleTrack

__all__ = ["stream_args"]


def stream_args(audio: bool, subtitle: SubtitleTrack | None) -> list[str]:
    """The flags after the codecs: which streams a player takes by itself, and the codec, language and name of the subtitle track. `passthrough` keeps ffmpeg
    from switching a track on that was asked to be off.

    >>> stream_args(False, None)
    ['-disposition:v:0', 'default', '-default_mode', 'passthrough']
    """
    out = ["-disposition:v:0", "default"] + (["-disposition:a:0", "default"] if audio else [])
    if subtitle is not None:
        out += ["-c:s", "srt", "-metadata:s:s:0", f"language={subtitle.language}", "-metadata:s:s:0", f"title={subtitle.title}",
                "-disposition:s:0", "default" if subtitle.default else "0"]
    return out + ["-default_mode", "passthrough"]
