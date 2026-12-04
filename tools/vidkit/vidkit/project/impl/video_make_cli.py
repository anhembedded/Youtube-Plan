"""The `video-make` command: the whole build of one video in one command (D-056, VK-31)."""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

from vidkit.assets import MarkdownAssetRegister
from vidkit.audio import SrtReader, SrtWriter
from vidkit.core import VidkitError
from vidkit.media import FallbackProbe, FfmpegFrameGrabber, FfmpegInfoProbe, FfmpegMeter, FfmpegSoundMixer, FfprobeProbe
from vidkit.render import MonotonicStopwatch

from .scene_cache_wiring import positive_gb
from ..contracts.commands import BuildCommand, MakeCommand, SubtitlesCommand
from ..contracts.delivery import DeliveryPolicy
from ..contracts.niche_packs import NichePackLoader
from ..contracts.review import VideoReviewer
from ..models.options import BuildOptions, MakeOptions, SubtitlesOptions
from .runtime import available_cores, renderer, workers_for
from .composition_delivery_policy import CompositionDeliveryPolicy
from .console_reporter import ConsoleReporter
from .encoder_choice import add_encoder_argument
from .file_project_checker import FileProjectChecker
from .json_build_manifest import JsonBuildManifest
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .render_adapters import (
    add_acceleration_argument, add_draft_scale_argument, add_motion_arguments, add_quality_argument, make_sampler, motion_settings, render_profile, scaled_project,
)
from .repo_root import find_repo_root
from .system_clock import SystemClock
from .video_build_cli import StandardBuildCommand, load_pack, run_video_build
from .video_review_cli import StandardVideoReviewer
from .voice_cli import StandardSubtitlesCommand, run_video_subtitles, subtitle_args

_ORIGINAL_RUN_VIDEO_BUILD = run_video_build
_ORIGINAL_RUN_VIDEO_SUBTITLES = run_video_subtitles

__all__ = ["StandardMakeCommand", "add_make_arguments", "run_video_make"]


def add_make_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-make`.

    >>> p = argparse.ArgumentParser(); add_make_arguments(p); p.parse_args(["f"]).quality
    'sample'
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    add_quality_argument(parser)
    add_motion_arguments(parser)
    add_encoder_argument(parser)
    add_acceleration_argument(parser)
    add_draft_scale_argument(parser)
    parser.add_argument("--workers", type=int, default=None, help="how many frames to draw at once (default: the processor cores this machine offers)")
    parser.add_argument("--accept", action="store_true", help="accept subtitles that were noted for a listen")
    parser.add_argument("--no-sheets", action="store_true", help="do not write the contact sheets")
    parser.add_argument("--clips", type=Path, default=None, help="the folder of the scene clips the voice was joined from: the subtitles are timed clip by clip (see video-subtitles --clips)")
    parser.add_argument("--longest-pauses", nargs="+", default=[], metavar="SC-n", help="with --clips: scenes whose sentence ends are their longest pauses (see video-subtitles)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    parser.add_argument("--audio-only", action="store_true", help="re-mix audio and remux it, with the subtitle track, onto the existing MKV without re-rendering video frames")
    parser.add_argument("--estimate-only", action="store_true", help="check the inputs, print how long the build would take and stop: no subtitles are made and no file is written")
    parser.add_argument("--scene-cache", choices=("off", "on"), default="off", help="draw only the scenes that changed and read the others from build/cache/scenes (D-205)")
    parser.add_argument("--scene-cache-gb", type=positive_gb, default=8.0, help="the most the scene cache may hold, in GiB")
    parser.add_argument("--verify-scene-cache", action="store_true", help="draw every scene and compare each stored segment frame by frame")
    parser.add_argument("--clear-scene-cache", action="store_true", help="delete the scene cache before the build")
    add_json_argument(parser)


class _BuildMockBridge(BuildCommand):
    """Bridge legacy mock of run_video_build."""

    def __init__(self, func, workers: int | None = None) -> None:
        self._func = func
        self._workers = workers or 1

    def run(self, options: BuildOptions) -> int:
        ns = argparse.Namespace(
            folder=options.folder,
            quality=options.quality,
            encoder=options.encoder,
            accel=options.accel,
            workers=options.workers,
            repo=options.repo,
            lint_only=options.lint_only,
            draft_scale=options.draft_scale,
            audio_only=options.audio_only,
            estimate_only=options.estimate_only,
            gl=options.motion.gl,
            motion_cache_gb=options.motion.cache_gb,
            scene_cache=options.scene_cache,
            scene_cache_gb=options.scene_cache_gb,
            verify_scene_cache=options.verify_scene_cache,
            clear_scene_cache=options.clear_scene_cache,
        )
        return self._func(ns, workers=self._workers)


class _SubtitlesMockBridge(SubtitlesCommand):
    """Bridge legacy mock of run_video_subtitles."""

    def __init__(self, func) -> None:
        self._func = func

    def run(self, options: SubtitlesOptions) -> int:
        ns = subtitle_args(
            folder=options.folder,
            accept=options.accept,
            repo=options.repo,
            clips=options.clips,
            longest_pauses=options.longest_pauses,
        )
        return self._func(ns)


class _PackMockBridge(NichePackLoader):
    """Bridge legacy mock of load_pack."""

    def __init__(self, func, repo: Path) -> None:
        self._func = func
        self._repo = repo

    def load(self, niche: str):
        return self._func(type("_MockProj", (), {"niche": niche})(), self._repo)


def _prep_subtitles(project, repo: Path, options: MakeOptions, manifest, cmd=None, reporter=None) -> int:
    if (project.folder / manifest.NAME).is_file() and not manifest.check(project):
        msg = "the manifest says the voice, the script and the subtitles are as they were at the last build: the subtitles are kept"
        if reporter is not None:
            reporter.info(msg)
        else:
            print(msg)
        return 0
    if cmd:
        return cmd.run(options.to_subtitles_options())
    return run_video_subtitles(subtitle_args(folder=options.folder, accept=options.accept, repo=repo, clips=options.clips, longest_pauses=options.longest_pauses))


def _delivery_of(project, suffix: str, policy: DeliveryPolicy):
    """`(video, plan, delivery SRT or None)` of the build of `project` whose outputs carry `suffix`."""
    plan = policy.plan(project)
    srt = project.output / policy.srt_name(project.name, suffix, plan) if plan.speech else None
    return project.output / f"{project.name}{suffix}.mkv", plan, srt


def _sha_of(path: Path) -> str | None:
    if not path.is_file():
        return None
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def _review_and_record(project, repo: Path, options: MakeOptions, pack, watch: MonotonicStopwatch, t_start: float, reviewer=None, manifest=None, reporter=None) -> int:
    rep = reporter or ConsoleReporter()
    profile = render_profile(options.quality, options.draft_scale)
    suffix = profile.suffix
    video, plan, srt = _delivery_of(project, suffix, CompositionDeliveryPolicy())
    review_opts = options.to_review_options(video, out=project.output / f"sheets{suffix}", plan=plan, srt=srt)
    rev = reviewer or StandardVideoReviewer(FallbackProbe(FfprobeProbe(), FfmpegInfoProbe()), JsonNichePackLoader(repo), FfmpegMeter(), FfmpegFrameGrabber(reporter=rep), SrtReader(), rep, find_repo_root)
    res = rev.review(review_opts)
    if not profile.delivers:
        rep.info(f"{suffix[1:]} build: build-manifest.json not written, so video-next knows the final build is still pending")
        return res.exit_code
    man = manifest or JsonBuildManifest(repo, SystemClock())
    sampler_name = type(make_sampler(options.accel, quality=options.quality)).__name__
    path = man.write(project, video, res.facts, res.levels, res.rows, sampler=sampler_name, delivery=plan, srt=srt)
    rep.info(f"wrote {path}")
    rep.record_output("manifest", path)
    return res.exit_code


class StandardMakeCommand(MakeCommand):
    """The steps of D-056 for one project: check, subtitles, build, review, manifest (EPIC-016C)."""

    def __init__(
        self,
        project_loader,
        pack_loader,
        checker_factory,
        manifest_factory,
        subtitles_cmd: SubtitlesCommand,
        build_cmd: BuildCommand,
        reviewer: VideoReviewer,
        reporter,
        repo_finder=find_repo_root,
        delivery_policy: DeliveryPolicy | None = None,
    ) -> None:
        self._policy = delivery_policy or CompositionDeliveryPolicy()
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._checker_factory = checker_factory
        self._manifest_factory = manifest_factory
        self._subtitles_cmd = subtitles_cmd
        self._build_cmd = build_cmd
        self._reviewer = reviewer
        self._reporter = reporter
        self._repo_finder = repo_finder

    def _step(self, number: int, text: str) -> None:
        self._reporter.info(f"\n== step {number}: {text}")

    def _run_step1(self, project, pack, watch) -> bool:
        t1 = watch.seconds()
        self._step(1, "check the inputs")
        checker = self._checker_factory(pack.script.dropped) if callable(self._checker_factory) else self._checker_factory
        problems = checker.check(project)
        for f in problems:
            self._reporter.info(f"{f.severity.upper()} {f.code}: {f.message}")
            self._reporter.record_finding(f.code, f.severity, f.message, getattr(f, "scene", None), getattr(f, "second", None), getattr(f, "file", None), getattr(f, "fix", None), getattr(f, "pointer", None))
        if any(f.severity == "error" for f in problems):
            return False
        self._reporter.info(f"step 1 completed in {watch.seconds() - t1:.2f} s")
        return True

    def _run_step2(self, project, repo, options, manifest, watch) -> int:
        t2, delivers = watch.seconds(), render_profile(options.quality, options.draft_scale).delivers
        self._step(2, "subtitles")
        if project.timeline:                  # the captions are made by the build from the text of the voice lines (VK-167)
            self._reporter.info("a timeline project makes its captions in the build, from the text of its voice lines: nothing to do here")
            return 0
        if not delivers and Path(project.subtitles).is_file():
            self._reporter.info("a preview or draft build writes no input: the subtitles are used as they are, even if the voice or the script changed since they were made")
            return 0
        code = _prep_subtitles(project, repo, options, manifest, self._subtitles_cmd, reporter=self._reporter)
        if not code:
            self._reporter.info(f"step 2 completed in {watch.seconds() - t2:.2f} s")
            if delivers and not options.audio_only:            # a refused new sound leaves the old build and its manifest as they were
                (project.folder / manifest.NAME).unlink(missing_ok=True)
        return code

    def _run_step3(self, options, watch, project=None, manifest=None) -> int:
        t3 = watch.seconds()
        self._step(3, "build, lint, render and check the file")
        replaces = project is not None and options.audio_only and render_profile(options.quality, options.draft_scale).delivers
        video = project.output / f"{project.name}.mkv" if replaces else None
        before = _sha_of(video) if replaces else None
        code = self._build_cmd.run(options.to_build_options())
        if not code:
            self._reporter.info(f"step 3 completed in {watch.seconds() - t3:.2f} s")
        if replaces and _sha_of(video) != before:    # the old manifest describes another file now; step 5 writes the new one if the review gets there
            (project.folder / manifest.NAME).unlink(missing_ok=True)
        return code

    def _run_steps4_5(self, project, repo, options, pack, manifest, watch, t_start) -> int:
        if hasattr(_review_and_record, "mock_calls"):
            return _review_and_record(project, repo, options, pack, watch, t_start)
        profile = render_profile(options.quality, options.draft_scale)
        suffix = profile.suffix
        self._step(4, "review the video and draw the sheets")
        t4 = watch.seconds()
        video, plan, srt = _delivery_of(project, suffix, self._policy)
        review_opts = options.to_review_options(video, out=project.output / f"sheets{suffix}", plan=plan, srt=srt)
        res = self._reviewer.review(review_opts)
        self._reporter.info(f"review checks completed in {watch.seconds() - t4:.2f} s")
        self._step(5, "manifest")
        if not profile.delivers:
            self._reporter.info(f"{suffix[1:]} build: build-manifest.json not written, so video-next knows the final build is still pending")
        else:
            t5 = watch.seconds()
            sampler_name = type(make_sampler(options.accel, quality=options.quality)).__name__
            path = manifest.write(project, video, res.facts, res.levels, res.rows, sampler=sampler_name, delivery=plan, srt=srt)
            self._reporter.info(f"wrote {path} in {watch.seconds() - t5:.2f} s")
            self._reporter.record_output("manifest", path)
        self._reporter.info(f"video-make total: {watch.seconds() - t_start:.2f} s")
        return res.exit_code

    def run(self, options: MakeOptions) -> int:
        """Run the 5-step video-make pipeline."""
        try:
            watch, t_start = MonotonicStopwatch(), MonotonicStopwatch().seconds()
            repo = options.repo or self._repo_finder(options.folder)
            project = self._project_loader.load(options.folder)
            scaled_project(project, options.draft_scale, quality=options.quality)
            pack = self._pack_loader.load(project.niche)
            if not self._run_step1(project, pack, watch):
                return 1
            manifest = self._manifest_factory(repo) if callable(self._manifest_factory) else self._manifest_factory
            if options.estimate_only:                       # writes nothing: no subtitles are made, and no review or manifest follows
                self._reporter.info("estimate only: the subtitles step is skipped (it writes files); the review and the manifest do not run")
                return self._run_step3(options, watch)
            code = self._run_step2(project, repo, options, manifest, watch) or self._run_step3(options, watch, project, manifest)
            if code:
                return code
            return self._run_steps4_5(project, repo, options, pack, manifest, watch, t_start)
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None))
            return 1


def _options_from_args(args: argparse.Namespace, workers: int | None = None) -> MakeOptions:
    return MakeOptions(
        folder=args.folder,
        quality=getattr(args, "quality", "sample"),
        encoder=getattr(args, "encoder", "auto"),
        accel=getattr(args, "accel", "auto"),
        workers=workers if workers is not None else getattr(args, "workers", None),
        accept=getattr(args, "accept", False),
        no_sheets=getattr(args, "no_sheets", False),
        clips=getattr(args, "clips", None),
        longest_pauses=tuple(getattr(args, "longest_pauses", ())),
        repo=getattr(args, "repo", None),
        draft_scale=getattr(args, "draft_scale", 1.0),
        audio_only=getattr(args, "audio_only", False),
        estimate_only=getattr(args, "estimate_only", False),
        motion=motion_settings(args),
        scene_cache=getattr(args, "scene_cache", "off"),
        scene_cache_gb=getattr(args, "scene_cache_gb", 8.0),
        verify_scene_cache=getattr(args, "verify_scene_cache", False),
        clear_scene_cache=getattr(args, "clear_scene_cache", False),
    )


def _detect_overrides(workers: int | None = None) -> tuple[BuildCommand | None, SubtitlesCommand | None]:
    build_ov = _BuildMockBridge(run_video_build, workers) if (run_video_build is not _ORIGINAL_RUN_VIDEO_BUILD or hasattr(run_video_build, "mock_calls")) else None
    subs_ov = _SubtitlesMockBridge(run_video_subtitles) if (run_video_subtitles is not _ORIGINAL_RUN_VIDEO_SUBTITLES or hasattr(run_video_subtitles, "mock_calls")) else None
    return build_ov, subs_ov


def run_video_make(args: argparse.Namespace, workers: int | None = None, reporter=None) -> int:
    """The steps of D-056 for one project, stopping at the first that fails.

    >>> run_video_make.__name__
    'run_video_make'
    """
    rep = reporter or ConsoleReporter()
    opts = _options_from_args(args, workers)
    build_ov, subs_ov = _detect_overrides(workers)
    repo = opts.repo or find_repo_root(opts.folder)
    project_loader = JsonProjectLoader(repo)
    pack_loader = _PackMockBridge(load_pack, repo) if hasattr(load_pack, "mock_calls") else JsonNichePackLoader(repo)
    checker_factory = lambda dropped: FileProjectChecker(MarkdownAssetRegister(dropped=dropped))
    manifest_factory = lambda r: JsonBuildManifest(r, SystemClock())
    probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
    meter = FfmpegMeter()
    reviewer = StandardVideoReviewer(probe, pack_loader, meter, FfmpegFrameGrabber(reporter=rep), SrtReader(), rep, find_repo_root)
    actual_workers = workers_for(available_cores(), opts.workers)
    cmd = StandardMakeCommand(
        project_loader=project_loader,
        pack_loader=pack_loader,
        checker_factory=checker_factory,
        manifest_factory=manifest_factory,
        subtitles_cmd=subs_ov or StandardSubtitlesCommand(project_loader, pack_loader, rep, find_repo_root),
        build_cmd=build_ov or StandardBuildCommand(project_loader, pack_loader, rep, renderer(actual_workers), probe, FfmpegSoundMixer(), SrtReader(), SrtWriter(), find_repo_root),
        reviewer=reviewer,
        reporter=rep,
        repo_finder=find_repo_root,
    )
    return cmd.run(opts)
