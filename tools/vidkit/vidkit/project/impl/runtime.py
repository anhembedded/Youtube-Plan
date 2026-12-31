"""Runtime worker calculation and renderer selection (EPIC-016C)."""
from __future__ import annotations

import os

from vidkit.render import FrameSceneRenderer, MonotonicStopwatch, ParallelSceneRenderer, SceneRenderer
from vidkit.runtime import ResourceBroker, WorkloadSpec

__all__ = ["available_cores", "renderer", "workers_for"]


def workers_for(cores: int, requested: int | None = None, broker: ResourceBroker | None = None) -> int:
    """How many render processes to use (never fewer than one, default capped at 4 cores per owner directive).

    >>> (workers_for(8), workers_for(2), workers_for(1), workers_for(8, 3))
    (4, 1, 1, 3)
    """
    if requested is not None:
        return max(1, requested)
    if broker is not None:
        return broker.allocate(WorkloadSpec("video_render", 120 * 2**20, 35 * 2**20, max_workers_cap=4)).workers
    if cores <= 2:
        return 1
    return min(4, cores - 1)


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
