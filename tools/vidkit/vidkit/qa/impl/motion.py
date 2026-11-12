"""Stateless readings of the luma series of a video: cuts, motion per second, the longest still run, flashes."""
from __future__ import annotations

from collections.abc import Sequence

from ..models.review import ReviewProfile

__all__ = ["cuts", "flash_windows", "motion_per_second", "still_run"]


def cuts(change: Sequence[float], fps: float, profile: ReviewProfile) -> list[float]:
    """The seconds of the cuts: a frame whose luma change is at least `cut_jump` after three frames that changed at most `cut_quiet` (a cross-fade is not a cut).

    >>> cuts([0, 0, 0, 0, 40, 0], 10.0, ReviewProfile())
    [0.4]
    """
    return [i / fps for i in range(3, len(change)) if change[i] >= profile.cut_jump and max(change[i - 3:i]) <= profile.cut_quiet]


def motion_per_second(change: Sequence[float], fps: float) -> list[float]:
    """The mean luma change of each whole second (a trailing part of a second is left out).

    >>> motion_per_second([1.0, 3.0, 0.0, 0.0], 2.0)
    [2.0, 0.0]
    """
    n = int(fps)
    return [sum(change[k:k + n]) / n for k in range(0, len(change) - n + 1, n)]


def still_run(per_second: Sequence[float], profile: ReviewProfile) -> tuple[int, int]:
    """`(first second, length in seconds)` of the longest run of seconds with less motion than `static_motion`; `(0, 0)` when there is none. A tie keeps the first.

    >>> still_run([1.0, 0.0, 0.0, 1.0, 0.0], ReviewProfile())
    (1, 2)
    """
    best, best_start, run, start = 0, 0, 0, 0
    for k, v in enumerate(per_second):
        if v < profile.static_motion:
            start = k if run == 0 else start
            run += 1
            if run > best:
                best, best_start = run, start
        else:
            run = 0
    return best_start, best


def flash_windows(mean_luma: Sequence[float], fps: float, profile: ReviewProfile) -> tuple[int, list[float]]:
    """`(number of big swings, start seconds of one-second windows with `flash_flips` or more opposite swings)`. A screening of the whole-frame mean only: a local
    flash is missed and a pass is not a conformance test.

    >>> flash_windows([0, 255, 0, 255, 0, 255, 0, 255], 8.0, ReviewProfile(flash_flips=3))
    (7, [0.12, 0.25, 0.38, 0.5])
    """
    limit = profile.flash_swing * 255
    swings = [(i / fps, 1 if mean_luma[i] > mean_luma[i - 1] else -1) for i in range(1, len(mean_luma)) if abs(mean_luma[i] - mean_luma[i - 1]) >= limit]
    bad = []
    for t, _ in swings:
        window = [s for s in swings if t <= s[0] < t + 1.0]
        if sum(1 for a, b in zip(window, window[1:]) if a[1] != b[1]) >= profile.flash_flips:
            bad.append(round(t, 2))
    return len(swings), bad
