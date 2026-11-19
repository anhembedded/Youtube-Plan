"""Wires and runs the effect demos (the composition root for `fx-demos`)."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from vidkit.assets import FileFontSource, ImageStore
from vidkit.core import CameraFactory, Ctx, FocusCropPlanner, PillowCanvasFactory, PillowTextRenderer, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.media import EncodeProfile, FfmpegEncoder, FfmpegSoundMixer
from vidkit.niche import NicheProfile

from ..contracts.commands import FxDemoCommand
from ..models.options import FxDemoOptions
from .amn_fx_demo_specs import AmnFxDemoSpecs
from .console_reporter import ConsoleReporter
from .render_adapters import make_blender, make_sampler
from .standard_fx_demo_suite import StandardFxDemoSuite

__all__ = ["StandardFxDemoCommand", "add_fx_demo_arguments", "run_fx_demos"]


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


class StandardFxDemoCommand(FxDemoCommand):
    """Render one demo clip per effect, with its sounds (EPIC-016C)."""

    def __init__(self, renderer_factory, reporter, sound_mixer=None, encoder_factory=None) -> None:
        self._renderer_factory = renderer_factory
        self._reporter = reporter
        self._sound_mixer = sound_mixer or FfmpegSoundMixer()
        self._encoder_factory = encoder_factory or (lambda: FfmpegEncoder(profile=EncodeProfile.sample()))

    def run(self, options: FxDemoOptions) -> int:
        """Render fx demo clips."""
        try:
            width = options.width or 720
            height = options.height or 1280
            size, profile = (width, height), NicheProfile("demo", "BeVietnamPro")
            ctx = Ctx(profile.to_theme(), FileFontSource(profile.font_family), self._reporter, PillowTextRenderer(), PillowCanvasFactory())
            cameras: CameraFactory = PlannedCameraFactory(FocusCropPlanner(0.5, height), SmoothStep())
            specs = AmnFxDemoSpecs(ImageStore(), make_sampler(), make_blender(), cameras, size)
            renderer_inst = self._renderer_factory(options.workers) if callable(self._renderer_factory) else self._renderer_factory
            encoder = self._encoder_factory() if callable(self._encoder_factory) else self._encoder_factory
            suite = StandardFxDemoSuite(specs, ctx, renderer_inst, encoder, self._sound_mixer)
            clips = suite.build(options.images, options.sounds, options.out)
            self._reporter.info("wrote " + ", ".join(str(c) for c in clips))
            return 0
        except (VidkitError, OSError) as e:
            print(f"ERROR: {e}", file=sys.stderr)
            return 1


def run_fx_demos(args: argparse.Namespace, workers: int) -> list[Path]:
    """Render every effect demo into `args.out` and return the clip paths.

    >>> run_fx_demos.__name__
    'run_fx_demos'
    """
    from .cli import renderer
    size, profile = (args.width, args.height), NicheProfile("demo", "BeVietnamPro")
    ctx = Ctx(profile.to_theme(), FileFontSource(profile.font_family), ConsoleReporter(), PillowTextRenderer(), PillowCanvasFactory())
    cameras: CameraFactory = PlannedCameraFactory(FocusCropPlanner(0.5, args.height), SmoothStep())
    specs = AmnFxDemoSpecs(ImageStore(), make_sampler(), make_blender(), cameras, size)
    suite = StandardFxDemoSuite(specs, ctx, renderer(workers), FfmpegEncoder(profile=EncodeProfile.sample()), FfmpegSoundMixer())
    return suite.build(args.images, args.sounds, args.out)
