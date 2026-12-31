"""Chunked video-only segment encoding with lossless FFmpeg concat muxing (EPIC-061F)."""
from __future__ import annotations

import itertools
import json
import shutil
import subprocess
from collections.abc import Iterator
from pathlib import Path

from vidkit.core import Composition, SubtitleTrack
from vidkit.render import Encoder

from ..contracts.command_builder import CommandBuilder
from ..models.errors import MediaError, ToolNotFound
from ..models.profile import EncodeProfile
from .ffmpeg_args import extra_media_inputs, ffmpeg_base_args, mux_output_args
from .ffmpeg_command_builder import FfmpegCommandBuilder
from .ffmpeg_encoder import FfmpegEncoder
from .ffmpeg_progress import run_ffmpeg_with_progress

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
    cmd = [*ffmpeg_base_args(exe), "-f", "concat", "-safe", "0", "-i", list_file.as_posix()]
    cmd += extra_media_inputs(audio, subtitle)
    cmd += ["-c:v", "copy", *mux_output_args(composition, audio, subtitle, profile)]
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
                 segment_dir: Path | None = None, reporter=None) -> None:
        self.executable = ffmpeg
        self._segment_seconds = segment_seconds
        self._profile = profile or EncodeProfile.sample()
        self._codec = codec
        self._subtitle = subtitle
        self._zones = tuple(zones)
        self._builder = builder or FfmpegCommandBuilder(codec=codec, subtitle=subtitle, zones=self._zones)
        self._video_builder = FfmpegCommandBuilder(codec=codec, subtitle=None, zones=self._zones)
        self._segment_dir = Path(segment_dir) if segment_dir is not None else None
        self._reporter = reporter

    def _prepare_work_dir(self, work: Path, composition: Composition, seg_frames: int) -> None:
        """Keep resumable segments only when the encoding manifest matches; wipe stale ones otherwise."""
        manifest_p = work / "manifest.json"
        spec = {
            "width": composition.width, "height": composition.height, "fps": composition.fps,
            "frames": composition.frames, "seg_frames": seg_frames, "codec": self._codec,
            "profile": repr(self._profile), "zones": [list(z) for z in self._zones],
        }
        payload = json.dumps(spec, sort_keys=True)
        if work.exists() and (not manifest_p.is_file() or manifest_p.read_text(encoding="utf-8") != payload):
            shutil.rmtree(work, ignore_errors=True)
        work.mkdir(parents=True, exist_ok=True)
        manifest_p.write_text(payload, encoding="utf-8")

    def _encode_segments(self, frames: Iterator[bytes], composition: Composition,
                         seg_frames: int, work: Path) -> list[Path]:
        self._prepare_work_dir(work, composition, seg_frames)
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
            if final_p.is_file() and final_p.stat().st_size > 0:
                for _ in itertools.islice(it, seg_frames - 1):
                    pass
                seg_paths.append(final_p)
                idx += 1
                continue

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
        if self._reporter is not None:
            self._reporter.info(f"concat & muxing {len(seg_paths)} segments ({composition.seconds:.1f} s) -> {out.name}")
            on_prog = lambda d, t, info: self._reporter.progress("concat mux", d, t, info)
            res = run_ffmpeg_with_progress(cmd, composition.seconds, on_prog)
        else:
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
        work = self._segment_dir or out_p.with_name(f".{out_p.stem}_segments")
        segs = self._encode_segments(frames, composition, seg_frames, work)
        self._concat(segs, composition, audio, out_p, work)
        if self._segment_dir is None:
            shutil.rmtree(work, ignore_errors=True)
