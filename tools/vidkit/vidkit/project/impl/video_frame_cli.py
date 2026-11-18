"""The `video-frame` command: look at single frames of a project without rendering the video (VK-02)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.core import VidkitError
from .render_adapters import add_acceleration_argument

from .json_project_loader import JsonProjectLoader
from .video_build_cli import compose_video, load_pack

__all__ = ["add_frame_arguments", "run_video_frame"]


def add_frame_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-frame`.

    >>> p = argparse.ArgumentParser(); add_frame_arguments(p); p.parse_args(["f", "--at", "1.5", "2"]).at
    [1.5, 2.0]
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--at", type=float, nargs="+", required=True, help="video seconds to render")
    add_acceleration_argument(parser)
    parser.add_argument("--out", type=Path, default=None, help="folder for the PNG files (default: build/frames in the project; files are named by the second to the millisecond)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")


def run_video_frame(args: argparse.Namespace) -> int:
    """Render the frames at the given seconds to PNG files named by second, and say where they are.

    >>> run_video_frame.__name__
    'run_video_frame'
    """
    from .video_project_cli import _repo_root
    try:
        repo = args.repo or _repo_root(args.folder)
        project = JsonProjectLoader(repo).load(args.folder)
        built, ctx, _ = compose_video(project, load_pack(project, repo), accel=getattr(args, "accel", "auto"))
        out = args.out or project.output / "frames"
        out.mkdir(parents=True, exist_ok=True)
        for t in args.at:
            if not 0 <= t < built.seconds:
                raise VidkitError(f"the second {t:g} is outside the video (0 to {built.seconds:g} s)", fix="ask for a second inside the video")
            path = out / f"t{t:08.3f}.png"
            built.scene.frame(t, ctx).convert("RGB").save(path)
            print(path)
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    return 0
