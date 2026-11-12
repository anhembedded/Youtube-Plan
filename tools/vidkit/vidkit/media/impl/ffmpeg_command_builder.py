"""The ffmpeg command line of the channel's video format."""
from __future__ import annotations

from pathlib import Path, PurePath

from vidkit.core import Composition

from ..contracts.command_builder import CommandBuilder
from ..models.profile import EncodeProfile

__all__ = ["FfmpegCommandBuilder"]


class FfmpegCommandBuilder(CommandBuilder):
    """H.264 high profile at the profile's level, yuv420p, BT.709 limited range, a key frame every `keyframe_seconds` with no scene-cut key frames, AAC audio at the profile's rate, `+faststart`. With audio the output is cut at the video's length (`-t`), never at the audio's: a short audio cannot cut the video short.

    >>> cmd = FfmpegCommandBuilder().build("ffmpeg", Composition(1080, 1920, 30, 2.0), None, Path("o.mp4"), EncodeProfile.sample())
    >>> (cmd[0], cmd[-1], "-maxrate" in cmd)
    ('ffmpeg', 'o.mp4', True)
    """

    def build(self, executable: str, composition: Composition, audio: PurePath | None, out: PurePath, profile: EncodeProfile) -> list[str]:
        cmd = [executable, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{composition.width}x{composition.height}",
               "-r", str(composition.fps), "-i", "-"]
        if audio is not None:
            cmd += ["-i", audio.as_posix()]
        cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                "-color_trc", "bt709", "-color_range", "tv", "-c:v", "libx264", "-profile:v", "high", "-level", profile.level, "-g", str(max(1, round(profile.keyframe_seconds * composition.fps))),
                "-sc_threshold", "0", "-crf", str(profile.crf), "-maxrate", f"{profile.maxrate_kbps}k", "-bufsize", f"{profile.maxrate_kbps * 2}k",
                "-preset", profile.preset]
        if audio is not None:
            cmd += ["-c:a", "aac", "-b:a", f"{profile.audio_kbps}k", "-t", f"{composition.seconds:g}"]
        return cmd + ["-movflags", "+faststart", out.as_posix()]
