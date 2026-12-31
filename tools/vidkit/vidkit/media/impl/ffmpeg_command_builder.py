"""The ffmpeg command line of the channel's video format."""
from __future__ import annotations

from pathlib import Path, PurePath

from vidkit.core import Composition, SubtitleTrack

from ..contracts.command_builder import CommandBuilder
from ..models.profile import EncodeProfile
from .subtitle_args import stream_args

__all__ = ["FfmpegCommandBuilder"]

ZONE_COLOUR = "red@0.28"     # the zone overlay of `--safe-zone`: red you can see through, so a text under it can still be read (VK-182)


class FfmpegCommandBuilder(CommandBuilder):
    """`codec` is `libx264` (the CPU, the default and the reference of the golden files) or a hardware encoder (`h264_nvenc`, `h264_amf`, `h264_qsv`, EPIC-014D);
    the picture format, colours, key frame distance, level and bit rate cap are the same for all of them. H.264 high profile at the profile's level, yuv420p, BT.709 limited range, a key frame every `keyframe_seconds` with no scene-cut key frames, AAC audio at the profile's rate; the output is Matroska, with the subtitle track given to the builder (VK-103). A `zones` list of `(x, y, width, height)` pixels of the frame is painted as translucent red boxes, for the `--safe-zone` draft (VK-182); none by default. With audio the output is cut at the video's length (`-t`), never at the audio's: a short audio cannot cut the video short.

    >>> cmd = FfmpegCommandBuilder().build("ffmpeg", Composition(1080, 1920, 30, 2.0), None, Path("o.mkv"), EncodeProfile.sample())
    >>> (cmd[0], cmd[-1], "-maxrate" in cmd)
    ('ffmpeg', 'o.mkv', True)
    """

    def __init__(self, codec: str = "libx264", subtitle: SubtitleTrack | None = None, zones: tuple[tuple[int, int, int, int], ...] = ()) -> None:
        if codec not in ("libx264", "h264_nvenc", "h264_amf", "h264_qsv"):
            raise ValueError(f"codec {codec!r} is not one this builder knows")
        if any(len(z) != 4 or z[2] <= 0 or z[3] <= 0 for z in zones):
            raise ValueError("a zone is (x, y, width, height) with a width and a height above 0")
        self._codec, self._subtitle, self._zones = codec, subtitle, tuple(zones)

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
        cmd = [executable, "-y", "-loglevel", "warning", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{composition.width}x{composition.height}",
               "-r", str(composition.fps), "-i", "-"]
        cmd += self._extra_inputs(audio)
        cmd += ["-vf", self._filters(), "-colorspace", "bt709", "-color_primaries", "bt709",
                "-color_trc", "bt709", "-color_range", "tv",
                *self._codec_args(profile, max(1, round(profile.keyframe_seconds * composition.fps)))]
        if audio is not None:
            cmd += ["-c:a", "aac", "-b:a", f"{profile.audio_kbps}k"]
        cmd += stream_args(audio is not None, self._subtitle)
        if audio is not None or self._subtitle is not None:
            cmd += ["-t", f"{composition.seconds:g}"]
        return cmd + [out.as_posix()]

    def _filters(self) -> str:
        """The video filters: a translucent red box over each zone, drawn on the frame as it comes (before the colour conversion), then the format of the channel (VK-182)."""
        boxes = [f"drawbox=x={x}:y={y}:w={w}:h={h}:color={ZONE_COLOUR}:t=fill," for x, y, w, h in self._zones]
        return "".join(boxes) + "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p"

    def _extra_inputs(self, audio: PurePath | None) -> list[str]:
        """The inputs after the frames (the sound, the subtitle file) and the maps that name every stream of the output."""
        files = [f for f in (audio, self._subtitle.path if self._subtitle else None) if f is not None]
        maps = ["-map", "0:v:0"]
        if audio is not None:
            maps += ["-map", "1:a:0"]
        if self._subtitle is not None:
            maps += ["-map", f"{len(files)}:s:0"]
        return [part for f in files for part in ("-i", f.as_posix())] + maps
