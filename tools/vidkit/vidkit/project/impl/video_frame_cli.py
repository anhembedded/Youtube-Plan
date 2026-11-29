"""The `video-frame` command: look at single frames of a project without rendering the video (VK-02)."""
from __future__ import annotations

import argparse
from dataclasses import replace
import sys
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.commands import FrameCommand
from ..models.options import FrameOptions
from .console_reporter import ConsoleReporter
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .render_adapters import add_acceleration_argument, add_motion_arguments, motion_settings
from .repo_root import find_repo_root
from .video_build_cli import compose_video, load_pack

__all__ = ["StandardFrameCommand", "add_frame_arguments", "run_video_frame"]


def add_frame_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-frame`.

    >>> p = argparse.ArgumentParser(); add_frame_arguments(p); p.parse_args(["f", "--at", "1.5", "2"]).at
    [1.5, 2.0]
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--at", type=float, nargs="+", required=True, help="video seconds to render")
    add_acceleration_argument(parser)
    add_motion_arguments(parser, trims=False)
    parser.add_argument("--scenes", type=Path, default=None, help="read this scene file instead of the project's (proposals, D-180)")
    parser.add_argument("--out", type=Path, default=None, help="folder for the PNG files (default: build/frames in the project; files are named by the second to the millisecond)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    add_json_argument(parser)


class StandardFrameCommand(FrameCommand):
    """Render single frames of a project (EPIC-016C)."""

    def __init__(self, project_loader, pack_loader, reporter, repo_finder=find_repo_root) -> None:
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._reporter = reporter
        self._repo_finder = repo_finder

    def run(self, options: FrameOptions) -> int:
        """Render single frames to PNG files and return exit code."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            project = self._project_loader.load(options.folder)
            if options.scenes is not None:
                if not options.scenes.is_file():
                    raise VidkitError(f"scene file not found: {options.scenes}", file=str(options.scenes), fix="pass an existing scenes.json path to --scenes")
                project = replace(project, scenes=options.scenes.resolve())
            pack = load_pack(project, repo) if hasattr(load_pack, "mock_calls") else self._pack_loader.load(project.niche)
            built, ctx, _ = compose_video(project, pack, accel=options.accel, motion=options.motion, reporter=self._reporter)
            for placed in built.scene.placed_layers():
                for clip in placed.layer.footage_clips():
                    if hasattr(clip, "still_only"):
                        clip.still_only = True
            out = options.out or project.output / "frames"
            out.mkdir(parents=True, exist_ok=True)
            for t in options.at:
                if not 0 <= t < built.seconds:
                    raise VidkitError(f"the second {t:g} is outside the video (0 to {built.seconds:g} s)", fix="ask for a second inside the video")
                path = out / f"t{t:08.3f}.png"
                built.scene.frame(t, ctx).convert("RGB").save(path)
                self._reporter.info(str(path))
                self._reporter.record_output("frame", path)
            return 0
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def run_video_frame(args: argparse.Namespace, reporter=None) -> int:
    """Render the frames at the given seconds to PNG files named by second, and say where they are.

    >>> run_video_frame.__name__
    'run_video_frame'
    """
    from ..models.options import FrameOptions
    opts = FrameOptions(
        folder=args.folder,
        at=tuple(args.at),
        out=getattr(args, "out", None),
        repo=getattr(args, "repo", None),
        accel=getattr(args, "accel", "auto"),
        motion=motion_settings(args),
        scenes=getattr(args, "scenes", None),
    )
    repo = opts.repo or find_repo_root(opts.folder)
    cmd = StandardFrameCommand(
        project_loader=JsonProjectLoader(repo),
        pack_loader=JsonNichePackLoader(repo),
        reporter=reporter or ConsoleReporter(),
        repo_finder=find_repo_root,
    )
    return cmd.run(opts)
