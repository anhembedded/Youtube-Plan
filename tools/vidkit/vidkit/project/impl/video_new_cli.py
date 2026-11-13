"""The `video-new` command: make the folder of a new video project in one step (VK-53)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.core import VidkitError

from .file_project_scaffolder import FileProjectScaffolder
from ..models.scaffold import ScaffoldRequest

__all__ = ["add_new_arguments", "run_video_new"]


def add_new_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-new`.

    >>> p = argparse.ArgumentParser(); add_new_arguments(p); p.parse_args(["v", "--lang", "vi"]).lang
    'vi'
    """
    parser.add_argument("video", type=Path, help="the video folder, Docs/Niches/<niche>_<name>/Videos/<topic>-<year>")
    parser.add_argument("--lang", default="en", help="language code of this project (default: en)")
    parser.add_argument("--niche", default=None, help="the niche name (default: read from the folder)")
    parser.add_argument("--size", default="1080x1920", help="frame size WIDTHxHEIGHT of the project")
    parser.add_argument("--fps", type=int, default=30, help="frames per second of the new project (default: 30)")
    parser.add_argument("--script", default=None, help="the script file, from the video folder (default: by convention)")
    parser.add_argument("--voice", default=None, help="the voice file, from the video folder (default: by convention)")
    parser.add_argument("--subtitles", default=None, help="the subtitle file, from the video folder (default: by convention)")
    parser.add_argument("--like", type=Path, default=None, help="a project folder to share its scenes.json with: this project is a second language of the same video")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")


def run_video_new(args: argparse.Namespace) -> int:
    """Make `produce/VP-nnn_<lang>/` with its files and say what to do next.

    >>> run_video_new.__name__
    'run_video_new'
    """
    from .video_project_cli import _repo_root
    try:
        width, _, height = args.size.partition("x")
        if not (width.isdigit() and height.isdigit()):
            raise VidkitError(f"the size {args.size!r} is not WIDTHxHEIGHT", fix="write it like 1080x1920")
        request = ScaffoldRequest(args.video, args.lang, args.niche or "", int(width), int(height), args.fps, args.script, args.voice, args.subtitles, scenes_from=args.like)
        made = FileProjectScaffolder(args.repo or _repo_root(args.video)).create(request)
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    for path in made:
        print(f"made {path}")
    print(f"next: write the inputs it names, then `python3 -m vidkit video-check {made[0].parent}`; guide: tools/vidkit/docs/TUTORIAL.md")
    return 0
