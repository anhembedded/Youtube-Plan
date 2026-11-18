"""The `video-bench` command: reproducible benchmark and baseline measurement (EPIC-016A)."""
from __future__ import annotations

import argparse
import dataclasses
import json
import os
import platform
import sys
from pathlib import Path

from vidkit.media import EncodeProfile
from vidkit.render import MonotonicStopwatch, StandardBenchmarkRunner, StandardSceneInstrumenter

from ..contracts.commands import BenchCommand
from ..models.options import BenchOptions
from .encoder_choice import add_encoder_argument, make_encoder
from .json_project_loader import JsonProjectLoader
from .render_adapters import add_acceleration_argument
from .repo_root import find_repo_root
from .video_build_cli import compose_video, load_pack

__all__ = ["StandardBenchCommand", "add_bench_arguments", "run_video_bench"]


def add_bench_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-bench`.

    >>> p = argparse.ArgumentParser(); add_bench_arguments(p); p.parse_args(["f"]).every_k
    1
    """
    parser.add_argument("folder", type=Path, help="the project folder (holds project.json and scenes.json)")
    parser.add_argument("--workers", type=int, default=None, help="processes for full render (default: machine sizing)")
    parser.add_argument("--sweep-workers", type=str, default=None, help="comma-separated worker counts to sweep (e.g. 1,2,3,4,6)")
    parser.add_argument("--every-k", type=int, default=1, help="sample every k-th frame during profile (default: 1)")
    parser.add_argument("--override-size", type=str, default=None, help="override resolution WxH (e.g. 1080x1920)")
    parser.add_argument("--override-fps", type=int, default=None, help="override frame rate (e.g. 30)")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="output format (default: markdown)")
    parser.add_argument("--json-out", type=Path, default=None, help="optional path to save JSON results")
    parser.add_argument("--profile-only", action="store_true", help="run frame & layer profile only, skip full render")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root")
    add_encoder_argument(parser)
    add_acceleration_argument(parser)


def _parse_size(text: str | None) -> tuple[int, int] | None:
    if not text:
        return None
    parts = text.lower().split("x")
    if len(parts) != 2:
        raise ValueError(f"invalid size '{text}', expected WxH (e.g. 1080x1920)")
    return int(parts[0]), int(parts[1])


def _format_markdown(project, profile_res: dict, sweep_res: list[dict]) -> str:
    lines = [
        f"# Benchmark Report: {project.name} ({project.id})",
        "",
        f"- **Resolution:** {project.width} × {project.height}",
        f"- **FPS:** {project.fps}",
        f"- **Total frames:** {profile_res['frames_total']} ({profile_res['frames_total'] / project.fps:.2f} s)",
        f"- **Machine:** {os.cpu_count()} cores ({platform.processor() or platform.machine()})",
        f"- **Sample rate:** Every {profile_res['every_k']} frame(s) ({profile_res['frames_sampled']} frames sampled)",
        "",
        "## 1. Single-process Frame & Layer Drawing",
        "",
        "| Layer / Stage | Calls | Total time (s) | Avg ms / call | % of draw time |",
        "| :--- | :---: | :---: | :---: | :---: |",
    ]
    for name, stats in profile_res["layers"].items():
        lines.append(f"| `{name}` | {int(stats['calls'])} | {stats['total_s']:.3f} | {stats['avg_ms']:.1f} | {stats['pct']:.1f} % |")
    lines.extend([
        f"| **Total Frame Draw** | {profile_res['frames_sampled']} | {profile_res['draw_total_s']:.3f} | {profile_res['draw_avg_ms']:.1f} | 100.0 % |",
        f"| **RGB + Bytes Convert** | {profile_res['frames_sampled']} | {profile_res['convert_total_s']:.3f} | {profile_res['convert_avg_ms']:.1f} | — |",
        "",
    ])
    if sweep_res:
        lines.extend([
            "## 2. Multi-process Render Scaling",
            "",
            "| Workers | Elapsed (s) | ms / frame | fps | Speedup | Efficiency | Parent CPU % |",
            "| :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
        ])
        for r in sweep_res:
            lines.append(f"| {r['workers']} | {r['elapsed_s']:.2f} | {r['ms_per_frame']:.1f} | {r['fps']:.1f} | {r.get('speedup', 1.0):.2f}x | {r.get('efficiency_pct', 100.0):.1f} % | {r['parent_cpu_pct']:.1f} % |")
    return "\n".join(lines)


def _execute_bench(project, pack, args, workers: int) -> dict:
    built, ctx, _ = compose_video(project, pack, accel=getattr(args, "accel", "auto"))
    runner = StandardBenchmarkRunner(MonotonicStopwatch(), StandardSceneInstrumenter())
    profile_data = runner.profile_frames(built.scene, ctx, every_k=args.every_k)
    sweep_data: list[dict] = []
    if not args.profile_only:
        if args.sweep_workers:
            w_list = tuple(int(x.strip()) for x in args.sweep_workers.split(","))
        else:
            w_list = (1, workers) if workers > 1 else (1,)
        sweep_data = runner.sweep_workers(built.scene, ctx, w_list, lambda: make_encoder(args, EncodeProfile.sample()))
    return {"profile": profile_data, "sweep": sweep_data}


class StandardBenchCommand(BenchCommand):
    """Runs single-process profile and multi-process render benchmark for a project (EPIC-016C)."""

    def __init__(self, project_loader, pack_loader, reporter, repo_finder=find_repo_root) -> None:
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._reporter = reporter
        self._repo_finder = repo_finder

    def run(self, options: BenchOptions) -> int:
        """Run benchmark with typed options."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            project = self._project_loader.load(options.folder)
            size = _parse_size(options.override_size)
            if size:
                project = dataclasses.replace(project, width=size[0], height=size[1])
            if options.override_fps:
                project = dataclasses.replace(project, fps=options.override_fps)
            pack = self._pack_loader.load(project.niche)
            res = _execute_bench(project, pack, options, options.workers or 1)
            if options.format == "json":
                self._reporter.info(json.dumps(res, indent=2))
            else:
                self._reporter.info(_format_markdown(project, res["profile"], res["sweep"]))
            if options.json_out:
                Path(options.json_out).write_text(json.dumps(res, indent=2), encoding="utf-8")
            return 0
        except Exception as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 1


def run_video_bench(args: argparse.Namespace, workers: int | None = None) -> int:
    """Runs single-process profile and multi-process render benchmark for a project.

    >>> run_video_bench.__name__
    'run_video_bench'
    """
    from .command_wiring import CommandWiring
    from ..models.options import BenchOptions
    opts = BenchOptions(
        folder=args.folder,
        workers=workers if workers is not None else getattr(args, "workers", None),
        sweep_workers=getattr(args, "sweep_workers", None),
        every_k=getattr(args, "every_k", 1),
        override_size=getattr(args, "override_size", None),
        override_fps=getattr(args, "override_fps", None),
        format=getattr(args, "format", "markdown"),
        json_out=getattr(args, "json_out", None),
        profile_only=getattr(args, "profile_only", False),
        repo=getattr(args, "repo", None),
        encoder=getattr(args, "encoder", "auto"),
        accel=getattr(args, "accel", "auto"),
    )
    return CommandWiring.create(repo_root=opts.repo).bench_command(workers=opts.workers).run(opts)
