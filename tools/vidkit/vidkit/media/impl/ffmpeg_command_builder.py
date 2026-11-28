"""The ffmpeg command line of the channel's video format."""
from __future__ import annotations

from pathlib import Path, PurePath

from vidkit.core import Composition

from ..contracts.command_builder import CommandBuilder
from ..models.profile import EncodeProfile

__all__ = ["FfmpegCommandBuilder"]


class FfmpegCommandBuilder(CommandBuilder):
    """`codec` is `libx264` (the CPU, the default and the reference of the golden files) or a hardware encoder (`h264_nvenc`, `h264_amf`, `h264_qsv`, EPIC-014D);
    the picture format, colours, key frame distance, level and bit rate cap are the same for all of them. H.264 high profile at the profile's level, yuv420p, BT.709 limited range, a key frame every `keyframe_seconds` with no scene-cut key frames, AAC audio at the profile's rate, `+faststart`. With audio the output is cut at the video's length (`-t`), never at the audio's: a short audio cannot cut the video short.

    >>> cmd = FfmpegCommandBuilder().build("ffmpeg", Composition(1080, 1920, 30, 2.0), None, Path("o.mp4"), EncodeProfile.sample())
    >>> (cmd[0], cmd[-1], "-maxrate" in cmd)
    ('ffmpeg', 'o.mp4', True)
    """

    def __init__(self, codec: str = "libx264") -> None:
        if codec not in ("libx264", "h264_nvenc", "h264_amf", "h264_qsv"):
            raise ValueError(f"codec {codec!r} is not one this builder knows")
        self._codec = codec

    def _codec_args(self, profile: EncodeProfile, gop: int) -> list[str]:
        cap, common = profile.maxrate_kbps, ["-profile:v", "high", "-level", profile.level, "-g", str(gop)]
        limits = ["-maxrate", f"{cap}k", "-bufsize", f"{cap * 2}k"]
        if self._codec == "h264_nvenc":
            nvenc_presets = {"veryfast": "p1", "medium": "p4", "slow": "p6"}
            return ["-c:v", "h264_nvenc", *common, "-no-scenecut", "1", "-rc", "vbr", "-cq", str(profile.crf), "-b:v", "0", *limits, "-preset", nvenc_presets.get(profile.preset, "p5")]
        if self._codec == "h264_amf":
            return ["-c:v", "h264_amf", *common, "-usage", "transcoding", "-quality", {"veryfast": "speed", "slow": "quality"}.get(profile.preset, "balanced"), "-rc", "vbr_peak", "-b:v", f"{cap * 3 // 4}k", *limits]
        if self._codec == "h264_qsv":
            qsv_presets = {"veryfast": "veryfast", "medium": "medium", "slow": "slower"}
            return ["-c:v", "h264_qsv", *common, "-global_quality", str(profile.crf), "-look_ahead", "0", *limits, "-preset", qsv_presets.get(profile.preset, "medium")]
        return ["-c:v", "libx264", *common, "-sc_threshold", "0", "-crf", str(profile.crf), *limits, "-preset", profile.preset]

    def build(self, executable: str, composition: Composition, audio: PurePath | None, out: PurePath, profile: EncodeProfile) -> list[str]:
        cmd = [executable, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{composition.width}x{composition.height}",
               "-r", str(composition.fps), "-i", "-"]
        if audio is not None:
            cmd += ["-i", audio.as_posix()]
        cmd += ["-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                "-color_trc", "bt709", "-color_range", "tv",
                *self._codec_args(profile, max(1, round(profile.keyframe_seconds * composition.fps)))]
        if audio is not None:
            cmd += ["-c:a", "aac", "-b:a", f"{profile.audio_kbps}k", "-t", f"{composition.seconds:g}"]
        return cmd + ["-movflags", "+faststart", out.as_posix()]
