"""The `video-review` command: the numbered checks and contact sheets of a rendered video (VK-26, VK-27)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.audio import SrtReader
from vidkit.core import VidkitError
from vidkit.media import FallbackProbe, FfmpegFrameGrabber, FfmpegInfoProbe, FfmpegMeter, FfmpegSubtitleExtractor, FfprobeProbe
from vidkit.qa import CheckRow, DeliveryChecker, DeliveryChecks, GridSheetMaker, MeterVideoChecks, ReviewProfile, SubtitleLine

from ..contracts.commands import ReviewCommand
from ..contracts.review import ReviewTargetResolver, VideoReviewer
from ..models.options import ReviewOptions, ReviewResult
from .console_reporter import ConsoleReporter
from .json_niche_pack_loader import JsonNichePackLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root
from .review_target_resolver import ProjectReviewTargetResolver

__all__ = ["StandardReviewCommand", "StandardVideoReviewer", "add_review_arguments", "run_video_review", "sample_times", "table"]


def add_review_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-review`.

    >>> p = argparse.ArgumentParser(); add_review_arguments(p); p.parse_args(["v.mp4"]).step is None
    True
    """
    parser.add_argument("video", type=Path, help="the rendered video file")
    parser.add_argument("--srt", type=Path, default=None, help="the subtitle file of the video: adds the TX rows")
    parser.add_argument("--out", type=Path, default=Path("review_out"), help="folder for the contact sheets")
    parser.add_argument("--step", type=float, default=None, help="seconds between the frames of the sheets (default: the niche pack, else every second)")
    parser.add_argument("--no-sheets", action="store_true", help="only the table of checks")
    parser.add_argument("--project", type=Path, default=None, help="the project folder the video was built from: adds the delivery rows (DL-n, VO-1)")
    parser.add_argument("--niche", default=None, help="the niche whose pack gives the thresholds (default: the tool's own defaults)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    add_json_argument(parser)


def sample_times(seconds: float, step: float) -> list[float]:
    """The seconds of the frames on the sheets: 0, step, 2 x step ... while before the end.

    >>> sample_times(3.5, 1.0)
    [0.0, 1.0, 2.0, 3.0]
    """
    if step <= 0:
        raise VidkitError("the step between frames must be above 0 s", fix="use for example --step 1")
    return [k * step for k in range(int(seconds / step) + 1) if k * step < seconds]


def table(rows: list[CheckRow]) -> str:
    """The Markdown table of a review (pipes in a value are written as `/`).

    >>> table([CheckRow("VI-1", "No black", "none", "PASS")]).splitlines()[2]
    '| VI-1 | No black | none | PASS |'
    """
    lines = ["| ID | Check | Measured | Verdict |", "| :--- | :--- | :--- | :--- |"]
    return "\n".join(lines + [f"| {r.id} | {r.check} | {r.value.replace('|', '/')} | {r.verdict} |" for r in rows])


class StandardVideoReviewer(VideoReviewer):
    """Run probe, audio/video checks, table formatting, and contact sheets (EPIC-016C)."""

    def __init__(
        self,
        probe,
        pack_loader,
        meter,
        frame_grabber,
        srt_reader,
        reporter,
        repo_finder=find_repo_root,
        delivery_checks: DeliveryChecker | None = None,
    ) -> None:
        self._delivery = delivery_checks or DeliveryChecks(FfmpegSubtitleExtractor())
        self._probe = probe
        self._pack_loader = pack_loader
        self._meter = meter
        self._frame_grabber = frame_grabber
        self._srt_reader = srt_reader
        self._reporter = reporter
        self._repo_finder = repo_finder

    def review(self, options: ReviewOptions) -> ReviewResult:
        """Measure the video, output table and contact sheets, and return structured result."""
        facts = self._probe.facts(options.video)
        cues = None if options.srt is None else [SubtitleLine(c.start, c.end, c.lines or (c.text,)) for c in self._srt_reader.read(options.srt)]
        pack = self._pack_loader.load(options.niche) if options.niche else None
        profile = pack.review if pack else ReviewProfile()
        if self._reporter:
            self._reporter.info(f"phase quality checks: measuring audio and video quality on {options.video.name}...")
        rows = MeterVideoChecks(self._meter, profile, reporter=self._reporter).rows(options.video, facts.duration, facts.fps, cues)
        spoken = options.plan is not None and options.plan.speech
        rows = rows + self._delivery.rows(options.video, facts, options.plan, cues if spoken else None)
        if self._reporter:
            for r in rows:
                self._reporter.record_row(r.id, r.check, r.value, r.verdict)
        try:
            levels = self._meter.levels(options.video)
        except Exception:
            levels = None
        self._reporter.info(f"# Review of {options.video.name}\n\n- duration: {facts.duration:.2f} s, {facts.width}x{facts.height} at {facts.fps:g} fps\n\n{table(rows)}")
        if not options.no_sheets:
            step = options.step if options.step is not None else (pack.sheet_step if pack else 1.0)
            times = sample_times(facts.duration, step)
            if hasattr(self._frame_grabber, "reporter") and getattr(self._frame_grabber, "reporter", None) is None:
                self._frame_grabber.reporter = self._reporter
            if self._reporter:
                self._reporter.info(f"phase contact sheets: drawing {len(times)} sample frames at {step:g}s step...")
            sheets = GridSheetMaker(self._frame_grabber, reporter=self._reporter).make(options.video, times, options.out)
            if self._reporter:
                for page in sheets.pages:
                    self._reporter.record_output("sheet", page)
            self._reporter.info("\nContact sheets (look at every one): " + ", ".join(str(s) for s in sheets.pages))
            if sheets.skipped:
                self._reporter.info("No frame at these seconds (the picture ends before the file does): " + ", ".join(f"{t:g}" for t in sheets.skipped))
        self._reporter.info("\nFLAG = outside the threshold; REVIEW = needs a human look; INFO = reported only.")
        exit_code = 1 if any(r.verdict == "FLAG" for r in rows) else 0
        return ReviewResult(rows=tuple(rows), facts=facts, levels=levels, exit_code=exit_code)


class StandardReviewCommand(ReviewCommand):
    """The numbered checks and contact sheets of a rendered video (EPIC-016C)."""

    def __init__(self, reviewer: VideoReviewer, reporter, resolver: ReviewTargetResolver | None = None) -> None:
        self._resolver = resolver or ProjectReviewTargetResolver()
        self._reviewer = reviewer
        self._reporter = reporter

    def run(self, options: ReviewOptions) -> int:
        """Run video review and return exit code."""
        try:
            return self._reviewer.review(self._resolver.resolve(options)).exit_code
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def run_video_review(args: argparse.Namespace, reporter=None) -> int:
    """Measure the video, print the table and write the sheets; the exit code is 1 when a row is `FLAG`, else 0.

    >>> run_video_review.__name__
    'run_video_review'
    """
    from .command_wiring import CommandWiring
    from ..models.options import ReviewOptions
    opts = ReviewOptions(
        video=args.video,
        srt=getattr(args, "srt", None),
        out=getattr(args, "out", Path("review_out")),
        step=getattr(args, "step", None),
        no_sheets=getattr(args, "no_sheets", False),
        niche=getattr(args, "niche", None),
        repo=getattr(args, "repo", None),
        project=getattr(args, "project", None),
    )
    probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
    meter = FfmpegMeter()
    return CommandWiring(repo_root=opts.repo, reporter=reporter or ConsoleReporter(), probe=probe, meter=meter).review_command().run(opts)
