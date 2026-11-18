"""The abstract benchmark runner for video projects."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Callable
from pathlib import Path

from vidkit.core import Ctx
from vidkit.scene import Scene

from .encoder import Encoder

__all__ = ["BenchmarkRunner"]


class BenchmarkRunner(ABC):
    """Measures single-process frame/layer drawing and multi-process render scaling.

    >>> sorted(BenchmarkRunner.__abstractmethods__)
    ['profile_frames', 'render_benchmark', 'sweep_workers']
    """

    @abstractmethod
    def profile_frames(self, scene: Scene, ctx: Ctx, every_k: int = 1) -> dict:
        """Profiles single-process frame and layer drawing for a scene."""

    @abstractmethod
    def render_benchmark(self, scene: Scene, ctx: Ctx, workers: int, encoder: Encoder, audio: Path | None = None) -> dict:
        """Measures full render and encode performance with the given worker count."""

    @abstractmethod
    def sweep_workers(self, scene: Scene, ctx: Ctx, workers_list: tuple[int, ...], encoder_factory: Callable[[], Encoder], audio: Path | None = None) -> list[dict]:
        """Runs a sequence of render benchmarks across different worker counts."""
