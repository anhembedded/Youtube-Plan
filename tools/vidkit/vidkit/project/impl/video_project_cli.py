"""The `video-check` command: is the vidkit project of a video folder complete?"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import MarkdownAssetRegister
from vidkit.core import VidkitError
from vidkit.qa import Finding

from .file_project_checker import FileProjectChecker
from .json_build_manifest import JsonBuildManifest
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .system_clock import SystemClock
from ..models.niche_pack import ScriptTemplate

__all__ = ["add_video_arguments", "run_video_check"]


def add_video_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-check`.

    >>> p = argparse.ArgumentParser(); add_video_arguments(p); p.parse_args(["some/folder"]).folder.name
    'folder'
    """
    parser.add_argument("folder", type=Path, help="a project folder (holds project.json) or a video folder (its produce/VP-* projects are all checked)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found above the video folder)")


def _repo_root(video: Path) -> Path:
    for parent in [video.resolve(), *video.resolve().parents]:
        if (parent / ".git").exists():
            return parent
    raise VidkitError("no repository root found above the video folder", file=str(video), fix="pass --repo")


def _pack_findings(project, repo: Path) -> list:
    """A project whose niche has no readable pack still gets its other checks, with the template defaults and a finding that says so."""
    try:
        JsonNichePackLoader(repo).load(project.niche)
    except VidkitError as e:
        return [Finding("NICHE-PACK", str(e), project.name, None, severity="warning")]
    return []


def run_video_check(args: argparse.Namespace) -> int:
    """Check one project, or every project of a video (its inputs, its asset register and, when it was built, whether the build manifest still matches the inputs, VK-31); print the findings and return the exit code (0 when all are complete).

    >>> run_video_check.__name__
    'run_video_check'
    """
    try:
        repo = args.repo or _repo_root(args.folder)
        loader = JsonProjectLoader(repo)
        folders = [args.folder] if (Path(args.folder) / "project.json").is_file() else loader.find(args.folder)
        if not folders:
            raise VidkitError("no video project found", file=str(args.folder), fix="create produce/VP-nnn_<name>/project.json in the video folder")
        worst = 0
        for folder in folders:
            project = loader.load(folder)
            findings = _pack_findings(project, repo)
            dropped = ScriptTemplate().dropped if findings else JsonNichePackLoader(repo).load(project.niche).script.dropped
            findings = findings + FileProjectChecker(MarkdownAssetRegister(dropped=dropped)).check(project) + JsonBuildManifest(repo, SystemClock()).check(project)
            for f in findings:
                print(f"{f.severity.upper()} {f.code}: {f.message}")
            print(f"{project.id} {project.name}: {'complete' if not findings else str(len(findings)) + ' problem(s)'}")
            worst = max(worst, 1 if any(f.severity == "error" for f in findings) else 0)
    except VidkitError as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    return worst
