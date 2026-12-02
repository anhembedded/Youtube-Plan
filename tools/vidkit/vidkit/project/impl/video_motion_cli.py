"""The `video-motion` command: numerical motion report per scene (VK-125, D-197)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.core import Ctx, PillowTextRenderer, Theme, VidkitError
from vidkit.qa import DefaultMotionAnalyzer

from .command_wiring import CommandWiring
from .console_reporter import ConsoleReporter
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root

__all__ = ["add_motion_arguments", "run_video_motion"]


def add_motion_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-motion`.

    >>> p = argparse.ArgumentParser(); add_motion_arguments(p); p.parse_args(["proj", "--json"]).json
    True
    """
    parser.add_argument("folder", type=Path, help="video project folder containing project.json")
    parser.add_argument("--repo", type=Path, default=None, help="repository root")
    parser.add_argument("--scene", nargs="*", default=None, help="filter to specific scene names")
    add_json_argument(parser)


def run_video_motion(args: argparse.Namespace, reporter=None) -> int:
    """Analyze motion across scenes and emit numerical metrics (`--json` key `motion`).

    >>> run_video_motion.__name__
    'run_video_motion'
    """
    rep = reporter or ConsoleReporter()
    try:
        repo = find_repo_root(args.folder, args.repo)
        proj = JsonProjectLoader().load(args.folder)
        pack = JsonNichePackLoader(repo).load(proj.niche)
        built = CommandWiring.create(repo, reporter=rep).build(proj, pack)
        ctx = Ctx(Theme(), None, rep, PillowTextRenderer())
        rows = DefaultMotionAnalyzer().analyze(built.scene, ctx)
        if args.scene:
            wanted = set(args.scene)
            missing = wanted - {r["name"] for r in rows}
            if missing:
                raise VidkitError(f"unknown scene(s): {sorted(missing)}", file=str(args.folder), fix="pass valid scene names")
            rows = [r for r in rows if r["name"] in wanted]
        for r in rows:
            rep.info(f"{r['name']}: max_speed={r['max_speed_px_s']} px/s  still={r['still_seconds']}s  pan={r['pan_px']}px  blur={r['blur_active']}")
        rep.record_data("motion", {"scenes": rows})
        return 0
    except VidkitError as e:
        rep.error(f"ERROR: {e}")
        rep.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None), getattr(e, "pointer", None))
        return 1
