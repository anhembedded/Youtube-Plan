"""The estimate of a build's running time from earlier builds (D-191 3.7, D-195, VK-112)."""
from __future__ import annotations

from collections.abc import Mapping

from vidkit.core import Composition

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


class StandardRunEstimator(RunEstimator):
    """`history`: each phase of the latest build with the same quality, encoder and size, times the ratio of frames; `render and encode` also times the ratio of processes. With no such build the
    method is `none`: the build itself prints the time left once it has drawn part of the frames (`FrameSceneRenderer`, D-195).

    >>> StandardRunEstimator().estimate.__name__
    'estimate'
    """

    def estimate(self, built, quality: str, encoder: str, workers: int, history: RunHistory | None) -> RunEstimate:
        composition = built.scene.composition
        entry = history.latest(quality, encoder, size_text(composition)) if history is not None else None
        past = self._from_history(entry, composition.frames, workers) if entry else None
        return past or RunEstimate(None, "none")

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
