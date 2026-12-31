"""Lint warning for voice WAV clips that end abruptly mid-word (`LINT-VOICE-TAIL`)."""
from __future__ import annotations

import array
import math
import sys
import wave
from pathlib import Path

from vidkit.qa import Finding

__all__ = ["TAIL_RMS_THRESHOLD", "TAIL_WINDOW_MS", "voice_tail_findings", "wav_tail_rms"]

TAIL_WINDOW_MS = 50
TAIL_RMS_THRESHOLD = 0.02


def wav_tail_rms(path: Path, window_ms: int = TAIL_WINDOW_MS) -> float | None:
    """Return normalized RMS (0..1) of the last ``window_ms`` of a 16-bit PCM WAV, or ``None`` if unreadable.

    >>> wav_tail_rms(Path("does_not_exist.wav")) is None
    True
    """
    if path.suffix.lower() != ".wav" or not path.is_file():
        return None
    try:
        with wave.open(str(path), "rb") as wf:
            if wf.getsampwidth() != 2 or wf.getframerate() <= 0 or wf.getnframes() <= 0:
                return None
            rate, channels, total = wf.getframerate(), wf.getnchannels(), wf.getnframes()
            count = min(total, max(1, round(rate * window_ms / 1000.0)))
            wf.setpos(total - count)
            raw = wf.readframes(count)
        samples = array.array("h")
        samples.frombytes(raw)
        if sys.byteorder != "little":
            samples.byteswap()
    except (wave.Error, OSError, EOFError, ValueError):
        return None
    if not samples:
        return 0.0
    if channels == 2:
        mono = [(samples[i] + samples[i + 1]) * 0.5 / 32768.0 for i in range(0, len(samples) - 1, 2)]
    else:
        mono = [s / 32768.0 for s in samples]
    if not mono:
        return 0.0
    return math.sqrt(sum(x * x for x in mono) / len(mono))


def _voice_clips(built) -> list[tuple[str, str, float]]:
    plan = getattr(built, "plan", None)
    if not plan or not isinstance(plan, tuple) or len(plan) < 2:
        return []
    spec, placed = plan[0], plan[1]
    starts = {p.clip: float(p.start) for p in (placed or ()) if hasattr(p, "clip") and hasattr(p, "start")}
    tracks = getattr(spec, "tracks", ()) or ()
    out: list[tuple[str, str, float]] = []
    for track in tracks:
        if getattr(track, "kind", "") != "voice":
            continue
        for clip in getattr(track, "clips", ()) or ():
            audio = getattr(clip, "audio", None)
            if audio:
                clip_id = str(getattr(clip, "id", "") or Path(audio).stem)
                out.append((clip_id, str(audio), starts.get(clip_id, 0.0)))
    return out


def voice_tail_findings(built, project, *, threshold: float = TAIL_RMS_THRESHOLD, window_ms: int = TAIL_WINDOW_MS) -> list[Finding]:
    """Emit ``LINT-VOICE-TAIL`` warnings for source voice WAVs ending abruptly above ``threshold`` RMS.

    >>> voice_tail_findings(None, None)
    []
    """
    if built is None or project is None:
        return []
    base = Path(getattr(project, "script", "")).parent if getattr(project, "script", None) else Path(getattr(project, "folder", "."))
    findings: list[Finding] = []
    for clip_id, rel, start in _voice_clips(built):
        wav_path = (base / rel).resolve()
        rms = wav_tail_rms(wav_path, window_ms)
        if rms is not None and rms > threshold:
            findings.append(Finding(
                "LINT-VOICE-TAIL",
                f"voice clip {clip_id} ({wav_path.name}) ends abruptly (last {window_ms} ms RMS={rms:.4f} > {threshold})",
                clip_id,
                start,
                "warning",
                file=str(wav_path),
                fix="regenerate or re-trim the source voice WAV with a trailing silence tail",
            ))
    return findings
