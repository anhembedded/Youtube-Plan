"""Runtime worker calculation and renderer selection (EPIC-016C)."""
from __future__ import annotations

import os

from vidkit.render import FrameSceneRenderer, MonotonicStopwatch, ParallelSceneRenderer, SceneRenderer

__all__ = ["available_cores", "renderer", "workers_for"]


def workers_for(cores: int, requested: int | None = None) -> int:
    """How many render processes to use (never fewer than one, EPIC-014C, EPIC-016F, D-076).

    Benchmark data from EPIC-016A demonstrates that draw workers are single-threaded CPU-bound,
    while ffmpeg encoder and parent IPC run concurrently. Leaving 1 core on <= 8 cores and 2 cores
    on > 8 cores keeps CPU utilization >= 85% without starving ffmpeg encoding or causing memory pressure.

    >>> (workers_for(8), workers_for(2), workers_for(1), workers_for(8, 3))
    (7, 1, 1, 3)
    """
    if requested is not None:
        return max(1, requested)
    if cores <= 2:
        return 1
    if cores <= 8:
        return cores - 1
    return cores - 2


def available_cores() -> int:
    """The cores this process may use, else the machine's count.

    >>> available_cores() >= 1
    True
    """
    return len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else (os.cpu_count() or 1)


def renderer(workers: int) -> SceneRenderer:
    """One process renders in order; more processes render chunks of frames at once.

    >>> type(renderer(1)).__name__, type(renderer(2)).__name__
    ('FrameSceneRenderer', 'ParallelSceneRenderer')
    """
    return FrameSceneRenderer(MonotonicStopwatch()) if workers <= 1 else ParallelSceneRenderer(MonotonicStopwatch(), workers)
