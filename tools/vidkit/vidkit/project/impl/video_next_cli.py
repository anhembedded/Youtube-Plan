"""The `video-next` command: where does a project stand and what is the next step (VK-55)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import MarkdownAssetRegister
from vidkit.audio import MarkdownScriptVoiceReader
from vidkit.core import VidkitError

from .file_next_step_advisor import FileNextStepAdvisor
from .file_project_checker import FileProjectChecker
from .json_build_manifest import JsonBuildManifest
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .system_clock import SystemClock
from .video_project_cli import _repo_root

__all__ = ["add_next_arguments", "run_video_next"]


def add_next_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-next`.

    >>> p = argparse.ArgumentParser(); add_next_arguments(p); p.parse_args(["some/folder"]).folder.name
    'folder'
    """
    parser.add_argument("folder", type=Path, help="a project folder (holds project.json) or a video folder (each of its produce/VP-* projects is described)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found above the folder)")


def run_video_next(args: argparse.Namespace) -> int:
    """Print, for each project, its stage and the next step with the command to run; return 0, or 1 when no project is found or a file cannot be read.

    >>> run_video_next.__name__
    'run_video_next'
    """
    try:
        repo = args.repo or _repo_root(args.folder)
        loader = JsonProjectLoader(repo)
        folders = [args.folder] if (Path(args.folder) / "project.json").is_file() else loader.find(args.folder)
        if not folders:
            raise VidkitError("no video project found", file=str(args.folder), fix="make one with `vidkit video-new <video folder>`")
        for folder in folders:
            project = loader.load(folder)
            pack = JsonNichePackLoader(repo).load(project.niche)
            reader = MarkdownScriptVoiceReader(pack.script.heading, pack.script.name_pattern, pack.script.column)
            advisor = FileNextStepAdvisor(FileProjectChecker(MarkdownAssetRegister(dropped=pack.script.dropped)), JsonBuildManifest(repo, SystemClock()), reader)
            step = advisor.advise(project)
            print(f"{project.id} {project.name}: {step.state}\n  NEXT: {step.message}" + (f"\n  RUN:  {step.command}" if step.command else ""))
    except VidkitError as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    return 0
