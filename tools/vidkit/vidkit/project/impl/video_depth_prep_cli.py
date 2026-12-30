"""The `video-depth-prep` CLI command wrapping `prepare_depth_package` (VK-DEPTH-07)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.assets import (
    CutoutSettings, MattingUnavailable, PymattingForegroundEstimator,
    RembgAlphaPredictor, StandardArtifactMatter, prepare_depth_package,
)
from vidkit.core import VidkitError

from ..models.options import CutoutOptions
from .console_reporter import ConsoleReporter
from .output_mode import add_json_argument

__all__ = ["add_depth_prep_arguments", "run_video_depth_prep"]


def add_depth_prep_arguments(parser: argparse.ArgumentParser) -> None:
    """Register CLI arguments for `video-depth-prep`.

    >>> p = argparse.ArgumentParser(); add_depth_prep_arguments(p); p.parse_args(["m.png", "--mask", "k.png", "--out", "o"]).background_fill
    'blur-fill'
    """
    parser.add_argument("master", type=Path, help="the master 16:9 picture")
    parser.add_argument("--mask", type=Path, default=None, help="grayscale 8-bit subject mask (optional if --auto-mask is set)")
    parser.add_argument("--auto-mask", action="store_true", help="segment the subject automatically with rembg (+ pymatting defringe)")
    parser.add_argument("--model", default=CutoutOptions.model, help="rembg model for --auto-mask (default: %(default)s)")
    parser.add_argument("--no-defringe", action="store_true", help="skip pymatting edge clean-up when using --auto-mask")
    parser.add_argument("--erode", type=int, default=0, metavar="PX", help="pull the auto-mask edge in by PX pixels")
    parser.add_argument("--fg-mask", type=Path, default=None, help="optional grayscale foreground occluder mask")
    parser.add_argument("--out", type=Path, required=True, help="output folder for aligned layers and report")
    parser.add_argument("--background-fill", dest="background_fill", choices=("blur-fill", "opencv-inpaint", "clone-mirror"), default="blur-fill")
    add_json_argument(parser)


def _auto_matter(args: argparse.Namespace, reporter):
    if not getattr(args, "auto_mask", False):
        return None, None
    estimator = None if args.no_defringe else PymattingForegroundEstimator()
    matter = StandardArtifactMatter(RembgAlphaPredictor(args.model, reporter), estimator)
    return matter, CutoutSettings(defringe=not args.no_defringe, erode_px=args.erode)


def run_video_depth_prep(args: argparse.Namespace, reporter=None) -> int:
    """Build aligned depth layers, dark+checker sheet, report and suggested depth_stack."""
    active = reporter or ConsoleReporter()
    try:
        if bool(args.mask) == bool(getattr(args, "auto_mask", False)):
            raise VidkitError("provide exactly one of --mask or --auto-mask",
                              fix="pass --mask <file> for an existing mask or --auto-mask to segment with rembg")
        matter, settings = _auto_matter(args, active)
        report = prepare_depth_package(args.master, args.mask, args.out, args.background_fill, args.fg_mask, matter=matter, settings=settings)
        active.record_data("depth_prep", report)
        for key, filename in report["files"].items():
            active.record_output(f"depth-{key}", args.out / filename)
        active.info(f"wrote {args.master.stem} depth package to {args.out} (mask_source={report['mask_source']})")
        return 0
    except (MattingUnavailable, VidkitError, OSError, ValueError) as exc:
        active.error(f"ERROR: {exc}")
        active.record_error(str(exc), getattr(exc, "file", None), None, None, getattr(exc, "fix", None), None)
        return 1
