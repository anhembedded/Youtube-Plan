"""Benchmark runner implementation for profiling and render measurement."""
from __future__ import annotations

import os
import tempfile
import time
from collections.abc import Callable
from pathlib import Path

from vidkit.core import Ctx
from vidkit.scene import Scene

from ..contracts.benchmark_runner import BenchmarkRunner
from ..contracts.encoder import Encoder
from ..contracts.scene_instrumenter import SceneInstrumenter
from ..contracts.stopwatch import Stopwatch
from .frame_scene_renderer import FrameSceneRenderer
from .memory_layer_profiler import MemoryLayerProfiler
from .parallel_scene_renderer import ParallelSceneRenderer

__all__ = ["StandardBenchmarkRunner"]


class StandardBenchmarkRunner(BenchmarkRunner):
    """Executes profiling and render scaling benchmarks against a scene.

    >>> from vidkit.core import Composition, Ctx, PillowCanvasFactory, Theme
    >>> from vidkit.scene import LayeredScene
    >>> from vidkit.render import MonotonicStopwatch, StandardSceneInstrumenter
    >>> s = LayeredScene("sc", Composition(4, 4, 30, 0.1), ())
    >>> runner = StandardBenchmarkRunner(MonotonicStopwatch(), StandardSceneInstrumenter())
    >>> res = runner.profile_frames(s, Ctx(Theme(), None, None, None, PillowCanvasFactory()))
    >>> res["frames_total"]
    3
    """

    def __init__(self, stopwatch: Stopwatch, instrumenter: SceneInstrumenter) -> None:
        self._watch = stopwatch
        self._instrumenter = instrumenter

    def profile_frames(self, scene: Scene, ctx: Ctx, every_k: int = 1) -> dict:
        profiler = MemoryLayerProfiler()
        timed_scene = self._instrumenter.instrument(scene, self._watch, profiler)
        total = scene.composition.frames
        step = max(1, every_k)
        sampled = 0
        for i in range(0, total, step):
            t = scene.composition.time_of(i)
            t_f0 = self._watch.seconds()
            frame = timed_scene.frame(t, ctx)
            dt_f = self._watch.seconds() - t_f0
            profiler.record_frame(i, dt_f)

            t_c0 = self._watch.seconds()
            _ = frame.convert("RGB").tobytes()
            dt_c = self._watch.seconds() - t_c0
            profiler.record_convert(dt_c)
            sampled += 1

        stats = profiler.frame_timings()
        draw_avg = stats["avg_ms"]
        conv_avg = stats["convert_avg_ms"]
        return {
            "frames_total": total,
            "frames_sampled": sampled,
            "every_k": step,
            "draw_avg_ms": draw_avg,
            "draw_total_s": stats["total_s"],
            "draw_fps": stats["fps"],
            "convert_avg_ms": conv_avg,
            "convert_total_s": stats["convert_total_s"],
            "estimated_single_process_total_s": (draw_avg / 1000.0) * total,
            "layers": profiler.layer_timings(),
        }

    def _renderer_for(self, workers: int):
        return FrameSceneRenderer(self._watch) if workers <= 1 else ParallelSceneRenderer(self._watch, workers)

    def _cores(self) -> int:
        return len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else (os.cpu_count() or 1)

    def render_benchmark(self, scene: Scene, ctx: Ctx, workers: int, encoder: Encoder, audio: Path | None = None) -> dict:
        total = scene.composition.frames
        with tempfile.TemporaryDirectory() as tmp_dir:
            out_file = Path(tmp_dir) / "bench.mkv"
            t_cpu_0 = time.process_time()
            t_wall_0 = self._watch.seconds()
            self._renderer_for(workers).render(scene, ctx, encoder, audio, out_file)
            elapsed_s = max(self._watch.seconds() - t_wall_0, 1e-9)
            parent_cpu_s = time.process_time() - t_cpu_0

        cores = self._cores()
        parent_cpu_pct = (parent_cpu_s / elapsed_s / cores) * 100.0
        return {
            "workers": workers,
            "frames": total,
            "elapsed_s": elapsed_s,
            "ms_per_frame": (elapsed_s / total) * 1000.0,
            "fps": total / elapsed_s,
            "parent_cpu_s": parent_cpu_s,
            "parent_cpu_pct": parent_cpu_pct,
            "cores": cores,
        }

    def sweep_workers(self, scene: Scene, ctx: Ctx, workers_list: tuple[int, ...], encoder_factory: Callable[[], Encoder], audio: Path | None = None) -> list[dict]:
        results: list[dict] = []
        base_elapsed: float | None = None
        for w in workers_list:
            res = self.render_benchmark(scene, ctx, w, encoder_factory(), audio)
            if base_elapsed is None:
                base_elapsed = res["elapsed_s"]
            speedup = (base_elapsed / res["elapsed_s"]) if res["elapsed_s"] > 0 else 1.0
            res["speedup"] = speedup
            res["efficiency_pct"] = (speedup / w * 100.0) if w > 0 else 0.0
            results.append(res)
        return results
