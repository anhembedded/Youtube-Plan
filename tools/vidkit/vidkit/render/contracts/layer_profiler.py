"""The abstract profiler for measuring layer drawing and frame conversions."""
from __future__ import annotations

from abc import ABC, abstractmethod

__all__ = ["LayerProfiler"]


class LayerProfiler(ABC):
    """Collects timing measurements for layers, frames, and pixel conversions.

    >>> sorted(LayerProfiler.__abstractmethods__)
    ['frame_timings', 'layer_timings', 'record_convert', 'record_frame', 'record_layer']
    """

    @abstractmethod
    def record_layer(self, layer_name: str, seconds: float) -> None:
        """Records the time taken by one layer draw call."""

    @abstractmethod
    def record_frame(self, frame_index: int, seconds: float) -> None:
        """Records total frame generation duration."""

    @abstractmethod
    def record_convert(self, seconds: float) -> None:
        """Records duration for converting frame to RGB bytes."""

    @abstractmethod
    def layer_timings(self) -> dict[str, dict[str, float]]:
        """Returns aggregated timings per layer name (calls, total_s, avg_ms, pct)."""

    @abstractmethod
    def frame_timings(self) -> dict[str, float]:
        """Returns summary statistics for frames (count, total_s, avg_ms, fps, convert_s, convert_avg_ms)."""
