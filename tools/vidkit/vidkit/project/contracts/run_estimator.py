"""The abstract estimator of a build's running time (D-191 3.7, VK-112)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Mapping

from vidkit.core import Ctx
from vidkit.render import SceneRenderer

from ..models.run_estimate import RunEstimate
from .run_history import RunHistory

__all__ = ["RunEstimator"]


class RunEstimator(ABC):
    """Says before a build how long it will take.

    >>> sorted(RunEstimator.__abstractmethods__)
    ['estimate']
    """

    @abstractmethod
    def estimate(self, built, ctx: Ctx, renderer: SceneRenderer, quality: str, encoder: str, workers: int,
                 measured: Mapping[str, float], history: RunHistory | None) -> RunEstimate:
        """From `history` when it has a build with the same quality, encoder and size; else from a few frames drawn here (`sample`). `measured` holds the phases that already ran
        (`scene build`, `lint`). Writes no file and starts no motion render."""
