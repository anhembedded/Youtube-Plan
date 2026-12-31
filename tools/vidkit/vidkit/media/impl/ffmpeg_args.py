"""Single source of truth for shared FFmpeg CLI base, input-map, and mux flags."""
from __future__ import annotations

from pathlib import PurePath

from vidkit.core import Composition, SubtitleTrack

from ..models.profile import EncodeProfile
from .subtitle_args import stream_args

__all__ = ["DEFAULT_FFMPEG_LOGLEVEL", "extra_media_inputs", "ffmpeg_base_args", "mux_output_args"]

DEFAULT_FFMPEG_LOGLEVEL = "warning"


def ffmpeg_base_args(executable: str, *, overwrite: bool = True,
                     loglevel: str = DEFAULT_FFMPEG_LOGLEVEL) -> list[str]:
    """Leading FFmpeg executable and verbosity flags shared by encoders/muxers."""
    return [executable, *(["-y"] if overwrite else []), "-loglevel", loglevel]


def extra_media_inputs(audio: PurePath | None, subtitle: SubtitleTrack | None) -> list[str]:
    """Input ``-i`` flags and ``-map`` directives for video + optional audio/subtitle."""
    files = [f for f in (audio, subtitle.path if subtitle else None) if f is not None]
    maps = ["-map", "0:v:0"]
    if audio is not None:
        maps += ["-map", "1:a:0"]
    if subtitle is not None:
        maps += ["-map", f"{len(files)}:s:0"]
    return [part for f in files for part in ("-i", f.as_posix())] + maps


def mux_output_args(composition: Composition, audio: PurePath | None,
                    subtitle: SubtitleTrack | None, profile: EncodeProfile) -> list[str]:
    """Shared audio codec, subtitle disposition, and output ``-t`` duration flags."""
    out = ["-c:a", "aac", "-b:a", f"{profile.audio_kbps}k"] if audio is not None else []
    out += stream_args(audio is not None, subtitle)
    if audio is not None or subtitle is not None:
        out += ["-t", f"{composition.seconds:g}"]
    return out
