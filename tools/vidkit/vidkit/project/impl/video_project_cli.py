"""The `video-check` command: is the vidkit project of a video folder complete?"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import MarkdownAssetRegister
from vidkit.core import VidkitError

from .file_project_checker import FileProjectChecker
from .json_project_loader import JsonProjectLoader

__all__ = ["add_video_arguments", "run_video_check"]

# Words of this repo's script template: dropped rows begin with the Vietnamese or English marker (D-076: a niche that words them differently passes its own).
DROPPED = ("bỏ", "dropped")


def add_video_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-check`.

    >>> p = argparse.ArgumentParser(); add_video_arguments(p); p.parse_args(["some/folder"]).video.name
    'folder'
    """
    parser.add_argument("video", type=Path, help="the video folder (it holds vidkit/project.json)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found above the video folder)")


def _repo_root(video: Path) -> Path:
    for parent in [video.resolve(), *video.resolve().parents]:
        if (parent / ".git").exists():
            return parent
    raise VidkitError("no repository root found above the video folder", file=str(video), fix="pass --repo")


def run_video_check(args: argparse.Namespace) -> int:
    """Load the project, check it, print the findings and return the exit code (0 when complete).

    >>> run_video_check.__name__
    'run_video_check'
    """
    try:
        repo = args.repo or _repo_root(args.video)
        project = JsonProjectLoader(repo).load(args.video)
        findings = FileProjectChecker(MarkdownAssetRegister(dropped=DROPPED)).check(project)
    except VidkitError as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    for f in findings:
        print(f"{f.severity.upper()} {f.code}: {f.message}")
    print(f"{project.name}: {'complete' if not findings else str(len(findings)) + ' problem(s)'}")
    return 1 if any(f.severity == "error" for f in findings) else 0
