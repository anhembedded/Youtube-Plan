"""The `video-timeline` command: the seconds of every clip of `timeline.json` and the broken rules `TL-nn`, without drawing a frame (VK-169, D-211)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.timeline import EditTable

from .console_reporter import ConsoleReporter
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root
from .timeline_wiring import timeline_analyst

__all__ = ["add_timeline_arguments", "run_video_timeline"]


def add_timeline_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-timeline`.

    >>> p = argparse.ArgumentParser(); add_timeline_arguments(p); p.parse_args(["proj", "--json"]).json
    True
    """
    parser.add_argument("folder", type=Path, help="video project folder containing project.json with `inputs.timeline`")
    parser.add_argument("--repo", type=Path, default=None, help="repository root")
    add_json_argument(parser)


def run_video_timeline(args: argparse.Namespace, reporter=None) -> int:
    """Print the table of clips and the issues (`--json` key `timeline`); exit code 1 when a rule is broken or the file cannot be read.

    >>> run_video_timeline.__name__
    'run_video_timeline'
    """
    rep = reporter or ConsoleReporter()
    try:
        repo = args.repo or find_repo_root(args.folder)
        project = JsonProjectLoader(repo).load(args.folder)
        if not project.timeline:
            raise VidkitError("the project has no timeline", file=str(project.folder / "project.json"), fix="write `inputs.timeline` (and `inputs.register`) in project.json")
        spec, lengths, _, placed, issues = timeline_analyst(JsonNichePackLoader(repo).load(project.niche)).analyse(project)
        table = EditTable()
        if placed:
            rep.info(table.text(spec, placed, lengths, issues))
            rep.record_data("timeline", table.data(spec, placed, lengths, issues))
        else:
            rep.record_data("timeline", {"seconds": 0.0, "clips": [], "issues": [{"code": i.code, "pointer": i.pointer, "message": i.message, "fix": i.fix} for i in issues]})
        for i in issues:
            rep.error(f"{i.code} {i.pointer or '/'}: {i.message} - fix: {i.fix}")
            rep.record_error(f"{i.code}: {i.message}", str(project.script), None, None, i.fix, i.pointer or None)
        return 1 if issues else 0
    except VidkitError as e:
        rep.error(f"ERROR: {e}")
        rep.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None), getattr(e, "pointer", None))
        return 1
