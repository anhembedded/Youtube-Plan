"""Pure dialogue-first QC helpers extracted from video_sound_cli (EPIC-055E)."""
from __future__ import annotations

import csv
from pathlib import Path

__all__ = ["dialogue_windows", "peak_findings", "summarize_dialogue", "worst_windows", "write_dialogue_qc_csv"]


def dialogue_windows(meter, voice: Path, background: Path, seconds: float,
                     sfx: Path | None = None, noise_db: float = -45.0) -> list[dict]:
    """Measure voice, ducked BGM and SFX stems across non-silent speech windows."""
    quiet = meter.silence(voice, 0.25, noise_db)
    windows, cursor = [], 0.0
    for start, end in (*quiet, (seconds, seconds)):
        start = min(seconds, start)
        if start - cursor >= 0.1:
            levels = meter.levels_between(voice, cursor, start)
            v_mean = meter.mean_between(voice, cursor, start)
            b_mean = meter.mean_between(background, cursor, start)
            s_mean = meter.mean_between(sfx, cursor, start) if sfx is not None else None
            windows.append({
                "start": cursor, "end": start,
                "voice_lufs": levels.integrated if start - cursor >= 0.4 else None,
                "voice_mean_db": v_mean, "bgm_mean_db": b_mean, "sfx_mean_db": s_mean,
                "voice_over_bgm_db": round(v_mean - b_mean, 2) if v_mean is not None and b_mean is not None else None,
                "voice_over_sfx_db": round(v_mean - s_mean, 2) if v_mean is not None and s_mean is not None else None,
            })
        cursor = max(cursor, seconds if end is None else end)
    return windows


def summarize_dialogue(windows: list[dict]) -> float | None:
    """Duration-weighted aggregate dialogue-gated LUFS across voiced windows."""
    total_w = total_lufs = 0.0
    for w in windows:
        if w.get("voice_lufs") is not None:
            dur = max(0.0, w["end"] - w["start"])
            total_lufs += w["voice_lufs"] * dur
            total_w += dur
    return round(total_lufs / total_w, 2) if total_w > 0 else None


def peak_findings(peak_dbtp: float | None, ceiling: float = -1.0) -> list[tuple]:
    """Return a 5-tuple SOUND-PEAK warning matching `scene_sound_report.sound_findings()`."""
    if peak_dbtp is None or peak_dbtp <= ceiling:
        return []
    msg = f"master true peak {peak_dbtp:.2f} dBTP exceeds {ceiling:.1f} dBTP ceiling"
    return [("SOUND-PEAK", msg, "", 0.0,
             "lower gain or enable oversampled alimiter ceiling <= -1.5 dBTP")]


def worst_windows(windows: list[dict], limit: int = 20) -> list[dict]:
    """Return up to ``limit`` dialogue windows sorted by smallest voice-over-BGM margin (VK-AUD-01)."""
    scored = [w for w in windows if w.get("voice_over_bgm_db") is not None]
    return sorted(scored, key=lambda w: w["voice_over_bgm_db"])[:max(1, limit)]


def write_dialogue_qc_csv(path: Path, windows: list[dict]) -> Path:
    """Write machine-readable dialogue QC rows to CSV (VK-AUD-01)."""
    cols = ("start", "end", "voice_lufs", "voice_mean_db", "bgm_mean_db",
            "sfx_mean_db", "voice_over_bgm_db", "voice_over_sfx_db")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=cols, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(windows)
    return path
