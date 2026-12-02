"""The abstract estimator of a build's running time (D-191 3.7, D-195, VK-112)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.run_estimate import RunEstimate
from .run_history import RunHistory

__all__ = ["RunEstimator"]


class RunEstimator(ABC):
    """Says before a build how long it will take, from earlier builds only (D-195: frames drawn as a sample were off by up to several times).

    >>> sorted(RunEstimator.__abstractmethods__)
    ['estimate']
    """

    @abstractmethod
    def estimate(self, built, quality: str, encoder: str, workers: int, history: RunHistory | None) -> RunEstimate:
        """From `history` when it has a build with the same quality, encoder and frame size (seconds of each phase, scaled); else a `RunEstimate` with method `none` and no
        seconds. Draws nothing, writes no file and starts no motion render."""
