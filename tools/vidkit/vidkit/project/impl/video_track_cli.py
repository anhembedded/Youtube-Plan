"""The `video-track` command: follow a region through a clip and write its path to `track.json` (VK-135)."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from vidkit.core import VidkitError
from vidkit.media import LucasKanadeTracker, MotionTracker

from .console_reporter import ConsoleReporter

__all__ = ["add_track_arguments", "run_video_track"]


def add_track_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-track`.

    >>> p = argparse.ArgumentParser(); add_track_arguments(p); p.parse_args(["c.mp4", "--box", "1", "2", "3", "4", "--name", "car"]).box
    [1, 2, 3, 4]
    """
    parser.add_argument("clip", type=Path, help="the video file to follow a region in")
    parser.add_argument("--box", type=int, nargs=4, required=True, metavar=("X0", "Y0", "X1", "Y1"), help="the region at the start second, in pixels of the clip")
    parser.add_argument("--name", required=True, help="name of the path (a layer says `track: {file, name}`)")
    parser.add_argument("--out", type=Path, default=Path("track.json"), help="the track file (default track.json; other paths in it are kept)")
    parser.add_argument("--from", dest="start", type=float, default=0.0, help="the second of the clip where the box is drawn (default 0)")
    parser.add_argument("--to", dest="end", type=float, default=None, help="the second to follow until (default the clip's end)")
    parser.add_argument("--json", action="store_true", help="accepted for uniformity; the report lines are the same")


def run_video_track(args: argparse.Namespace, reporter=None, tracker: MotionTracker | None = None) -> int:
    """Follow the box, save `tracks[name]` in the file, and report how many frames were followed and where the path was lost.

    >>> run_video_track.__name__
    'run_video_track'
    """
    rep, tracker = reporter or ConsoleReporter(), tracker or LucasKanadeTracker()
    try:
        result = tracker.track(args.clip, tuple(args.box), args.start, args.end)
        data = json.loads(args.out.read_text(encoding="utf-8")) if args.out.is_file() else {"version": 1, "tracks": {}}
        data["size"] = list(result.size)
        data["tracks"][args.name] = {"clip": args.clip.name, "box": list(args.box), "from": args.start, "samples": [[round(v, 3) for v in s] for s in result.samples], "lost": [round(v, 3) for v in result.lost]}
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(data, indent=1), encoding="utf-8")
        end = result.samples[-1][0]
        rep.info(f"{args.out}: {args.name} followed {len(result.samples)} frames to {end:.2f} s" + (f", LOST from {min(result.lost):.2f} s" if result.lost else ", never lost"))
        rep.record_output("track", args.out)
        return 0
    except (VidkitError, OSError, ValueError) as e:
        rep.error(f"ERROR: {e}")
        return 1
