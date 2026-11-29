"""The `video-new` command: make the folder of a new video project in one step (VK-53)."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from vidkit.core import VidkitError

from ..contracts.commands import NewCommand
from ..models.options import NewOptions
from ..models.scaffold import ScaffoldRequest
from .console_reporter import ConsoleReporter
from .file_project_scaffolder import FileProjectScaffolder
from .output_mode import add_json_argument
from .repo_root import find_repo_root

__all__ = ["StandardNewCommand", "add_new_arguments", "run_video_new"]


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
    add_json_argument(parser)


class StandardNewCommand(NewCommand):
    """Make the folder of a new video project in one step (EPIC-016C)."""

    def __init__(self, reporter, repo_finder=find_repo_root, scaffolder_factory=None) -> None:
        self._reporter = reporter
        self._repo_finder = repo_finder
        self._scaffolder_factory = scaffolder_factory or FileProjectScaffolder

    def run(self, options: NewOptions) -> int:
        """Create new video project with typed options."""
        try:
            width, _, height = options.size.partition("x")
            if not (width.isdigit() and height.isdigit()):
                raise VidkitError(f"the size {options.size!r} is not WIDTHxHEIGHT", fix="write it like 1080x1920")
            request = ScaffoldRequest(options.video, options.lang, options.niche or "", int(width), int(height), options.fps, options.script, options.voice, options.subtitles, scenes_from=options.like)
            repo = options.repo or self._repo_finder(options.video)
            made = self._scaffolder_factory(repo).create(request)
            for path in made:
                self._reporter.info(f"made {path}")
                self._reporter.record_output("project", path)
            self._reporter.info(f"next: write the inputs it names, then `python3 -m vidkit video-check {made[0].parent}`; guide: tools/vidkit/docs/TUTORIAL.md")
            return 0
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def run_video_new(args: argparse.Namespace, reporter=None) -> int:
    """Make `produce/VP-nnn_<lang>/` with its files and say what to do next.

    >>> run_video_new.__name__
    'run_video_new'
    """
    from .command_wiring import CommandWiring
    from ..models.options import NewOptions
    opts = NewOptions(
        video=args.video,
        lang=getattr(args, "lang", "en"),
        niche=getattr(args, "niche", None),
        size=getattr(args, "size", "1080x1920"),
        fps=getattr(args, "fps", 30),
        script=getattr(args, "script", None),
        voice=getattr(args, "voice", None),
        subtitles=getattr(args, "subtitles", None),
        like=getattr(args, "like", None),
        repo=getattr(args, "repo", None),
    )
    return CommandWiring.create(repo_root=opts.repo, reporter=reporter or ConsoleReporter()).new_command().run(opts)
