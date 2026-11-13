"""Wires and runs the effect demos (the composition root for `fx-demos`)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.assets import FileFontSource, ImageStore
from vidkit.core import CameraFactory, Ctx, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PillowTextRenderer, PlannedCameraFactory, SmoothStep
from vidkit.media import EncodeProfile, FfmpegEncoder, FfmpegSoundMixer
from vidkit.niche import NicheProfile

from .amn_fx_demo_specs import AmnFxDemoSpecs
from .console_reporter import ConsoleReporter
from .standard_fx_demo_suite import StandardFxDemoSuite

__all__ = ["add_fx_demo_arguments", "run_fx_demos"]


def add_fx_demo_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `fx-demos`; the size defaults are demo values (a niche pack sets real ones, D-077).

    >>> p = argparse.ArgumentParser(); add_fx_demo_arguments(p); p.parse_args(["--images", "a", "--sounds", "b", "--out", "c"]).width
    720
    """
    parser.add_argument("--images", required=True, type=Path, help="folder with the demo pictures")
    parser.add_argument("--sounds", required=True, type=Path, help="folder with the SFX-nn mp3 files")
    parser.add_argument("--out", required=True, type=Path, help="the folder to write the demo clips to")
    parser.add_argument("--width", type=int, default=720, help="demo width in pixels (default: 720)")
    parser.add_argument("--height", type=int, default=1280, help="demo height in pixels (default: 1280)")
    parser.add_argument("--workers", type=int, default=None, help="how many frames to draw at once (default: the processor cores this machine offers)")


def run_fx_demos(args: argparse.Namespace, workers: int) -> list[Path]:
    """Render every effect demo into `args.out` and return the clip paths.

    >>> run_fx_demos.__name__
    'run_fx_demos'
    """
    from .cli import renderer                      # the one renderer choice lives in cli.py
    size, profile = (args.width, args.height), NicheProfile("demo", "BeVietnamPro")
    ctx = Ctx(profile.to_theme(), FileFontSource(profile.font_family), ConsoleReporter(), PillowTextRenderer())
    cameras: CameraFactory = PlannedCameraFactory(FocusCropPlanner(0.5, args.height), SmoothStep())
    specs = AmnFxDemoSpecs(ImageStore(), PaddedLanczosSampler(), PillowFrameBlender(), cameras, size)
    suite = StandardFxDemoSuite(specs, ctx, renderer(workers), FfmpegEncoder(profile=EncodeProfile.sample()), FfmpegSoundMixer())
    return suite.build(args.images, args.sounds, args.out)
