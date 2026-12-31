"""Chunked video-only segment encoding with lossless FFmpeg concat muxing (EPIC-061F)."""
from __future__ import annotations

import itertools
import shutil
import subprocess
import tempfile
from collections.abc import Iterator
from pathlib import Path

from vidkit.core import Composition, SubtitleTrack
from vidkit.render import Encoder

from ..contracts.command_builder import CommandBuilder
from ..models.errors import MediaError, ToolNotFound
from ..models.profile import EncodeProfile
from .ffmpeg_command_builder import FfmpegCommandBuilder
from .ffmpeg_encoder import FfmpegEncoder
from .subtitle_args import stream_args

__all__ = ["SegmentedFfmpegEncoder", "aligned_segment_frames"]


def aligned_segment_frames(segment_seconds: float, fps: int, keyframe_seconds: float) -> int:
    """Align segment length to an exact multiple of GOP frames for clean ``concat -c copy``.

    >>> aligned_segment_frames(300.0, 10, 2.0)
    3000
    """
    gop = max(1, round(keyframe_seconds * fps))
    raw = max(gop, round(segment_seconds * fps))
    return max(gop, (raw // gop) * gop)


def _concat_command(exe: str, list_file: Path, composition: Composition, audio: Path | None,
                    subtitle: SubtitleTrack | None, profile: EncodeProfile, out: Path) -> list[str]:
    cmd = [exe, "-y", "-loglevel", "warning", "-f", "concat", "-safe", "0", "-i", list_file.as_posix()]
    maps = ["-map", "0:v:0"]
    files = [f for f in (audio, subtitle.path if subtitle else None) if f is not None]
    for f in files:
        cmd += ["-i", f.as_posix()]
    if audio is not None:
        maps += ["-map", "1:a:0"]
    if subtitle is not None:
        maps += ["-map", f"{len(files)}:s:0"]
    cmd += maps + ["-c:v", "copy"]
    if audio is not None:
        cmd += ["-c:a", "aac", "-b:a", f"{profile.audio_kbps}k"]
    cmd += stream_args(audio is not None, subtitle)
    if audio is not None or subtitle is not None:
        cmd += ["-t", f"{composition.seconds:g}"]
    return cmd + [out.as_posix()]


class SegmentedFfmpegEncoder(Encoder):
    """Encodes long timelines in bounded video-only MKV segments, then muxes losslessly.

    Falls back to a single-shot ``FfmpegEncoder`` when ``segment_seconds is None``
    or when the composition fits inside one segment.

    >>> SegmentedFfmpegEncoder.__name__
    'SegmentedFfmpegEncoder'
    """

    def __init__(self, segment_seconds: float | None, *, ffmpeg: str = "ffmpeg",
                 profile: EncodeProfile | None = None, builder: CommandBuilder | None = None,
                 codec: str = "libx264", subtitle: SubtitleTrack | None = None,
                 zones: tuple[tuple[int, int, int, int], ...] = (),
                 segment_dir: Path | None = None) -> None:
        self.executable = ffmpeg
        self._segment_seconds = segment_seconds
        self._profile = profile or EncodeProfile.sample()
        self._codec = codec
        self._subtitle = subtitle
        self._zones = tuple(zones)
        self._builder = builder or FfmpegCommandBuilder(codec=codec, subtitle=subtitle, zones=self._zones)
        self._video_builder = FfmpegCommandBuilder(codec=codec, subtitle=None, zones=self._zones)
        self._segment_dir = Path(segment_dir) if segment_dir is not None else None

    def _encode_segments(self, frames: Iterator[bytes], composition: Composition,
                         seg_frames: int, work: Path) -> list[Path]:
        work.mkdir(parents=True, exist_ok=True)
        seg_paths: list[Path] = []
        idx = 0
        it = iter(frames)
        while True:
            try:
                first = next(it)
            except StopIteration:
                break
            final_p = work / f"seg_{idx:04d}.mkv"
            part_p = work / f"seg_{idx:04d}.part.mkv"

            def _stream_seg(head: bytes = first) -> Iterator[bytes]:
                yield head
                yield from itertools.islice(it, seg_frames - 1)

            est_frames = min(seg_frames, max(1, composition.frames - idx * seg_frames))
            seg_comp = Composition(composition.width, composition.height, composition.fps, est_frames / composition.fps)
            FfmpegEncoder(self.executable, self._profile, self._video_builder).encode(_stream_seg(), seg_comp, None, part_p)
            part_p.replace(final_p)
            seg_paths.append(final_p)
            idx += 1
        return seg_paths

    def _concat(self, seg_paths: list[Path], composition: Composition,
                audio: Path | None, out: Path, work: Path) -> None:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        list_file = work / "segments.txt"
        lines = [f"file '{p.resolve().as_posix().replace(chr(39), chr(39) + chr(92) + chr(39) + chr(39))}'" for p in seg_paths]
        list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        cmd = _concat_command(exe, list_file, composition, audio, self._subtitle, self._profile, out)
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        if res.returncode != 0:
            out.unlink(missing_ok=True)
            raise MediaError("ffmpeg concat failed: " + res.stderr.strip(), file=str(out))

    def encode(self, frames: Iterator[bytes], composition: Composition, audio: Path | None, out: Path) -> None:
        out_p = Path(out)
        if self._segment_seconds is None:
            FfmpegEncoder(self.executable, self._profile, self._builder).encode(frames, composition, audio, out_p)
            return
        seg_frames = aligned_segment_frames(self._segment_seconds, composition.fps, self._profile.keyframe_seconds)
        if composition.frames <= seg_frames:
            FfmpegEncoder(self.executable, self._profile, self._builder).encode(frames, composition, audio, out_p)
            return
        if self._segment_dir is not None:
            segs = self._encode_segments(frames, composition, seg_frames, self._segment_dir)
            self._concat(segs, composition, audio, out_p, self._segment_dir)
            return
        with tempfile.TemporaryDirectory(prefix="vidkit-seg-") as tmp:
            work = Path(tmp)
            segs = self._encode_segments(frames, composition, seg_frames, work)
            self._concat(segs, composition, audio, out_p, work)
