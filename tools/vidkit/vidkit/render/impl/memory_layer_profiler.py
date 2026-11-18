"""In-memory collection of layer and frame timing measurements."""
from __future__ import annotations

from ..contracts.layer_profiler import LayerProfiler

__all__ = ["MemoryLayerProfiler"]


class MemoryLayerProfiler(LayerProfiler):
    """Accumulates draw and convert times in memory and produces breakdown tables.

    >>> p = MemoryLayerProfiler()
    >>> p.record_layer("ImageLayer", 0.01)
    >>> p.record_frame(0, 0.015)
    >>> p.record_convert(0.002)
    >>> "ImageLayer" in p.layer_timings()
    True
    """

    def __init__(self) -> None:
        self._layers: dict[str, list[float]] = {}
        self._frames: list[float] = []
        self._converts: list[float] = []

    def record_layer(self, layer_name: str, seconds: float) -> None:
        if layer_name not in self._layers:
            self._layers[layer_name] = []
        self._layers[layer_name].append(seconds)

    def record_frame(self, frame_index: int, seconds: float) -> None:
        self._frames.append(seconds)

    def record_convert(self, seconds: float) -> None:
        self._converts.append(seconds)

    def layer_timings(self) -> dict[str, dict[str, float]]:
        total_layer_time = sum(sum(vals) for vals in self._layers.values())
        out: dict[str, dict[str, float]] = {}
        for name, vals in sorted(self._layers.items(), key=lambda item: sum(item[1]), reverse=True):
            tot = sum(vals)
            calls = len(vals)
            avg_ms = (tot / calls * 1000.0) if calls > 0 else 0.0
            pct = (tot / total_layer_time * 100.0) if total_layer_time > 0 else 0.0
            out[name] = {
                "calls": float(calls),
                "total_s": tot,
                "avg_ms": avg_ms,
                "pct": pct,
            }
        return out

    def frame_timings(self) -> dict[str, float]:
        n = len(self._frames)
        total_frame_s = sum(self._frames)
        total_conv_s = sum(self._converts)
        return {
            "frames": float(n),
            "total_s": total_frame_s,
            "avg_ms": (total_frame_s / n * 1000.0) if n > 0 else 0.0,
            "fps": (n / total_frame_s) if total_frame_s > 0 else 0.0,
            "convert_total_s": total_conv_s,
            "convert_avg_ms": (total_conv_s / len(self._converts) * 1000.0) if self._converts else 0.0,
        }
