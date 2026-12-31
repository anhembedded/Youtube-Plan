"""Content-addressed cache for mixed timeline audio (`*_mix.wav`)."""
from __future__ import annotations

import hashlib
import json
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Protocol, runtime_checkable

from vidkit.core import Loudness, SoundCue

__all__ = ["ProgressMixer", "audio_mix_key", "cached_mix"]


@runtime_checkable
class ProgressMixer(Protocol):
    """Optional capability for mixers that report incremental progress."""

    def mix_with_progress(self, cues: Sequence[SoundCue], seconds: float, out: Path,
                          loudness: Loudness | None = None,
                          on_progress: Callable[[float, float, str], None] | None = None) -> Path: ...


def _cue_entry(cue: SoundCue) -> dict:
    p = Path(cue.path)
    try:
        st = p.stat()
        meta = [st.st_size, st.st_mtime_ns]
    except OSError:
        meta = [None, None]
    return {
        "path": p.as_posix(), "file": meta, "start": cue.start,
        "seconds": cue.seconds, "clip": list(cue.clip) if cue.clip else None,
        "speed": cue.speed, "gain_db": cue.gain_db, "loop": cue.loop,
        "fade_in": cue.fade_in, "fade_out": cue.fade_out, "kind": cue.kind,
    }


def audio_mix_key(cues: Sequence[SoundCue], seconds: float, loudness: Loudness | None,
                  *, backend: str = "ffmpeg", mixer_version: str = "1", rate: int = 48000) -> str:
    """Stable SHA-256 key over audio cues, duration, loudness target and backend version.

    >>> len(audio_mix_key([], 1.0, None))
    64
    """
    payload = {
        "backend": backend,
        "mixer_version": mixer_version,
        "rate": rate,
        "seconds": round(seconds, 6),
        "loudness": [loudness.lufs, loudness.true_peak_db] if loudness is not None else None,
        "cues": [_cue_entry(c) for c in cues],
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def cached_mix(mixer, cues: Sequence[SoundCue], seconds: float, out_wav: Path,
               loudness: Loudness | None, reporter=None) -> tuple[Path, bool]:
    """Return ``(wav_path, cache_hit)``; reuses ``out_wav`` when the audio key matches.

    >>> cached_mix.__name__
    'cached_mix'
    """
    out_wav = Path(out_wav)
    sidecar = out_wav.with_suffix(out_wav.suffix + ".sha256")
    backend = type(mixer).__name__
    rate = getattr(mixer, "_rate", 48000)
    version = getattr(mixer, "version", "1")
    key = audio_mix_key(cues, seconds, loudness, backend=backend, mixer_version=version, rate=rate)
    if getattr(mixer, "_export_stems_dir", None) is None and out_wav.is_file() and out_wav.stat().st_size > 0 and sidecar.is_file():
        try:
            stored = sidecar.read_text(encoding="utf-8").strip()
        except (OSError, UnicodeDecodeError):
            stored = ""
        if stored == key:
            if reporter is not None:
                reporter.info(f"audio mix cache hit: {out_wav.name}")
            return out_wav, True
    sidecar.unlink(missing_ok=True)
    if reporter is not None:
        reporter.info(f"audio mix cache miss: {len(cues)} cues, {seconds:.1f} s -> {out_wav.name}")
    if isinstance(mixer, ProgressMixer):
        on_progress = (lambda d, t, info: reporter.progress("audio mix", d, t, info)) if reporter is not None else None
        try:
            path = mixer.mix_with_progress(cues, seconds, out_wav, loudness, on_progress,
                                           on_warn=(reporter.warn if reporter is not None else None))
        except TypeError:
            path = mixer.mix_with_progress(cues, seconds, out_wav, loudness, on_progress)
    else:
        path = mixer.mix(cues, seconds, out_wav, loudness)
    sidecar.write_text(key + "\n", encoding="utf-8")
    return path, False
