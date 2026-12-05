"""Command contract for rendering AMN-15 presentation frames and booklets (VK-173, VK-174)."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path


class PresentationCommand(ABC):
    """Render ``TPL-01..08``, ``PL-01``, and ``BK-01..06`` from ``episode-learning.json``.

    >>> PresentationCommand.__name__
    'PresentationCommand'
    """

    @abstractmethod
    def run(
        self,
        episode_json: Path,
        assets_root: Path,
        out_dir: Path,
        video_size: tuple[int, int],
        booklet_size: tuple[int, int],
        strict_production: bool = True,
    ) -> dict[str, object]:
        """Execute rendering and return output summary paths."""


__all__ = ["PresentationCommand"]
