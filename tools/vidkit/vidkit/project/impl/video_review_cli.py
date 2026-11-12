"""The `video-review` command: the numbered checks and contact sheets of a rendered video (VK-26, VK-27)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.audio import SrtReader
from vidkit.core import VidkitError
from vidkit.media import FallbackProbe, FfmpegFrameGrabber, FfmpegInfoProbe, FfmpegMeter, FfprobeProbe
from vidkit.qa import CheckRow, GridSheetMaker, MeterVideoChecks, ReviewProfile, SubtitleLine

__all__ = ["add_review_arguments", "run_video_review", "sample_times", "table"]


def add_review_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-review`.

    >>> p = argparse.ArgumentParser(); add_review_arguments(p); p.parse_args(["v.mp4"]).step
    1.0
    """
    parser.add_argument("video", type=Path, help="the rendered video file")
    parser.add_argument("--srt", type=Path, default=None, help="the subtitle file of the video: adds the TX rows")
    parser.add_argument("--out", type=Path, default=Path("review_out"), help="folder for the contact sheets")
    parser.add_argument("--step", type=float, default=1.0, help="seconds between the frames of the sheets (default: every second)")
    parser.add_argument("--no-sheets", action="store_true", help="only the table of checks")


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


def run_video_review(args: argparse.Namespace) -> int:
    """Measure the video, print the table and write the sheets; the exit code is 1 when a row is `FLAG`, else 0 (`REVIEW` rows need a person, not a code).

    >>> run_video_review.__name__
    'run_video_review'
    """
    try:
        facts = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()).facts(args.video)
        cues = None if args.srt is None else [SubtitleLine(c.start, c.end, c.lines or (c.text,)) for c in SrtReader().read(args.srt)]
        rows = MeterVideoChecks(FfmpegMeter(), ReviewProfile()).rows(args.video, facts.duration, facts.fps, cues)
        print(f"# Review of {args.video.name}\n\n- duration: {facts.duration:.2f} s, {facts.width}x{facts.height} at {facts.fps:g} fps\n\n{table(rows)}")
        if not args.no_sheets:
            sheets = GridSheetMaker(FfmpegFrameGrabber()).make(args.video, sample_times(facts.duration, args.step), args.out)
            print("\nContact sheets (look at every one): " + ", ".join(str(s) for s in sheets.pages))
            if sheets.skipped:
                print("No frame at these seconds (the picture ends before the file does): " + ", ".join(f"{t:g}" for t in sheets.skipped))
        print("\nFLAG = outside the threshold; REVIEW = needs a human look; INFO = reported only.")
        return 1 if any(r.verdict == "FLAG" for r in rows) else 0
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
