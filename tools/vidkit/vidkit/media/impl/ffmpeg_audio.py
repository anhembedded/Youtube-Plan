"""Audio work done by ffmpeg: pauses, decoding and mean level."""
from __future__ import annotations

import array
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

from vidkit.audio import AudioDecoder, LevelMeter, Pause, PauseDetector, Pauses, TrackCutter

from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffmpeg_base_args

__all__ = ["FfmpegAudioDecoder", "FfmpegLevelMeter", "FfmpegPauseDetector"]

SILENT_FLOOR_DB = -90.0     # `volumedetect` reports -91 dB for a file of zeros (the floor of 16-bit samples): at or below this there is no level


def _run(executable: str, args: list[str], path: Path, what: str) -> subprocess.CompletedProcess:
    exe = shutil.which(executable)
    if exe is None:
        raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg and make sure `ffmpeg` runs in a terminal")
    run = subprocess.run([exe, "-hide_banner", *args], capture_output=True, text=True)
    if run.returncode != 0:
        raise MediaError(f"ffmpeg could not {what}: " + run.stderr.strip()[-300:], file=str(path), fix="check that the file exists and is an audio or video file")
    return run


class FfmpegPauseDetector(PauseDetector):
    """The `silencedetect` filter, and the length of the file from the header the tool prints (the last progress line when the header has none).

    >>> FfmpegPauseDetector().executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    def pauses(self, path: Path, noise_db: float, min_seconds: float) -> Pauses:
        text = _run(self.executable, ["-i", Path(path).as_posix(), "-af", f"silencedetect=n={noise_db:g}dB:d={min_seconds:g}", "-f", "null", "-"], path, "find the pauses").stderr
        times = re.findall(r"Duration: ([0-9]+):([0-9]+):([0-9.]+)", text) or re.findall(r"time=([0-9]+):([0-9]+):([0-9.]+)", text)
        if not times:
            raise MediaError("ffmpeg did not report the length of the file", file=str(path), fix="check that the file is audio or video")
        h, m, s = times[0] if "Duration:" in text else times[-1]
        total = int(h) * 3600 + int(m) * 60 + float(s)
        starts = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[0-9.]+)", text)]
        ends = [float(x) for x in re.findall(r"silence_end: (-?[0-9.]+)", text)]
        return Pauses(tuple(Pause(a, ends[i] if i < len(ends) else total) for i, a in enumerate(starts)), total)


class FfmpegAudioDecoder(AudioDecoder):
    """Mono 16-bit PCM at `rate` Hz.

    >>> FfmpegAudioDecoder().rate
    44100
    """

    def __init__(self, ffmpeg: str = "ffmpeg", rate: int = 44100) -> None:
        self.executable, self.rate = ffmpeg, rate

    def decode(self, source: Path, out: Path) -> Path:
        _run(self.executable, [*ffmpeg_base_args(self.executable, loglevel="error")[1:], "-i", Path(source).as_posix(), "-ac", "1", "-ar", str(self.rate), "-c:a", "pcm_s16le", Path(out).as_posix()], source, "decode the audio")
        return Path(out)


class FfmpegLevelMeter(LevelMeter):
    """The `volumedetect` filter.

    >>> FfmpegLevelMeter().executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg
        self._means: dict[tuple[str, int, int], float] = {}
        self._active: dict[tuple[str, int, int, float], float] = {}

    def mean_db(self, path: Path) -> float:
        """A file used in several scenes is measured once per instance, keyed by path, size and modified time (EPIC-014B); a silent file is an error each time."""
        try:
            info = Path(path).stat()
            stamp = (str(Path(path).resolve()), info.st_size, info.st_mtime_ns)
        except OSError:
            return self._measure(path)
        if stamp not in self._means:
            self._means[stamp] = self._measure(path)
        return self._means[stamp]

    def _measure(self, path: Path) -> float:
        text = _run(self.executable, ["-i", Path(path).as_posix(), "-af", "volumedetect", "-vn", "-f", "null", "-"], path, "measure the level").stderr
        found = re.search(r"mean_volume: (-?[0-9.]+) dB", text)
        silent = "mean_volume: -inf" in text or (found is not None and float(found.group(1)) <= SILENT_FLOOR_DB)
        if not found or silent:
            raise MediaError("the file is silent: it has no level to measure" if silent else "ffmpeg did not report a mean volume (is there an audio stream?)", file=str(path),
                             fix="use a file with sound" if silent else "check that the file has an audio stream")
        return float(found.group(1))

    def active_mean_db(self, path: Path, gate_below_peak_db: float = 20.0) -> float:
        """Gated RMS dB over 50 ms windows within ``gate_below_peak_db`` of the peak window (ignores silence padding)."""
        try:
            info = Path(path).stat()
            stamp = (str(Path(path).resolve()), info.st_size, info.st_mtime_ns, float(gate_below_peak_db))
        except OSError:
            return self._measure_active(path, gate_below_peak_db)
        if stamp not in self._active:
            self._active[stamp] = self._measure_active(path, gate_below_peak_db)
        return self._active[stamp]

    def _measure_active(self, path: Path, gate_below_peak_db: float) -> float:
        exe = shutil.which(self.executable)
        if exe is None:
            return self.mean_db(path)
        proc = subprocess.run([exe, "-v", "error", "-i", Path(path).as_posix(),
                               "-f", "f32le", "-ac", "1", "-ar", "16000", "pipe:1"], capture_output=True)
        if proc.returncode != 0 or not proc.stdout:
            return self.mean_db(path)
        samples = array.array("f")
        samples.frombytes(proc.stdout[:(len(proc.stdout) // 4) * 4])
        if sys.byteorder == "big":
            samples.byteswap()
        win = 800  # 50 ms at 16 kHz
        energies = [sum(x * x for x in samples[i:i + win]) / max(1, len(samples[i:i + win]))
                    for i in range(0, len(samples), win) if samples[i:i + win]]
        if not energies:
            return self.mean_db(path)
        peak_e = max(energies)
        if peak_e <= 10.0 ** (SILENT_FLOOR_DB / 10.0):
            return self.mean_db(path)
        gate = peak_e * (10.0 ** (-abs(gate_below_peak_db) / 10.0))
        active = [e for e in energies if e >= gate]
        return 10.0 * math.log10(sum(active) / len(active))


class FfmpegTrackCutter(TrackCutter):
    """A part of a track as 16-bit PCM WAV, at the rate of the source.

    >>> FfmpegTrackCutter().executable
    'ffmpeg'
    """

    def __init__(self, ffmpeg: str = "ffmpeg") -> None:
        self.executable = ffmpeg

    def cut(self, source: Path, start: float, seconds: float, out: Path) -> Path:
        if start < 0 or seconds <= 0:
            raise MediaError(f"the part from {start} s for {seconds} s is not usable", file=str(source), fix="ask for a start of 0 or more and a length above 0")
        _run(self.executable, [*ffmpeg_base_args(self.executable, loglevel="error")[1:], "-ss", f"{start:.6f}", "-t", f"{seconds:.6f}", "-i", Path(source).as_posix(), "-c:a", "pcm_s16le",
                               Path(out).as_posix()], source, "cut the audio")
        return Path(out)
