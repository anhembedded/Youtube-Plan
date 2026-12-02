"""Measures a video file with ffmpeg filters."""
from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

from vidkit.qa import Levels, MediaMeter

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_audio import SILENT_FLOOR_DB

__all__ = ["FfmpegMeter"]


class FfmpegMeter(MediaMeter):
    """Runs one ffmpeg pass per question and reads the filter's report: `ebur128` (loudness, true peak), `blackdetect`, `freezedetect`, `silencedetect` and
    `signalstats` (luma of every frame).

    >>> FfmpegMeter(ffmpeg="ffmpeg").executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg
        self._levels: dict[tuple[str, int, int], Levels] = {}

    def _run(self, path: Path, args: list[str], what: str) -> subprocess.CompletedProcess:
        exe = shutil.which(self.executable)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
        run = subprocess.run([exe, "-nostats", "-i", Path(path).as_posix(), *args, "-f", "null", "-"], capture_output=True, text=True)
        if run.returncode != 0:
            raise MediaError(f"ffmpeg could not measure the {what}: " + run.stderr.strip()[-300:], file=str(path), fix="check that the file is a video with the stream measured")
        return run

    @staticmethod
    def _number(text: str, pattern: str) -> float | None:
        found = re.search(pattern, text)
        return float(found.group(1)) if found else None

    def levels(self, path: Path) -> Levels:
        """The loudness of a file is measured once per instance: the same file (path, size, modified time) gives the answer again (EPIC-014B)."""
        stamp = self._stamp(path)
        if stamp is None or stamp not in self._levels:
            found = self._measure_levels(path)
            if stamp is None:
                return found
            self._levels[stamp] = found
        return self._levels[stamp]

    @staticmethod
    def _stamp(path: Path) -> tuple[str, int, int] | None:
        try:
            info = Path(path).stat()
        except OSError:
            return None
        return str(Path(path).resolve()), info.st_size, info.st_mtime_ns

    def _measure_levels(self, path: Path) -> Levels:
        return self._levels_from(self._run(path, ["-af", "ebur128=peak=true"], "loudness").stderr)

    @staticmethod
    def _cut(start: float, end: float) -> str:
        """The filters that keep only `start` to `end` seconds of the audio, restarted at 0."""
        return f"atrim=start={start:g}:end={end:g},asetpts=PTS-STARTPTS"

    def levels_between(self, path: Path, start: float, end: float) -> Levels:
        return self._levels_from(self._run(path, ["-vn", "-af", f"{self._cut(start, end)},ebur128=peak=true"], "loudness of a stretch").stderr)

    def mean_between(self, path: Path, start: float, end: float) -> float | None:
        """The mean volume of a stretch; `None` when ffmpeg reports none, `-inf`, or a level at or below the floor of 16-bit samples (silence).

        >>> FfmpegMeter._cut(1.0, 2.5)
        'atrim=start=1:end=2.5,asetpts=PTS-STARTPTS'
        """
        text = self._run(path, ["-vn", "-af", f"{self._cut(start, end)},volumedetect"], "volume of a stretch").stderr
        found = re.search(r"mean_volume: (-?[0-9.]+) dB", text)
        return None if not found or float(found.group(1)) <= SILENT_FLOOR_DB else float(found.group(1))

    def _levels_from(self, text: str) -> Levels:
        summary = text[text.rfind("Summary:"):] if "Summary:" in text else ""
        return Levels(self._number(summary, r"I: +(-?[0-9.]+) LUFS"), self._number(summary, r"LRA: +(-?[0-9.]+) LU"), self._number(summary, r"Peak: +(-?[0-9.]+) dBFS"))

    def black(self, path: Path, seconds: float, picture: float) -> list[tuple[float, float]]:
        text = self._run(path, ["-vf", f"blackdetect=d={seconds:g}:pic_th={picture:g}"], "black frames").stderr
        return [(float(a), float(b)) for a, b in re.findall(r"black_start:([0-9.]+) black_end:([0-9.]+)", text)]

    def freeze(self, path: Path, seconds: float, noise: float) -> list[tuple[float, float | None]]:
        text = self._run(path, ["-vf", f"freezedetect=n={noise:g}:d={seconds:g}"], "frozen picture").stderr
        starts = [float(x) for x in re.findall(r"freeze_start: ([0-9.]+)", text)]
        lengths = [float(x) for x in re.findall(r"freeze_duration: ([0-9.]+)", text)]
        return [(s, lengths[i] if i < len(lengths) else None) for i, s in enumerate(starts)]

    def silence(self, path: Path, seconds: float, noise_db: float) -> list[tuple[float, float | None]]:
        text = self._run(path, ["-af", f"silencedetect=n={noise_db:g}dB:d={seconds:g}"], "silence").stderr
        starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", text)]
        ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", text)]
        return [(s, ends[i] if i < len(ends) else None) for i, s in enumerate(starts)]

    def luma(self, path: Path) -> tuple[list[float], list[float]]:
        text = self._run(path, ["-vf", "signalstats,metadata=print:file=-", "-an"], "luma").stdout
        return [float(x) for x in re.findall(r"signalstats[.]YAVG=([0-9.]+)", text)], [float(x) for x in re.findall(r"signalstats[.]YDIF=([0-9.]+)", text)]
