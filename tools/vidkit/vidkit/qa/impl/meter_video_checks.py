"""The numbered checks of a rendered video, from a meter's readings."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.review import MediaMeter, VideoChecks
from ..models.review import CheckRow, ReviewProfile, SubtitleLine
from .cue_report import cue_problems
from .motion import cuts, flash_windows, motion_per_second, still_run

__all__ = ["MeterVideoChecks"]


def _row(id_: str, check: str, value: str, ok: bool, flag: str = "FLAG") -> CheckRow:
    return CheckRow(id_, check, value, "PASS" if ok else flag)


def _info(id_: str, check: str, value: str) -> CheckRow:
    return CheckRow(id_, check, value, "INFO")


def _list(items: Sequence, fmt) -> str:
    return ", ".join(fmt(x) for x in items) or "none"


class MeterVideoChecks(VideoChecks):
    """Audio (`AU-n`), picture (`VI-n`), motion (`MO-n`) and subtitle (`TX-n`) rows with the IDs and wording of the `review-video` rubric; every threshold comes from
    the injected `ReviewProfile` and every reading from the injected `MediaMeter`. It measures; a person judges the rows marked `REVIEW`.

    >>> MeterVideoChecks.rows.__name__
    'rows'
    """

    def __init__(self, meter: MediaMeter, profile: ReviewProfile | None = None, reporter=None) -> None:
        self._meter, self._p, self._reporter = meter, profile or ReviewProfile(), reporter

    def rows(self, path: Path, seconds: float, fps: float, cues: Sequence[SubtitleLine] | None = None) -> list[CheckRow]:
        if not fps > 0:
            raise VidkitError(f"the frame rate read from the file is {fps:g}", file=str(path), fix="check that the file has a video stream with a frame rate")
        if self._reporter:
            self._reporter.info("- measuring video luma and motion...")
        mean, change = self._meter.luma(path)             # one pass over the frames serves the flash and the motion rows
        if self._reporter:
            self._reporter.info("- measuring audio loudness and silences...")
        out = self._audio(path, seconds) + self._picture(path, fps, mean) + self._motion(fps, change)
        return out + (self._text(cues, seconds) if cues is not None else [])

    def _audio(self, path: Path, seconds: float) -> list[CheckRow]:
        p, levels = self._p, self._meter.levels(path)
        silences = self._meter.silence(path, p.silence_seconds, p.silence_noise_db)
        lead = [end for start, end in silences if start < 0.1 and end is not None]
        onset = lead[0] if lead else 0.0
        inside = [s for s in silences if s[1] is not None and s[0] > 0.1 and s[1] < seconds - 0.1]
        on = levels.integrated
        if on is None and not silences:                       # nothing could be heard or measured: no audio stream, so the silence rows prove nothing
            return [_row("AU-1", f"Integrated loudness (LUFS) target {p.target_lufs:.0f} +/- {p.lufs_tolerance:.1f}", "no audio stream", False),
                    _row("AU-2", f"True peak <= {p.max_true_peak:.1f} dBTP (R 128)", "no audio stream", False), _info("AU-3", "Loudness range (LU), info", "no audio stream"),
                    _row("AU-5", f"First speech starts <= {p.first_speech:g} s (AX-1)", "no audio stream", False),
                    _row("AU-4", f"No silence >= {p.silence_seconds:g} s inside the speech (list: start-end s)", "no audio stream", False)]
        return [
            _row("AU-1", f"Integrated loudness (LUFS) target {p.target_lufs:.0f} +/- {p.lufs_tolerance:.1f}", str(on), on is not None and abs(on - p.target_lufs) <= p.lufs_tolerance),
            _row("AU-2", f"True peak <= {p.max_true_peak:.1f} dBTP (R 128)", str(levels.peak), levels.peak is not None and levels.peak <= p.max_true_peak),
            _info("AU-3", "Loudness range (LU), info", str(levels.range)),
            _row("AU-5", f"First speech starts <= {p.first_speech:g} s (AX-1)", f"{onset:.2f} s", onset <= p.first_speech, "REVIEW"),
            _row("AU-4", f"No silence >= {p.silence_seconds:g} s inside the speech (list: start-end s)",
                 _list(silences, lambda s: f"{s[0]:.1f}-" + (f"{s[1]:.1f}" if s[1] else "end")), not inside, "REVIEW"),
        ]

    def _picture(self, path: Path, fps: float, mean: Sequence[float]) -> list[CheckRow]:
        p = self._p
        black = self._meter.black(path, p.black_seconds, p.black_picture)
        freeze = self._meter.freeze(path, p.freeze_seconds, p.freeze_noise)
        swings, bad = flash_windows(mean, fps, p)
        return [
            _row("VI-1", f"No black frames >= {p.black_seconds:g} s", _list(black, lambda b: f"{b[0]:.1f}-{b[1]:.1f}"), not black),
            _row("VI-2", f"No frozen picture >= {p.freeze_seconds:g} s (the end card may freeze on purpose)",
                 _list(freeze, lambda f: f"{f[0]:.1f}+" + (f"{f[1]:.1f}" if f[1] is not None else "end")), not freeze, "REVIEW"),
            _row("VI-3", f"Flash screening: no >{p.flash_flips // 2} opposing luma swings in 1 s (not a WCAG test)", f"frames={len(mean)} swings={swings} windows={bad or 'none'}",
                 len(mean) > 0 and not bad),
        ]

    def _motion(self, fps: float, change: Sequence[float]) -> list[CheckRow]:
        p = self._p
        cut, per = cuts(change, fps, p), motion_per_second(change, fps)
        shots = sorted(b - a for a, b in zip([0.0] + cut, cut + [len(change) / fps]))
        ranked = sorted(per)
        top = sorted(sorted(range(len(per)), key=lambda k: -per[k])[:5])
        start, length = still_run(per, p)
        return [
            _info("MO-8", "Cuts and shot length (s): count, shortest, median (cadence, AX-3)",
                  f"{len(cut)} cuts, min {shots[0] if shots else 0:.1f}, median {shots[len(shots) // 2] if shots else 0:.1f}"),
            _info("MO-9", "Motion per second (mean luma change): median, p95, busiest seconds",
                  f"{ranked[len(ranked) // 2] if ranked else 0:.2f}, {ranked[int(len(ranked) * .95)] if ranked else 0:.2f}, {top}"),
            _row("MO-0", "Motion data read (frames with YDIF)", str(len(change)), len(change) > 0),
            _row("MO-10", "Longest near-static run (s): start s, length s (a hold is fine on a key detail, a dead picture is not)", f"{start} s, {length} s",
                 length < p.max_still_seconds, "REVIEW"),
        ]

    def _text(self, cues: Sequence[SubtitleLine], seconds: float) -> list[CheckRow]:
        p, bad = self._p, cue_problems(cues, self._p)
        last = cues[-1].end if cues else 0.0

        def none(x):
            return x or "none"
        return [
            _row("TX-1", f"Subtitle reading speed <= {p.max_chars_per_second:g} cps (SRC-195); this is the source SRT, the burned text is split further",
                 f"cues={len(cues)} over={none(bad['fast'])}", not bad["fast"], "REVIEW"),
            _row("TX-2", f"Subtitle line <= {p.max_line_chars} chars, <= {p.max_lines} lines", f"long={none(bad['long'])} lines>{p.max_lines}={none(bad['many'])}",
                 not bad["long"] and not bad["many"], "REVIEW"),
            _row("TX-3", f"Cue >= {p.min_cue_seconds:g} s, no overlap", f"short={none(bad['short'])} overlap={none(bad['overlap'])}", not bad["short"] and not bad["overlap"], "REVIEW"),
            _row("TX-4", "Last cue ends before the video ends", f"{last:.1f} vs {seconds:.1f}", bool(cues) and last <= seconds + 0.05),
        ]
