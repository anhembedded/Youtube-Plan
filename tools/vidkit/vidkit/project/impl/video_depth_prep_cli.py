"""The `video-depth-prep` CLI command wrapping `prepare_depth_package` (VK-DEPTH-07)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.assets import prepare_depth_package
from vidkit.core import VidkitError

from .console_reporter import ConsoleReporter
from .output_mode import add_json_argument

__all__ = ["add_depth_prep_arguments", "run_video_depth_prep"]


def add_depth_prep_arguments(parser: argparse.ArgumentParser) -> None:
    """Register CLI arguments for `video-depth-prep`.

    >>> p = argparse.ArgumentParser(); add_depth_prep_arguments(p); p.parse_args(["m.png", "--mask", "k.png", "--out", "o"]).background_fill
    'blur-fill'
    """
    parser.add_argument("master", type=Path, help="the master 16:9 picture")
    parser.add_argument("--mask", type=Path, required=True, help="grayscale 8-bit subject mask")
    parser.add_argument("--fg-mask", type=Path, default=None, help="optional grayscale foreground occluder mask")
    parser.add_argument("--out", type=Path, required=True, help="output folder for aligned layers and report")
    parser.add_argument("--background-fill", dest="background_fill", choices=("blur-fill", "opencv-inpaint", "clone-mirror"), default="blur-fill")
    add_json_argument(parser)


def run_video_depth_prep(args: argparse.Namespace, reporter=None) -> int:
    """Build aligned depth layers, dark+checker sheet, report and suggested depth_stack."""
    active = reporter or ConsoleReporter()
    try:
        report = prepare_depth_package(args.master, args.mask, args.out, args.background_fill, args.fg_mask)
        active.record_data("depth_prep", report)
        for key, filename in report["files"].items():
            active.record_output(f"depth-{key}", args.out / filename)
        active.info(f"wrote {args.master.stem} depth package to {args.out}")
        return 0
    except (VidkitError, OSError) as exc:
        active.error(f"ERROR: {exc}")
        active.record_error(str(exc), getattr(exc, "file", None), None, None, getattr(exc, "fix", None), None)
        return 1
