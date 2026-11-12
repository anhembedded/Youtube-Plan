"""The composition root: the only place that imports concrete adapters and wires them (code rules 2.3)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import FileFontSource, ImageStore
from vidkit.audio import WaveTrackWriter
from vidkit.core import Composition, Ctx, PillowTextRenderer, VidkitError
from vidkit.media import FallbackProbe, FfmpegEncoder, FfmpegInfoProbe, FfprobeProbe
from vidkit.niche import NicheProfile, SingleObjectUseCase
from vidkit.qa import ProbeFactsChecker, RuleLinter, SourceLineRule
from vidkit.render import FrameSceneRenderer, MonotonicStopwatch, ParallelSceneRenderer, SceneRenderer

from ..models.build import BuildRequest
from ..models.dependencies import Dependencies
from .json_manifest_writer import JsonManifestWriter
from .standard_clip_builder import StandardClipBuilder
from .console_reporter import ConsoleReporter
from .system_clock import SystemClock

__all__ = ["compose", "main"]


def renderer(workers: int) -> SceneRenderer:
    """One process renders in order; more processes render chunks of frames at once.

    >>> type(renderer(1)).__name__, type(renderer(2)).__name__
    ('FrameSceneRenderer', 'ParallelSceneRenderer')
    """
    return FrameSceneRenderer(MonotonicStopwatch()) if workers <= 1 else ParallelSceneRenderer(MonotonicStopwatch(), workers)


MAX_IMAGE_BYTES = 50 * 1024 * 1024   # the repo's file cap (D-028), a rule of this channel's workflow, handed to the image store here


def compose(workers: int = 1) -> StandardClipBuilder:
    """Wire the real adapters; `workers` above 1 renders frames on that many processes.

    >>> compose().build.__name__
    'build'
    """
    clock, probe, profile = SystemClock(), FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()), NicheProfile("skeleton", "BeVietnamPro")
    ctx = Ctx(profile.to_theme(), FileFontSource(profile.font_family), ConsoleReporter(), PillowTextRenderer())
    return StandardClipBuilder(Dependencies(ctx, ImageStore(MAX_IMAGE_BYTES), SingleObjectUseCase(), RuleLinter((SourceLineRule(),)), renderer(workers),
                                            FfmpegEncoder(), WaveTrackWriter(), ProbeFactsChecker(probe), probe, JsonManifestWriter(clock)))


def main(argv: list[str] | None = None) -> int:
    """`python -m vidkit build --image A --caption B --source C --out D`; returns the exit code.

    >>> import tempfile
    >>> main(["build", "--image", "/nonexistent.png", "--caption", "a", "--source", "b", "--out", tempfile.mkdtemp()])
    1
    """
    parser = argparse.ArgumentParser(prog="vidkit")
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="build the walking-skeleton clip")
    b.add_argument("--image", required=True, type=Path)
    b.add_argument("--caption", required=True)
    b.add_argument("--source", required=True)
    b.add_argument("--out", required=True, type=Path)
    b.add_argument("--seconds", type=float, default=2.0)
    b.add_argument("--width", type=int, default=1080)
    b.add_argument("--height", type=int, default=1920)
    b.add_argument("--fps", type=int, default=30)
    b.add_argument("--workers", type=int, default=1, help="processes that render frames at once")
    args = parser.parse_args(argv)
    try:
        result = compose(args.workers).build(BuildRequest(args.image, args.caption, args.source, args.out, Composition(args.width, args.height, args.fps, args.seconds)))
    except VidkitError as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    print(f"wrote {result.video}")
    return 0
