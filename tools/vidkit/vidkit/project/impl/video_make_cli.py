"""The `video-make` command: the whole build of one video in one command (D-056, VK-31)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import MarkdownAssetRegister
from vidkit.audio import SrtReader
from vidkit.core import VidkitError
from vidkit.media import FallbackProbe, FfmpegFrameGrabber, FfmpegInfoProbe, FfmpegMeter, FfprobeProbe
from vidkit.qa import GridSheetMaker, MeterVideoChecks, SubtitleLine
from vidkit.render import MonotonicStopwatch

from .encoder_choice import add_encoder_argument
from .render_adapters import add_acceleration_argument
from .file_project_checker import FileProjectChecker
from .json_build_manifest import JsonBuildManifest
from .json_project_loader import JsonProjectLoader
from .system_clock import SystemClock
from .video_build_cli import load_pack, run_video_build
from .video_project_cli import _repo_root
from .video_review_cli import sample_times, table
from .voice_cli import run_video_subtitles, subtitle_args

__all__ = ["add_make_arguments", "run_video_make"]


def add_make_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-make`.

    >>> p = argparse.ArgumentParser(); add_make_arguments(p); p.parse_args(["f"]).quality
    'sample'
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--quality", choices=("sample", "final"), default="sample", help="sample: fast draft to check a cut (default); final: delivery quality, slower and larger")
    add_encoder_argument(parser)
    add_acceleration_argument(parser)
    parser.add_argument("--workers", type=int, default=None, help="how many frames to draw at once (default: the processor cores this machine offers)")
    parser.add_argument("--accept", action="store_true", help="accept subtitles that were noted for a listen")
    parser.add_argument("--no-sheets", action="store_true", help="do not write the contact sheets")
    parser.add_argument("--clips", type=Path, default=None, help="the folder of the scene clips the voice was joined from: the subtitles are timed clip by clip (see video-subtitles --clips)")
    parser.add_argument("--longest-pauses", nargs="+", default=[], metavar="SC-n", help="with --clips: scenes whose sentence ends are their longest pauses (see video-subtitles)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")


def _step(number: int, text: str) -> None:
    print(f"\n== step {number}: {text}")


def _prep_subtitles(project, repo: Path, args: argparse.Namespace, manifest) -> int:
    if (project.folder / manifest.NAME).is_file() and not manifest.check(project):
        print("the manifest says the voice, the script and the subtitles are as they were at the last build: the subtitles are kept")
        return 0
    return run_video_subtitles(subtitle_args(folder=args.folder, accept=args.accept, repo=repo, clips=args.clips, longest_pauses=args.longest_pauses))


def run_video_make(args: argparse.Namespace, workers: int) -> int:
    """The steps of D-056 for one project, stopping at the first that fails: (1) check the inputs and the asset register, (2) make the subtitles when they are
    out of date, (3) build the scenes, lint them, render with the sound and check the file (D-056 lists lint and render apart; here they are one command),
    (4) review the video and draw the contact sheets, (5) write the manifest. The exit code is 1 when a step fails or a review row is `FLAG`.

    >>> run_video_make.__name__
    'run_video_make'
    """
    try:
        watch = MonotonicStopwatch()
        t_start, repo = watch.seconds(), (args.repo or _repo_root(args.folder))
        project, pack = JsonProjectLoader(repo).load(args.folder), load_pack(JsonProjectLoader(repo).load(args.folder), repo)
        t1 = watch.seconds()
        _step(1, "check the inputs")
        problems = FileProjectChecker(MarkdownAssetRegister(dropped=pack.script.dropped)).check(project)
        for f in problems:
            print(f"{f.severity.upper()} {f.code}: {f.message}")
        if any(f.severity == "error" for f in problems):
            return 1
        print(f"step 1 completed in {watch.seconds() - t1:.2f} s")
        t2 = watch.seconds()
        _step(2, "subtitles")
        manifest = JsonBuildManifest(repo, SystemClock())
        code = _prep_subtitles(project, repo, args, manifest)
        if code:
            return code
        print(f"step 2 completed in {watch.seconds() - t2:.2f} s")
        (project.folder / manifest.NAME).unlink(missing_ok=True)
        t3 = watch.seconds()
        _step(3, "build, lint, render and check the file")
        code = run_video_build(argparse.Namespace(folder=args.folder, quality=args.quality, encoder=args.encoder, accel=getattr(args, "accel", "auto"), workers=args.workers, repo=repo, lint_only=False), workers)
        if code:
            return code
        print(f"step 3 completed in {watch.seconds() - t3:.2f} s")
        return _review_and_record(project, repo, args, pack, watch, t_start)
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1


def _review_and_record(project, repo: Path, args: argparse.Namespace, pack, watch: MonotonicStopwatch, t_start: float) -> int:
    video = project.output / f"{project.name}.mp4"
    facts = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()).facts(video)
    meter, cues = FfmpegMeter(), [SubtitleLine(c.start, c.end, c.lines or (c.text,)) for c in SrtReader().read(project.subtitles)]
    _step(4, "review the video and draw the sheets")
    t4 = watch.seconds()
    rows = MeterVideoChecks(meter, pack.review).rows(video, facts.duration, facts.fps, cues)
    print(table(rows))
    print(f"review checks completed in {watch.seconds() - t4:.2f} s")
    if not args.no_sheets:
        t_sh = watch.seconds()
        sheets = GridSheetMaker(FfmpegFrameGrabber()).make(video, sample_times(facts.duration, pack.sheet_step), project.output / "sheets")
        print("Contact sheets (look at every one): " + ", ".join(str(p) for p in sheets.pages))
        print(f"contact sheets completed in {watch.seconds() - t_sh:.2f} s")
    _step(5, "manifest")
    t5 = watch.seconds()
    path = JsonBuildManifest(repo, SystemClock()).write(project, video, facts, meter.levels(video), rows)
    print(f"wrote {path} in {watch.seconds() - t5:.2f} s")
    print(f"video-make total: {watch.seconds() - t_start:.2f} s")
    return 1 if any(r.verdict == "FLAG" for r in rows) else 0
