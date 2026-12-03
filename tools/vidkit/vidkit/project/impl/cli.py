"""The composition root: the only place that imports concrete adapters and wires them (code rules 2.3)."""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from vidkit.assets import FileFontSource, ImageStore
from vidkit.audio import WaveTrackWriter
from vidkit.core import Composition, Ctx, PillowCanvasFactory, PillowTextRenderer, VidkitError
from vidkit.media import FallbackProbe, FfmpegEncoder, FfmpegInfoProbe, FfprobeProbe
from vidkit.niche import NicheProfile, SingleObjectUseCase
from vidkit.qa import ProbeFactsChecker, RuleLinter, SourceLineRule
from vidkit.render import FrameSceneRenderer, MonotonicStopwatch, ParallelSceneRenderer, SceneRenderer

from ..models.build import BuildRequest
from ..models.dependencies import Dependencies
from .json_manifest_writer import JsonManifestWriter
from .standard_clip_builder import StandardClipBuilder
from .console_reporter import ConsoleReporter
from .json_reporter import JsonReporter
from .output_mode import make_reporter, run_with_json
from .video_build_cli import add_build_arguments, run_video_build
from .video_doctor_cli import add_doctor_arguments, run_video_doctor
from .video_sound_cli import add_sound_arguments, run_video_sound
from .video_frame_cli import add_frame_arguments, run_video_frame
from .video_scene_cli import add_scene_arguments, run_video_scene
from .video_project_cli import add_video_arguments, run_video_check
from .video_new_cli import add_new_arguments, run_video_new
from .video_next_cli import add_next_arguments, run_video_next
from .video_pacing_cli import add_pacing_arguments, run_video_pacing
from .video_make_cli import add_make_arguments, run_video_make
from .video_motion_cli import add_motion_arguments, run_video_motion
from .video_review_cli import add_review_arguments, run_video_review
from .video_storyboard_cli import add_storyboard_arguments, run_video_storyboard
from .video_scenes_migrate_cli import add_migrate_arguments, run_video_scenes_migrate
from .video_scenes_units_cli import add_units_arguments, run_video_scenes_units
from .video_scenes_split_cli import add_split_arguments, run_video_scenes_split
from .video_describe_cli import add_describe_arguments, run_video_describe
from .video_track_cli import add_track_arguments, run_video_track
from .video_proxy_cli import add_proxy_arguments, run_video_proxy
from .video_bench_cli import add_bench_arguments, run_video_bench
from .video_cutout_cli import add_cutout_arguments, run_video_cutout
from .voice_cli import add_join_arguments, add_retime_arguments, add_subtitle_arguments, run_video_join_voice, run_video_retime, run_video_subtitles
from .fx_demo_cli import add_fx_demo_arguments, run_fx_demos
from .system_clock import SystemClock

from .runtime import available_cores, renderer, workers_for

__all__ = ["available_cores", "compose", "main", "renderer", "workers_for"]


def compose(workers: int = 1, max_image_bytes: int | None = None) -> StandardClipBuilder:
    """Wire the real adapters; `workers` above 1 renders frames on that many processes; `max_image_bytes` is the cap on a picture file (none by default: a niche pack gives it).

    >>> compose().build.__name__
    'build'
    """
    clock, probe, profile = SystemClock(), FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()), NicheProfile("skeleton", "BeVietnamPro")
    ctx = Ctx(profile.to_theme(), FileFontSource(profile.font_family), ConsoleReporter(), PillowTextRenderer(), PillowCanvasFactory())
    return StandardClipBuilder(Dependencies(ctx, ImageStore(max_image_bytes), SingleObjectUseCase(), RuleLinter((SourceLineRule(),)), renderer(workers),
                                            FfmpegEncoder(), WaveTrackWriter(), ProbeFactsChecker(probe), probe, JsonManifestWriter(clock)))


def _fx_demos(args: argparse.Namespace) -> int:
    """Run the `fx-demos` command and return its exit code."""
    try:
        clips = run_fx_demos(args, workers_for(available_cores(), args.workers))
    except VidkitError as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    print("wrote " + ", ".join(str(c) for c in clips))
    return 0


def _add_video_commands(sub) -> None:
    """Register the commands that work on the video of a project or on a rendered file."""
    add_fx_demo_arguments(sub.add_parser("fx-demos", help="render one demo clip per effect, with its sounds"))
    add_video_arguments(sub.add_parser("video-check", help="check the vidkit project of a video folder"))
    add_build_arguments(sub.add_parser("video-build", help="build, lint, render and check the video of a project"))
    add_sound_arguments(sub.add_parser("video-sound", help="the sound of each scene as a table (loudness, voice and music levels, silences, cues) before the video is drawn"))
    add_motion_arguments(sub.add_parser("video-motion", help="numerical motion report per scene (speed, stillness, pan, motion blur)"))
    add_doctor_arguments(sub.add_parser("video-doctor", help="check this machine for vidkit: Python, Pillow with raqm, ffmpeg, Node.js and Remotion, the encoder, the fonts of a pack"))
    add_frame_arguments(sub.add_parser("video-frame", help="render single frames of a project (seconds of the video)"))
    add_scene_arguments(sub.add_parser("video-scene", help="render only the scenes named, to short clips to look at before the whole video is built"))
    add_new_arguments(sub.add_parser("video-new", help="make the folder of a new video project (project.json, scenes.json, README) in one step"))
    add_next_arguments(sub.add_parser("video-next", help="where a project stands and the one step to take next, with the command"))
    add_make_arguments(sub.add_parser("video-make", help="check, subtitles, build, review and manifest of one video in one command"))
    add_review_arguments(sub.add_parser("video-review", help="the numbered checks and contact sheets of a rendered video"))
    add_storyboard_arguments(sub.add_parser("video-storyboard", help="draw storyboard frames and contact sheets without needing voice or sounds"))
    add_migrate_arguments(sub.add_parser("video-scenes-migrate", help="write the scenes that can be said as shots as shots, only those that expand to the same scene"))
    add_units_arguments(sub.add_parser("video-scenes-units", help="write pixel cameras as picture ratios (after picture_tones.crop) and prove the pixels come back"))
    add_split_arguments(sub.add_parser("video-scenes-split", help="split scenes.json into one file per scene with include entries"))
    add_describe_arguments(sub.add_parser("video-describe", help="print scenes.json key docs or regenerate schemas and KEYS.md"))
    add_subtitle_arguments(sub.add_parser("video-subtitles", help="make the SRT of a project from its voice and script when it is out of date"))
    add_join_arguments(sub.add_parser("video-join-voice", help="join the voice clips of the scenes (SC-1.mp3, SC-2.mp3 ...) into the one voice file of the project"))
    add_pacing_arguments(sub.add_parser("video-pacing", help="the pauses and breaths of a voice against the pause marks of the script, and the longest stretches without a breath"))
    add_retime_arguments(sub.add_parser("video-retime", help="cut the voice into sentences and join them again with chosen pauses"))
    add_cutout_arguments(sub.add_parser("video-cutout", help="cut museum objects out of their photographs (needs the optional matting packages)"))
    add_track_arguments(sub.add_parser("video-track", help="follow a region through a clip and write its path to track.json (needs vidkit[motion])"))
    add_proxy_arguments(sub.add_parser("video-proxy", help="make small all-intra proxies of footage files to look at and seek quickly"))
    add_bench_arguments(sub.add_parser("video-bench", help="benchmark frame rendering and full build performance of a project"))
    add_bench_arguments(sub.add_parser("bench", help="benchmark frame rendering and full build performance of a project (alias)"))


def _run_video_command(args: argparse.Namespace, reporter=None) -> int | None:
    """Run the command of a project or a rendered file and return its exit code; `None` when the command is another one."""
    active = reporter or ConsoleReporter()
    runs = {"fx-demos": lambda: _fx_demos(args), "video-cutout": lambda: run_video_cutout(args, reporter=active), "video-check": lambda: run_video_check(args, reporter=active), "video-doctor": lambda: run_video_doctor(args, reporter=active), "video-sound": lambda: run_video_sound(args, reporter=active), "video-motion": lambda: run_video_motion(args, reporter=active), "video-frame": lambda: run_video_frame(args, reporter=active), "video-scene": lambda: run_video_scene(args, workers_for(available_cores(), args.workers), reporter=active),
            "video-review": lambda: run_video_review(args, reporter=active), "video-storyboard": lambda: run_video_storyboard(args, reporter=active), "video-scenes-migrate": lambda: run_video_scenes_migrate(args, reporter=active), "video-scenes-units": lambda: run_video_scenes_units(args, reporter=active), "video-scenes-split": lambda: run_video_scenes_split(args, reporter=active), "video-describe": lambda: run_video_describe(args, reporter=active), "video-new": lambda: run_video_new(args, reporter=active), "video-next": lambda: run_video_next(args), "video-pacing": lambda: run_video_pacing(args, reporter=active), "video-join-voice": lambda: run_video_join_voice(args), "video-make": lambda: run_video_make(args, workers_for(available_cores(), args.workers), reporter=active), "video-subtitles": lambda: run_video_subtitles(args, reporter=active), "video-retime": lambda: run_video_retime(args),
            "video-build": lambda: run_video_build(args, workers_for(available_cores(), args.workers), reporter=active),
            "video-track": lambda: run_video_track(args, reporter=active),
            "video-proxy": lambda: run_video_proxy(args, reporter=active),
            "video-bench": lambda: run_video_bench(args, workers_for(available_cores(), args.workers)),
            "bench": lambda: run_video_bench(args, workers_for(available_cores(), args.workers))}
    if args.command not in runs:
        return None
    if getattr(args, "json", False) and isinstance(active, JsonReporter):
        return run_with_json(active, args.command, runs[args.command])
    return runs[args.command]()


def _utf8_output() -> None:
    """Write UTF-8 when stdout or stderr is redirected (a log file or a pipe): on Windows such a stream is cp1252 and a Vietnamese finding stopped `video-make` with
    `UnicodeEncodeError`; a terminal keeps its own encoding.

    >>> _utf8_output()
    """
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure") and not stream.isatty():
            stream.reconfigure(encoding="utf-8", errors="replace")


def main(argv: list[str] | None = None) -> int:
    """`python -m vidkit build --image A --caption B --source C --out D`; returns the exit code.

    >>> import tempfile
    >>> main(["build", "--image", "/nonexistent.png", "--caption", "a", "--source", "b", "--out", tempfile.mkdtemp()])
    1
    """
    _utf8_output()
    parser = argparse.ArgumentParser(prog="vidkit")
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build", help="build the walking-skeleton clip")
    b.add_argument("--image", required=True, type=Path, help="the picture to show")
    b.add_argument("--caption", required=True, help="the caption text")
    b.add_argument("--source", required=True, help="the source line (platform and link or museum)")
    b.add_argument("--out", required=True, type=Path, help="the .mkv to write")
    b.add_argument("--seconds", type=float, default=2.0, help="length of the clip in seconds (default: 2.0)")    # demo defaults: this command only builds the walking-skeleton clip; real builds take a niche pack (D-077)
    b.add_argument("--width", type=int, default=1080, help="frame width in pixels (default: 1080)")
    b.add_argument("--height", type=int, default=1920, help="frame height in pixels (default: 1920)")
    b.add_argument("--fps", type=int, default=30, help="frames per second (default: 30)")
    b.add_argument("--workers", type=int, default=None, help="processes that render frames at once (default: every core but one)")
    _add_video_commands(sub)
    args = parser.parse_args(argv)
    reporter = make_reporter(args)
    handled = _run_video_command(args, reporter)
    if handled is not None:
        return handled
    try:
        result = compose(workers_for(available_cores(), args.workers)).build(BuildRequest(args.image, args.caption, args.source, args.out, Composition(args.width, args.height, args.fps, args.seconds)))
    except VidkitError as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
    print(f"wrote {result.video}")
    return 0
