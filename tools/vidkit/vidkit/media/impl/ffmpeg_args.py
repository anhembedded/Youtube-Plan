"""Single source of truth for shared FFmpeg/ffprobe CLI base, input-map, and mux flags (EPIC-062)."""
from __future__ import annotations

from pathlib import PurePath
import shutil

from vidkit.core import Composition, SubtitleTrack

from ..models.errors import ToolNotFound
from ..models.profile import EncodeProfile
from .subtitle_args import stream_args

__all__ = [
    "DEFAULT_AUDIO_KBPS",
    "DEFAULT_FFMPEG_LOGLEVEL",
    "DEFAULT_FFPROBE_LOGLEVEL",
    "audio_codec_args",
    "extra_media_inputs",
    "ffmpeg_base_args",
    "ffprobe_base_args",
    "mux_output_args",
    "require_executable",
]

DEFAULT_FFMPEG_LOGLEVEL = "warning"
DEFAULT_FFPROBE_LOGLEVEL = "error"
DEFAULT_AUDIO_KBPS = 192


def ffmpeg_base_args(executable: str, *, overwrite: bool = True,
                     loglevel: str = DEFAULT_FFMPEG_LOGLEVEL) -> list[str]:
    """Leading FFmpeg executable and verbosity flags shared by encoders/muxers/filters."""
    return [executable, *(["-y"] if overwrite else []), "-loglevel", loglevel]


def ffprobe_base_args(executable: str, *, loglevel: str = DEFAULT_FFPROBE_LOGLEVEL) -> list[str]:
    """Leading ffprobe executable and verbosity flags (kept at error so JSON stdout stays clean)."""
    return [executable, "-v", loglevel]


def audio_codec_args(kbps: int = DEFAULT_AUDIO_KBPS) -> list[str]:
    """Shared AAC audio encoder flags."""
    return ["-c:a", "aac", "-b:a", f"{kbps}k"]


def require_executable(name: str, fix: str | None = None) -> str:
    """Resolve an external binary on PATH or raise ``ToolNotFound`` consistently."""
    exe = shutil.which(name)
    if exe is None:
        raise ToolNotFound(f"{name} was not found on PATH", fix=fix or f"install {name} and ensure it runs on PATH")
    return exe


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
    out = audio_codec_args(profile.audio_kbps) if audio is not None else []
    out += stream_args(audio is not None, subtitle)
    if audio is not None or subtitle is not None:
        out += ["-t", f"{composition.seconds:g}"]
    return out
