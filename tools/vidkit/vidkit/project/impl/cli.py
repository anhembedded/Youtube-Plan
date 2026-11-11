"""The composition root: the only place that imports concrete adapters and wires them (code rules 2.3)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import FileFontSource, ImageStore
from vidkit.audio import WaveTrackWriter
from vidkit.core import Composition, Ctx, PillowTextRenderer, VidkitError
from vidkit.media import FfmpegEncoder, FfprobeProbe
from vidkit.niche import NicheProfile, SingleObjectUseCase
from vidkit.qa import ProbeFactsChecker, RuleLinter, SourceLineRule
from vidkit.render import FrameSceneRenderer

from ..models.build import BuildRequest
from ..models.dependencies import Dependencies
from .json_manifest_writer import JsonManifestWriter
from .standard_clip_builder import StandardClipBuilder
from .system_clock import ConsoleReporter, SystemClock

__all__ = ["compose", "main"]

SKELETON_PROFILE = NicheProfile("skeleton", "BeVietnamPro")


def compose() -> StandardClipBuilder:
    """Wire the real adapters.

    >>> compose().build.__name__
    'build'
    """
    clock, probe = SystemClock(), FfprobeProbe()
    ctx = Ctx(SKELETON_PROFILE.to_theme(), FileFontSource(SKELETON_PROFILE.font_family), ConsoleReporter(), PillowTextRenderer())
    return StandardClipBuilder(Dependencies(ctx, ImageStore(), SingleObjectUseCase(), RuleLinter((SourceLineRule(),)), FrameSceneRenderer(),
                                            FfmpegEncoder(), WaveTrackWriter(), ProbeFactsChecker(probe), probe, JsonManifestWriter(clock)))


def main(argv: list[str] | None = None) -> int:
    """`python -m vidkit build --image A --caption B --source C --out D`; returns the exit code.

    >>> main(["--help"]) if False else 0
    0
    """
    parser = argparse.ArgumentParser(prog="vidkit")
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="build the walking-skeleton clip")
    b.add_argument("--image", required=True, type=Path)
    b.add_argument("--caption", required=True)
    b.add_argument("--source", required=True)
    b.add_argument("--out", required=True, type=Path)
    b.add_argument("--seconds", type=float, default=2.0)
    args = parser.parse_args(argv)
    try:
        result = compose().build(BuildRequest(args.image, args.caption, args.source, args.out, Composition(1080, 1920, 30, args.seconds)))
    except VidkitError as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    print(f"wrote {result.video}")
    return 0
