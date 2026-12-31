"""Standard cue decoder: 16-bit PCM wave fast-path with universal FFmpeg pipe fallback (EPIC-059C)."""
from __future__ import annotations

import shutil
import subprocess
import wave
from pathlib import Path

from vidkit.core import SoundCue

from ..contracts.cue_decoder import CueDecoder
from ..models.errors import MediaError, ToolNotFound

__all__ = ["StandardCueDecoder"]


def _apply_fades_and_gain(arr, cue: SoundCue, rate: int):
    import numpy as np
    if cue.fade_in > 0 and len(arr) > 0:
        n = min(len(arr), round(cue.fade_in * rate))
        if n > 0:
            arr[:n] *= np.linspace(0.0, 1.0, n, dtype=np.float32)[:, None]
    if cue.fade_out > 0 and len(arr) > 0:
        n = min(len(arr), round(cue.fade_out * rate))
        if n > 0:
            arr[-n:] *= np.linspace(1.0, 0.0, n, dtype=np.float32)[:, None]
    if cue.gain_db != 0.0:
        arr *= float(10.0 ** (cue.gain_db / 20.0))
    return arr


def _try_decode_wav_fast(cue: SoundCue, rate: int):
    import numpy as np
    if cue.path.suffix.lower() != ".wav" or cue.speed != 1.0:
        return None
    try:
        with wave.open(str(cue.path), "rb") as wf:
            if wf.getframerate() != rate or wf.getsampwidth() != 2 or wf.getnchannels() not in (1, 2):
                return None
            total = wf.getnframes()
            ch = wf.getnchannels()
            start_f = round(cue.clip[0] * rate) if cue.clip else 0
            end_f = min(total, round(cue.clip[1] * rate)) if cue.clip else total
            start_f = max(0, min(start_f, total))
            wf.setpos(start_f)
            raw = wf.readframes(max(0, end_f - start_f))
    except (wave.Error, OSError, EOFError):
        return None
    arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch == 1:
        # Match FFmpeg swresample equal-power mono->stereo upmix (-3.01 dB, 1/sqrt(2)).
        arr = np.column_stack((arr, arr)) * np.float32(2.0 ** -0.5)
    else:
        arr = arr.reshape(-1, 2)
    if cue.loop and cue.seconds is not None and len(arr) > 0:
        target = round(cue.seconds * rate)
        reps = (target + len(arr) - 1) // len(arr)
        arr = np.tile(arr, (reps, 1))[:target]
    elif cue.seconds is not None:
        arr = arr[:round(cue.seconds * rate)]
    return _apply_fades_and_gain(arr.copy(), cue, rate)


def _cue_filter(cue: SoundCue, rate: int) -> str:
    if cue.loop and cue.seconds is None:
        raise MediaError("looping cue requires explicit seconds to avoid infinite decode", file=str(cue.path))
    parts = [f"aformat=sample_rates={rate}:channel_layouts=stereo"]
    if cue.clip:
        parts.append(f"atrim=start={cue.clip[0]:.6f}:end={cue.clip[1]:.6f},asetpts=PTS-STARTPTS")
    if cue.speed != 1.0:
        parts.append(f"atempo={cue.speed:g}")
    if cue.loop:
        parts.append("aloop=loop=-1:size=2147483647")
    if cue.seconds is not None:
        t = f"{cue.seconds:.3f}".rstrip("0").rstrip(".") or "0"
        parts.append(f"atrim=duration={t},asetpts=PTS-STARTPTS")
        if cue.fade_in > 0:
            fi = f"{cue.fade_in:.3f}".rstrip("0").rstrip(".") or "0"
            parts.append(f"afade=t=in:st=0:d={fi}")
        if cue.fade_out > 0:
            st = f"{max(0.0, cue.seconds - cue.fade_out):.3f}".rstrip("0").rstrip(".") or "0"
            fo = f"{cue.fade_out:.3f}".rstrip("0").rstrip(".") or "0"
            parts.append(f"afade=t=out:st={st}:d={fo}")
    parts.append(f"volume={cue.gain_db:g}dB")
    return ",".join(parts)


class StandardCueDecoder(CueDecoder):
    """Decodes 16-bit PCM WAV directly in memory and all other formats via single-cue FFmpeg pipe.

    >>> StandardCueDecoder().__class__.__name__
    'StandardCueDecoder'
    """

    def __init__(self, ffmpeg: str = "ffmpeg", ffprobe: str = "ffprobe") -> None:
        self._ffmpeg = ffmpeg
        self._ffprobe = ffprobe
        self._dur_cache: dict[tuple[str, int, int], float] = {}

    def _probe_raw(self, path: Path) -> float:
        st = path.stat()
        key = (path.as_posix(), st.st_size, st.st_mtime_ns)
        if key in self._dur_cache:
            return self._dur_cache[key]
        dur = self._probe_wav(path)
        if dur is None:
            exe = shutil.which(self._ffprobe)
            if exe is None:
                raise ToolNotFound("ffprobe was not found on PATH", fix="install ffmpeg/ffprobe")
            r = subprocess.run([exe, "-v", "error", "-show_entries", "format=duration",
                                "-of", "default=noprint_wrappers=1:nokey=1", path.as_posix()],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
            if r.returncode != 0:
                raise MediaError(f"ffprobe failed for {path.name}: {r.stderr.strip()}", file=str(path))
            dur = max(0.0, float(r.stdout.strip() or "0"))
        self._dur_cache[key] = dur
        return dur

    @staticmethod
    def _probe_wav(path: Path) -> float | None:
        if path.suffix.lower() != ".wav":
            return None
        try:
            with wave.open(str(path), "rb") as wf:
                return wf.getnframes() / float(wf.getframerate())
        except (wave.Error, OSError, EOFError, ZeroDivisionError):
            return None

    def probe_duration(self, cue: SoundCue) -> float:
        if cue.seconds is not None:
            return cue.seconds
        base = (cue.clip[1] - cue.clip[0]) if cue.clip else self._probe_raw(cue.path)
        return max(0.0, base / cue.speed)

    def decode(self, cue: SoundCue, rate: int):
        import numpy as np
        fast = _try_decode_wav_fast(cue, rate)
        if fast is not None:
            return fast
        exe = shutil.which(self._ffmpeg)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        cmd = [exe, "-v", "error", "-i", cue.path.as_posix(),
               "-af", _cue_filter(cue, rate), "-f", "f32le", "-ac", "2", "-ar", str(rate), "pipe:1"]
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode != 0:
            err = r.stderr.decode("utf-8", errors="replace").strip()
            raise MediaError(f"ffmpeg could not decode {cue.path.name}: {err}", file=str(cue.path))
        if not r.stdout:
            return np.zeros((0, 2), dtype=np.float32)
        return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()
