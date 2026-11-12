"""The values of a video review: the thresholds, the readings and the rows of the report."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

__all__ = ["CheckRow", "Levels", "ReviewProfile", "Sheets", "SubtitleLine"]


@dataclass(frozen=True)
class ReviewProfile:
    """Every threshold of the video review, with the row of the rubric it comes from (`review-video` rubric). They are the channel's, not the tool's (D-076): a niche
    pack gives its own profile. The defaults are those of AMN-8 (CH-8: loudness; the rubric: the rest).

    >>> ReviewProfile().target_lufs
    -14.0
    """
    target_lufs: float = -14.0         # AU-1, CH-8
    lufs_tolerance: float = 1.0        # AU-1
    max_true_peak: float = -1.0        # AU-2, EBU R 128
    first_speech: float = 0.5          # AU-5, AX-1: speech begins within this many seconds
    silence_seconds: float = 0.8       # AU-4: a silence this long inside speech is reported
    silence_noise_db: float = -45.0    # AU-4: below this level is silence
    black_seconds: float = 0.1         # VI-1
    black_picture: float = 0.98        # VI-1: share of near-black pixels that makes a frame black
    freeze_seconds: float = 1.5        # VI-2
    freeze_noise: float = 0.001        # VI-2
    flash_swing: float = 0.10          # VI-3: a luma swing of this share of 255 counts
    flash_flips: int = 6               # VI-3: opposite swings in one second that are reported
    cut_jump: float = 25.0             # MO-8: a frame whose luma change is at least this after quiet frames is a cut
    cut_quiet: float = 10.0            # MO-8: the three frames before a cut change at most this much
    static_motion: float = 0.15        # MO-10: a second with less mean luma change than this is near-static
    max_still_seconds: int = 6         # MO-10: a near-static run of this many seconds or more is reported
    max_chars_per_second: float = 20.0  # TX-1, SRC-195
    max_line_chars: int = 42           # TX-2
    max_lines: int = 2                 # TX-2
    min_cue_seconds: float = 0.8       # TX-3

    def __post_init__(self) -> None:
        if self.lufs_tolerance < 0 or self.silence_seconds <= 0 or self.black_seconds <= 0 or self.freeze_seconds <= 0 or self.max_still_seconds < 1:
            raise ValueError("a review profile needs a non-negative loudness tolerance and positive durations")


@dataclass(frozen=True)
class Levels:
    """What the loudness meter read: integrated loudness in LUFS, loudness range in LU and the highest sample peak in dBFS (`None` when the meter could not read it).

    >>> Levels(-14.0, 6.0, -1.5).integrated
    -14.0
    """
    integrated: float | None
    range: float | None
    peak: float | None


@dataclass(frozen=True)
class SubtitleLine:
    """One subtitle cue as the review reads it: its seconds and its lines of text exactly as written.

    >>> SubtitleLine(0.0, 2.0, ("Hello",)).lines
    ('Hello',)
    """
    start: float
    end: float
    lines: tuple[str, ...]


@dataclass(frozen=True)
class CheckRow:
    """One row of the report: the check's ID, what it checks, what was measured and the verdict (`PASS`, `FLAG` outside the threshold, `REVIEW` needs a human
    look, `INFO` reported only).

    >>> CheckRow("VI-1", "No black frames", "none", "PASS").verdict
    'PASS'
    """
    id: str
    check: str
    value: str
    verdict: str
    detail: tuple[float, ...] = field(default=(), compare=False)


@dataclass(frozen=True)
class Sheets:
    """What a sheet maker wrote: the pages in order and the seconds that had no frame (a stream that ends before the file does), so a reader knows what is missing.

    >>> Sheets((Path("sheet_01.png"),), (99.0,)).skipped
    (99.0,)
    """
    pages: tuple[Path, ...]
    skipped: tuple[float, ...] = ()
