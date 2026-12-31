"""Standard cue decoder: 16-bit PCM wave fast-path with universal FFmpeg pipe fallback (EPIC-059C)."""
from __future__ import annotations

import shutil
import subprocess
import wave
from pathlib import Path

from vidkit.core import SoundCue

from ..contracts.cue_decoder import CueDecoder
from ..models.errors import MediaError, ToolNotFound
from .ffmpeg_args import ffmpeg_base_args, ffprobe_base_args

__all__ = ["StandardCueDecoder"]


def _apply_fades_and_gain(arr, cue: SoundCue, rate: int, *, offset: int = 0, total_frames: int | None = None):
    import numpy as np
    out_len = len(arr) if total_frames is None else total_frames
    w0, w1 = offset, offset + len(arr)
    if cue.fade_in > 0 and len(arr) > 0:
        n_in = min(out_len, round(cue.fade_in * rate))
        if n_in > 0 and w0 < n_in:
            hi_in = min(w1, n_in)
            ramp = (np.zeros(hi_in - w0, dtype=np.float32) if n_in == 1
                    else np.arange(w0, hi_in, dtype=np.float32) / float(n_in - 1))
            arr[:hi_in - w0] *= ramp[:, None]
    if cue.fade_out > 0 and len(arr) > 0:
        n_out = min(out_len, round(cue.fade_out * rate))
        fo_start = out_len - n_out
        if n_out > 0 and w1 > fo_start:
            lo_out = max(w0, fo_start)
            ramp = (np.ones(w1 - lo_out, dtype=np.float32) if n_out == 1
                    else 1.0 - np.arange(lo_out - fo_start, w1 - fo_start, dtype=np.float32) / float(n_out - 1))
            arr[lo_out - w0:w1 - w0] *= ramp[:, None]
    if cue.gain_db != 0.0:
        arr *= float(10.0 ** (cue.gain_db / 20.0))
    return arr


def _read_wav_loop(wf, start_f: int, span_len: int, ch: int, w0: int, count: int) -> bytes:
    chunks, pos, rem, frame_bytes = [], w0 % span_len, count, 2 * ch
    while rem > 0:
        take = min(rem, span_len - pos)
        wf.setpos(start_f + pos)
        data = wf.readframes(take)
        got = len(data) // frame_bytes
        if got <= 0:
            break
        chunks.append(data[:got * frame_bytes])
        rem -= got
        pos = (pos + got) % span_len
    return b"".join(chunks)


def _read_wav_slice(path: Path, cue: SoundCue, rate: int, window: tuple[int, int] | None):
    with wave.open(str(path), "rb") as wf:
        if wf.getframerate() != rate or wf.getsampwidth() != 2 or wf.getnchannels() not in (1, 2):
            return None
        total, ch = wf.getnframes(), wf.getnchannels()
        start_f = max(0, min(round(cue.clip[0] * rate) if cue.clip else 0, total))
        end_f = min(total, round(cue.clip[1] * rate)) if cue.clip else total
        span_len = max(0, end_f - start_f)
        if cue.loop and cue.seconds is not None:
            out_len = round(cue.seconds * rate)
        elif cue.seconds is not None:
            out_len = min(span_len, round(cue.seconds * rate))
        else:
            out_len = span_len
        if window is not None:
            w0, w1 = max(0, window[0]), min(out_len, window[1])
            if w1 <= w0 or span_len == 0:
                return b"", ch, 0, out_len
            if cue.loop:
                return _read_wav_loop(wf, start_f, span_len, ch, w0, w1 - w0), ch, w0, out_len
            wf.setpos(start_f + w0)
            return wf.readframes(w1 - w0), ch, w0, out_len
        wf.setpos(start_f)
        return wf.readframes(span_len if cue.loop else out_len), ch, 0, out_len


def _try_decode_wav_fast(cue: SoundCue, rate: int, window: tuple[int, int] | None = None):
    import numpy as np
    if cue.path.suffix.lower() != ".wav" or cue.speed != 1.0 or (cue.loop and cue.seconds is None):
        return None
    try:
        loaded = _read_wav_slice(cue.path, cue, rate, window)
    except (wave.Error, OSError, EOFError):
        return None
    if loaded is None:
        return None
    raw, ch, w0, out_len = loaded
    frame_bytes = 2 * ch
    raw = raw[:(len(raw) // frame_bytes) * frame_bytes]
    if not raw:
        return np.zeros((0, 2), dtype=np.float32)
    arr = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    arr = (np.column_stack((arr, arr)) * np.float32(2.0 ** -0.5)) if ch == 1 else arr.reshape(-1, 2)
    if window is not None:
        return _apply_fades_and_gain(arr, cue, rate, offset=w0, total_frames=out_len)
    if cue.loop and cue.seconds is not None and len(arr) > 0:
        target = round(cue.seconds * rate)
        arr = np.tile(arr, ((target + len(arr) - 1) // len(arr), 1))[:target]
    elif cue.seconds is not None:
        arr = arr[:round(cue.seconds * rate)]
    return _apply_fades_and_gain(arr, cue, rate)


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
            r = subprocess.run([*ffprobe_base_args(exe), "-show_entries", "format=duration",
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

    def _run_ffmpeg_decode(self, cue: SoundCue, rate: int, af: str):
        import numpy as np
        exe = shutil.which(self._ffmpeg)
        if exe is None:
            raise ToolNotFound("ffmpeg was not found on PATH", fix="install ffmpeg")
        cmd = [*ffmpeg_base_args(exe, overwrite=False, loglevel="error"), "-i", cue.path.as_posix(),
               "-af", af, "-f", "f32le", "-ac", "2", "-ar", str(rate), "pipe:1"]
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode != 0:
            err = r.stderr.decode("utf-8", errors="replace").strip()
            raise MediaError(f"ffmpeg could not decode {cue.path.name}: {err}", file=str(cue.path))
        if not r.stdout:
            return np.zeros((0, 2), dtype=np.float32)
        return np.frombuffer(r.stdout, dtype=np.float32).reshape(-1, 2).copy()

    def decode_window(self, cue: SoundCue, rate: int, offset_frame: int, end_frame: int):
        import numpy as np
        lo, hi = max(0, offset_frame), end_frame
        if hi <= lo:
            return np.zeros((0, 2), dtype=np.float32)
        fast = _try_decode_wav_fast(cue, rate, window=(lo, hi))
        if fast is not None:
            return fast
        af = f"{_cue_filter(cue, rate)},atrim=start_sample={lo}:end_sample={hi},asetpts=PTS-STARTPTS"
        return self._run_ffmpeg_decode(cue, rate, af)

    def decode(self, cue: SoundCue, rate: int):
        fast = _try_decode_wav_fast(cue, rate)
        if fast is not None:
            return fast
        return self._run_ffmpeg_decode(cue, rate, _cue_filter(cue, rate))
