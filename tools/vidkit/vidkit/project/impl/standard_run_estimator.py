"""The estimate of a build's running time, from past builds or from a few drawn frames (D-191 3.7, VK-112)."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.core import Composition, Ctx
from vidkit.render import SceneRenderer, Stopwatch

from ..contracts.run_estimator import RunEstimator
from ..contracts.run_history import RunHistory
from ..models.run_estimate import RunEstimate

__all__ = ["StandardRunEstimator", "size_text"]

PHASE_ORDER = ("scene build", "lint", "motion render", "audio mix", "render and encode")


def size_text(composition: Composition) -> str:
    """The frame size as `WxH`, the form kept in the history.

    >>> from vidkit.core import Composition
    >>> size_text(Composition(270, 480, 30, 1.0))
    '270x480'
    """
    return f"{composition.width}x{composition.height}"


def _one_thread_for_pictures() -> None:
    """OpenCV, when installed, works on one thread here, as each render process does: a process that has used OpenCV threads and then forks leaves its children stuck, and the frame workers fork after this estimate."""
    try:
        import cv2
    except ImportError:
        return
    cv2.setNumThreads(1)


class StandardRunEstimator(RunEstimator):
    """`history`: each phase of the latest build with the same quality, encoder and size, times the ratio of frames; `render and encode` also times the ratio of processes. `sample`: `samples` frames
    that no motion layer covers, spread over the video and drawn one by one in this process.

    >>> from vidkit.render import MonotonicStopwatch
    >>> StandardRunEstimator(MonotonicStopwatch()).estimate.__name__
    'estimate'
    """

    def __init__(self, stopwatch: Stopwatch, samples: int = 3) -> None:
        self._watch, self._samples = stopwatch, samples

    def estimate(self, built, ctx: Ctx, renderer: SceneRenderer, quality: str, encoder: str, workers: int,
                 measured: Mapping[str, float], history: RunHistory | None) -> RunEstimate:
        composition = built.scene.composition
        entry = history.latest(quality, encoder, size_text(composition)) if history is not None else None
        past = self._from_history(entry, composition.frames, workers) if entry else None
        return past or self._from_sample(built, ctx, renderer, workers, measured)

    @staticmethod
    def _from_history(entry: Mapping[str, object], frames: int, workers: int) -> RunEstimate | None:
        before, old_workers, phases = entry.get("frames"), entry.get("workers"), entry.get("phases")
        if not isinstance(before, int) or before < 1 or not isinstance(old_workers, int) or old_workers < 1 or not isinstance(phases, dict):
            return None
        parts = {}
        for name, seconds in phases.items():
            if isinstance(seconds, (int, float)):
                parts[name] = seconds * frames / before * (old_workers / workers if name == "render and encode" else 1.0)
        ordered = tuple((name, parts[name]) for name in (*PHASE_ORDER, *sorted(set(parts) - set(PHASE_ORDER))) if name in parts)
        return RunEstimate(sum(v for _, v in ordered), "history", ordered) if ordered else None

    def _from_sample(self, built, ctx: Ctx, renderer: SceneRenderer, workers: int, measured: Mapping[str, float]) -> RunEstimate:
        scene = built.scene
        free = self._frames_without_motion(scene)
        mean = self._mean_frame_seconds(scene, ctx, renderer, free)
        render = None if mean is None else mean * scene.composition.frames / workers
        values = {"scene build": measured.get("scene build"), "lint": measured.get("lint"), "motion render": None, "audio mix": None, "render and encode": render}
        parts = tuple((name, values[name]) for name in PHASE_ORDER if name not in ("scene build", "lint") or values[name] is not None)
        return RunEstimate(sum(v for _, v in parts if v is not None), "sample", parts)

    @staticmethod
    def _frames_without_motion(scene) -> list[int]:
        """The frames no layer with footage (motion graphics or clips) covers: drawing those starts no motion render."""
        composition, windows = scene.composition, []
        for placed in scene.placed_layers():
            if placed.layer.footage_clips():
                windows.append((placed.offset / composition.fps + placed.layer.span[0], placed.offset / composition.fps + placed.layer.span[1]))
        return [i for i in range(composition.frames) if not any(a <= composition.time_of(i) < b for a, b in windows)]

    def _mean_frame_seconds(self, scene, ctx: Ctx, renderer: SceneRenderer, free: list[int]) -> float | None:
        if not free:
            return None
        _one_thread_for_pictures()
        count = min(self._samples, len(free))
        picks = [free[int((k + 0.5) * len(free) / count)] for k in range(count)]
        total = 0.0
        for i in picks:
            started = self._watch.seconds()
            renderer.frame(scene, i, ctx)
            total += self._watch.seconds() - started
        return total / count
