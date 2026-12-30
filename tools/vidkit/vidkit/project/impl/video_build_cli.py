"""The `video-build` command: build, lint, render, mix and check the video of a project."""
from __future__ import annotations

import argparse
import sys
from collections.abc import Callable
from dataclasses import replace
from pathlib import Path

from vidkit.assets import CachedNaturalEarthSource, FileFontSource, ImageStore, MarkdownAssetRegister
from vidkit.audio import CueClipper, DeliveryCueClipper
from vidkit.core import Ctx, MotionCache, FocusCropPlanner, PaddedLanczosSampler, PillowCanvasFactory, PillowFrameBlender, PillowTextRenderer, PlannedCameraFactory, SmoothStep, SubtitleTrack, VidkitError
from vidkit.media import ContentAddressedMotionCache, FallbackMotionCache, FfmpegEncoder, FfmpegFootageSource, FfmpegInfoProbe, FfmpegLevelMeter, FfmpegRemuxer, FfmpegSoundMixer, FfmpegSubtitleExtractor, FfprobeProbe, FallbackProbe, RemotionMotionRenderer
from vidkit.qa import DeliveryChecker, DeliveryChecks, ProbeFactsChecker, RuleLinter
from vidkit.render import MonotonicStopwatch
from vidkit.scene import CumulativeBoundary

from ..contracts.commands import BuildCommand
from ..contracts.delivery import DeliveryPolicy
from ..contracts.delivery_record import DeliveryRecord
from ..contracts.motion_preparer import MotionPreparer
from ..contracts.run_estimator import RunEstimator
from ..contracts.run_history import RunHistory
from ..contracts.timeline_lint import TimelineLinter
from ..contracts.zone_provider import ZoneProvider
from ..models.options import BuildOptions
from ..models.render_profile import MotionSettings
from .audio_mix_cache import cached_mix
from .cinematic_continuity import continuity_findings
from .build_delivery_files import BuildDeliveryFiles
from .composition_delivery_policy import CompositionDeliveryPolicy
from .console_reporter import ConsoleReporter
from .json_delivery_record import JsonDeliveryRecord
from .lint_rule_set import lint_rules
from .encoder_choice import add_encoder_argument, choose_codec, make_encoder
from .output_mode import add_json_argument
from .pack_zone_provider import PackZoneProvider
from .render_adapters import (
    add_acceleration_argument, add_draft_fps_argument, add_draft_scale_argument, add_motion_arguments, add_safe_zone_argument, add_quality_argument, encode_profile, make_blender, make_sampler, make_warper, motion_settings,
    render_profile, resolve_gl, scaled_project,
)
from .sequential_motion_preparer import SequentialMotionPreparer
from .silent_audio_planner import SilentAudioPlanner
from .json_niche_pack_loader import JsonNichePackLoader
from .jsonl_run_history import JsonlRunHistory
from .json_project_loader import JsonProjectLoader
from .policy_map_checker import PolicyMapChecker
from .layer_factories import standard_layer_registry
from .project_audio_planner import ProjectAudioPlanner
from .project_scene_builder import ProjectSceneBuilder
from .scene_file_reader import SceneFileReader
from .timeline_wiring import timeline_builder
from .repo_root import find_repo_root
from .scene_cache_wiring import positive_gb, with_scene_cache
from .runtime import available_cores, workers_for
from .standard_run_estimator import StandardRunEstimator, size_text
from .standard_timeline_linter import StandardTimelineLinter
from .standard_timeline_view_builder import StandardTimelineViewBuilder
from .transition_factories import standard_transition_registry

__all__ = ["StandardBuildCommand", "add_build_arguments", "compose_video", "lint_rules", "load_pack", "run_video_build", "script_readers"]

def add_build_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-build`.

    >>> p = argparse.ArgumentParser(); add_build_arguments(p); p.parse_args(["folder"]).quality
    'sample'
    """
    parser.add_argument("folder", type=Path, help="the project folder (holds project.json and scenes.json)")
    add_quality_argument(parser)
    add_motion_arguments(parser)
    add_encoder_argument(parser)
    add_acceleration_argument(parser)
    add_draft_scale_argument(parser)
    add_draft_fps_argument(parser)
    parser.add_argument("--profile", choices=("smoke360p5", "preview480p10", "pilot720p15", "final1080p24"), default=None, help="named render profile overriding size, fps and encoder preset together")
    add_safe_zone_argument(parser)
    parser.add_argument("--workers", type=int, default=None, help="how many frames to draw at once (default: the processor cores this machine offers)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    parser.add_argument("--lint-only", action="store_true", help="build the scenes and lint them without rendering")
    parser.add_argument("--audio-only", action="store_true", help="re-mix audio and remux it, with the subtitle track, onto the existing MKV without re-rendering video frames")
    parser.add_argument("--no-audio", "--images-only", dest="no_audio", action="store_true", help="skip audio planning and mixing for fast draft/image review")
    parser.add_argument("--estimate-only", action="store_true", help="print how long the build would take and stop: no motion is rendered and no file is written")
    parser.add_argument("--scene-cache", choices=("off", "on"), default="off", help="draw only the scenes that changed and read the others from build/cache/scenes (D-205)")
    parser.add_argument("--scene-cache-gb", type=positive_gb, default=8.0, help="the most the scene cache may hold, in GiB (the oldest segments go first)")
    parser.add_argument("--verify-scene-cache", action="store_true", help="draw every scene and compare each stored segment frame by frame (implies --scene-cache on)")
    parser.add_argument("--clear-scene-cache", action="store_true", help="delete the scene cache before the build")
    add_json_argument(parser)


def _map_source(project) -> CachedNaturalEarthSource:
    proj_dir = Path(project.folder)
    dirs = [proj_dir]
    if getattr(project, "images", None):
        dirs.append(Path(project.images))
    try:
        repo = find_repo_root(proj_dir)
    except VidkitError:
        repo = None
    if repo is not None:
        dirs.append(repo / "tools" / "vidkit" / "cache" / "natural_earth")
    return CachedNaturalEarthSource(search_dirs=dirs)


def _motion_cache(project, motion: MotionSettings, quality: str, reporter=None) -> MotionCache | None:
    proj_dir = Path(project.folder)
    try:
        repo = find_repo_root(proj_dir)
    except VidkitError:
        return None
    gl, root, folder = resolve_gl(motion.gl, sys.platform, quality), repo / "tools" / "vidkit" / "remotion", proj_dir / "build" / "motion_cache"
    cache = ContentAddressedMotionCache(folder, RemotionMotionRenderer(root, gl=gl))
    if gl == "null":
        return cache
    return FallbackMotionCache(cache, ContentAddressedMotionCache(folder, RemotionMotionRenderer(root, gl="null")), reporter or ConsoleReporter())


def script_readers(pack) -> tuple[MarkdownScriptVoiceReader, MarkdownPauseMarkReader]:
    """Build matching voice and pause-mark readers from `pack.script` (D-180).

    >>> script_readers.__name__
    'script_readers'
    """
    s = pack.script
    return MarkdownScriptVoiceReader(s.heading, s.name_pattern, s.column), MarkdownPauseMarkReader(s.heading, s.name_pattern, s.column)


def compose_video(project, pack, accel: str = "auto", quality: str = "sample", motion: MotionSettings | None = None, reporter=None, audio_planner=None, dry: bool = True):
    """Wire the builder and the context for a project from the pack of its niche; returns `(built video, ctx, linter)`. The pack decides the look, the font, the cap on
    a picture file, the focus of the camera, the join, the subtitle style, the loudness and which lint rules run with which limits (VK-36).

    >>> compose_video.__name__
    'compose_video'
    """
    rep = reporter or ConsoleReporter()
    cache = _motion_cache(project, motion or MotionSettings(), quality, reporter=rep)
    ctx = Ctx(pack.theme, FileFontSource(pack.font_family, fonts=pack.fonts, niche_dir=pack.niche_dir), rep, PillowTextRenderer(), PillowCanvasFactory(), warper=make_warper(accel, quality))
    scenes = ProjectSceneBuilder(ImageStore(pack.assets.max_image_bytes), standard_layer_registry(pack.theme, _map_source(project)), standard_transition_registry(), make_sampler(accel, quality=quality),
                                 make_blender(accel), PlannedCameraFactory(FocusCropPlanner(pack.focus_height, project.height), SmoothStep()), CumulativeBoundary(), pack,
                                 PolicyMapChecker(pack.map), FfmpegFootageSource(Path(project.folder) / "build" / "footage"), cache)
    planner = SilentAudioPlanner() if (dry and audio_planner is None) else (audio_planner or ProjectAudioPlanner(FfmpegLevelMeter(), pack))
    if not project.timeline:
        raise VidkitError(f"the project {project.folder} has no `timeline.json`: the `scenes.json` path was removed (D-213)", file=str(project.folder / "project.json"),
                          fix="write `inputs.timeline` in project.json and build from a timeline (docs/TUTORIAL.md §5c); the last version that built `scenes.json` is commit f1d9635")
    built = timeline_builder(scenes, planner, pack, dry, portrait=getattr(project, "height", 0) > getattr(project, "width", 0)).build(project)
    return replace(built, motion_cache=cache), ctx, RuleLinter(lint_rules(pack, ctx, built.origins, built.motion_texts))


def load_pack(project, repo: Path):
    """The niche pack of a project, found by its `niche` name.

    >>> load_pack.__name__
    'load_pack'
    """
    return JsonNichePackLoader(repo).load(project.niche)


class StandardBuildCommand(BuildCommand):
    """Build, lint, render and check the video of a project (EPIC-016C)."""

    def __init__(
        self,
        project_loader,
        pack_loader,
        reporter,
        renderer,
        probe,
        sound_mixer,
        srt_reader,
        srt_writer,
        repo_finder=find_repo_root,
        remuxer=None,
        motion_preparer: MotionPreparer | None = None,
        delivery_policy: DeliveryPolicy | None = None,
        cue_clipper: CueClipper | None = None,
        delivery_record: DeliveryRecord | None = None,
        delivery_checks: DeliveryChecker | None = None,
        run_estimator: RunEstimator | None = None,
        history_factory: Callable[[Path], RunHistory] | None = None,
        timeline_linter: TimelineLinter | None = None,
        zone_provider: ZoneProvider | None = None,
    ) -> None:
        self._policy = delivery_policy or CompositionDeliveryPolicy()
        self._clipper = cue_clipper or DeliveryCueClipper()
        self._record = delivery_record or JsonDeliveryRecord()
        self._checks = delivery_checks or DeliveryChecks(FfmpegSubtitleExtractor())
        self._timeline_linter = timeline_linter or StandardTimelineLinter(StandardTimelineViewBuilder(), lambda pack: MarkdownAssetRegister(dropped=pack.script.dropped))
        self._project_loader, self._pack_loader, self._zones = project_loader, pack_loader, zone_provider or PackZoneProvider()
        self._reporter = reporter
        self._renderer = renderer
        self._probe = probe
        self._sound_mixer = sound_mixer
        self._srt_reader, self._srt_writer = srt_reader, srt_writer
        self._repo_finder = repo_finder
        self._remuxer = remuxer or FfmpegRemuxer()
        self._preparer = motion_preparer or SequentialMotionPreparer(reporter, MonotonicStopwatch())
        self._estimator = run_estimator or StandardRunEstimator()
        self._history_for = history_factory or (lambda out: JsonlRunHistory(out / "run-times.jsonl"))

    @staticmethod
    def _cache_limit(options: BuildOptions) -> int | None:
        """Only a full delivery build trims the motion cache: a preview or draft must not throw away the sequences of the delivery build (VK-95)."""
        if not render_profile(options.quality, options.draft_scale, options.draft_fps, options.safe_zone).delivers:
            return None
        return int(options.motion.cache_gb * 2**30)

    def _phase(self, phases: dict[str, float] | None, name: str, seconds: float) -> None:
        """Print `phase <name>: N s` and keep the seconds for the run-time history."""
        self._reporter.info(f"phase {name}: {seconds:.2f} s")
        if phases is not None:
            phases[name] = seconds

    def _render_or_remux(self, options: BuildOptions, built, ctx, video: Path, track: Path, watch: MonotonicStopwatch,
                         subtitle: SubtitleTrack | None = None, phases: dict[str, float] | None = None, codec: str | None = None, zones: tuple = ()) -> None:
        t3 = watch.seconds()
        if options.audio_only:
            if not video.exists():
                raise VidkitError(f"cannot use --audio-only: {video} does not exist", file=str(video), fix="run a full build before --audio-only")
            facts, composition = self._probe.facts(video), built.scene.composition
            if (facts.width, facts.height) != (composition.width, composition.height):
                raise VidkitError(f"cannot use --audio-only: existing video is {facts.width}x{facts.height} but the composition is {composition.width}x{composition.height}",
                                  file=str(video), fix="run a full build because the frame size changed")
            existing_sec = facts.duration
            frame_tol = 1.0 / max(1, built.scene.composition.fps)
            if abs(existing_sec - built.seconds) > frame_tol:
                raise VidkitError(f"cannot use --audio-only: existing video is {existing_sec:.2f} s but scenes total {built.seconds:.2f} s (exceeds +/-1 frame)", file=str(video), fix="run a full build because video duration changed")
            self._remuxer.remux_audio(video, track, video, built.seconds, subtitle)
            self._reporter.info(f"phase audio remux: {watch.seconds() - t3:.2f} s")
            return
        self._preparer.prepare(built, self._cache_limit(options))
        self._phase(phases, "motion render", watch.seconds() - t3)
        t3 = watch.seconds()
        encoder = make_encoder(options, encode_profile(options.quality), reporter=self._reporter, subtitle=subtitle, codec=codec, zones=zones)
        renderer_inst = self._renderer(options.workers) if callable(self._renderer) else self._renderer
        renderer_inst = with_scene_cache(options, ctx, renderer_inst, self._reporter)
        renderer_inst.render(built.scene, ctx, encoder, track, video)
        self._phase(phases, "render and encode", watch.seconds() - t3)

    def run(self, options: BuildOptions) -> int:
        """Run video build pipeline."""
        try:
            watch = MonotonicStopwatch()
            t_start, t0 = watch.seconds(), watch.seconds()
            repo = options.repo or self._repo_finder(options.folder)
            profile = render_profile(options.quality, options.draft_scale, options.draft_fps, options.safe_zone)
            project = scaled_project(self._project_loader.load(options.folder), options.draft_scale, quality=options.quality, draft_fps=options.draft_fps)
            sampler_name = type(make_sampler(options.accel, quality=options.quality)).__name__
            self._reporter.info(f"sampler: {sampler_name} (quality={options.quality}, size={project.width}x{project.height})")
            pack = self._pack_loader.load(project.niche)
            zones = self._zones.zones(pack, (project.width, project.height)) if options.safe_zone else ()
            if options.audio_only and options.no_audio:
                raise VidkitError("cannot combine --audio-only with --no-audio/--images-only", fix="choose one mode")
            extra = {"dry": True} if options.estimate_only else ({"dry": False, "audio_planner": SilentAudioPlanner()} if options.no_audio else {"dry": False})
            built, ctx, linter = compose_video(project, pack, accel=options.accel, quality=options.quality, motion=options.motion, reporter=self._reporter, **extra)
            phases: dict[str, float] = {}
            self._phase(phases, "scene build", watch.seconds() - t0)
            t1 = watch.seconds()
            findings = [*linter.run(built.scene), *self._timeline_linter.findings(built, project, pack)]
            for ci in (continuity_findings(built.scene) if hasattr(built.scene, "scenes") else ()):
                self._reporter.info(f"WARNING LINT-CAM-CONT {ci['scene']} {ci['second']:.1f} s: {'; '.join(ci['problems'])}")
                self._reporter.record_finding("LINT-CAM-CONT", "warning", "; ".join(ci["problems"]), ci["scene"], ci["second"], None, "match rendered crops/speeds or declare camera.continuity", None)
            self._phase(phases, "lint", watch.seconds() - t1)
            for f in findings:
                self._reporter.info(f"{f.severity.upper()} {f.code} {f.scene} {f.second if f.second is None else format(f.second, '.1f')} s: {f.message}")
                self._reporter.record_finding(f.code, f.severity, f.message, getattr(f, "scene", None), getattr(f, "second", None), getattr(f, "file", None), getattr(f, "fix", None), getattr(f, "pointer", None))
            if options.lint_only or any(f.severity == "error" for f in findings):
                return 1 if any(f.severity == "error" for f in findings) else 0
            codec = None if options.audio_only else choose_codec(options, reporter=self._reporter)
            self._estimate(options, project, built, ctx, codec, phases)
            if options.estimate_only:
                return 0
            return self._deliver(options, project, built, ctx, profile.suffix, watch, t_start, phases, codec, zones)
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None), getattr(e, "pointer", None))
            return 1

    def _estimate(self, options: BuildOptions, project, built, ctx, codec: str | None, phases: dict[str, float]) -> None:
        """Print and record the estimate before the build (VK-112); `--audio-only` draws no frames, so it has none. Writes no file."""
        if codec is None:
            if options.estimate_only:
                self._reporter.info("estimate: none, --audio-only draws no frames")
            return
        history = self._history_for(project.output)
        found = self._estimator.estimate(built, options.quality, codec, workers_for(available_cores(), options.workers), history)
        self._reporter.info(found.line())
        self._reporter.record_data("estimate", found.to_dict())

    def _remember(self, options: BuildOptions, project, built, codec: str | None, phases: dict[str, float]) -> None:
        """Add this build to the run-time history."""
        if options.audio_only or codec is None:
            return
        composition = built.scene.composition
        self._history_for(project.output).append({"quality": options.quality, "workers": workers_for(available_cores(), options.workers), "encoder": codec,
                                                  "frames": composition.frames, "size": size_text(composition), "phases": phases})

    def _deliver(self, options: BuildOptions, project, built, ctx, suffix: str, watch: MonotonicStopwatch, t_start: float,
                 phases: dict[str, float] | None = None, codec: str | None = None, zones: tuple = ()) -> int:
        """Mix the sound, make or remux the video with its subtitle track, put the delivery files in place and check the result."""
        out = project.output
        out.mkdir(parents=True, exist_ok=True)
        video = out / f"{project.name}{suffix}.mkv"
        files = BuildDeliveryFiles(self._policy, self._srt_reader, self._srt_writer, self._clipper, self._record)
        files.prepare(project, suffix, built.subtitle_setup, built.seconds)
        if options.audio_only:
            files.check_audio_only(video)
        t2 = watch.seconds()
        if options.no_audio:
            track = None
            self._reporter.info("phase audio mix: skipped (--no-audio)")
        else:
            track, _ = cached_mix(self._sound_mixer, built.cues, built.seconds, out / f"{project.name}{suffix}_mix.wav", built.loudness, self._reporter)
            self._phase(phases, "audio mix", watch.seconds() - t2)
        try:
            if not options.audio_only:                     # the old video is overwritten from here on
                files.invalidate()
            self._render_or_remux(options, built, ctx, video, track, watch, files.open(), phases, codec, zones)
            files.commit()
        finally:
            files.discard()
        if files.srt is None:
            self._reporter.info("subtitles: N/A - no speech")
        else:
            self._reporter.record_output("subtitles", files.srt)
        code = self._check_output(video, built.scene.composition, watch.seconds(), t_start, watch, files, phases, expect_audio=not options.no_audio)
        try:
            self._remember(options, project, built, codec, phases or {})
        except OSError as e:                        # the video is built and checked: a history that cannot be written does not fail it
            self._reporter.warn(f"run-times.jsonl not written: {e}")
        return code

    def _delivery_findings(self, video: Path, files: BuildDeliveryFiles) -> bool:
        """Record `DL-1` to `DL-3` and say whether one of them failed."""
        rows = [r for r in self._checks.rows(video, self._probe.facts(video), files.plan, files.expected) if r.id in ("DL-1", "DL-2", "DL-3")]
        for r in rows:
            self._reporter.info(f"{r.id} {r.verdict}: {r.check}: {r.value}")
            self._reporter.record_row(r.id, r.check, r.value, r.verdict)
        return any(r.verdict == "FLAG" for r in rows)

    def _check_output(self, video: Path, comp, t4: float, t_start: float, watch: MonotonicStopwatch, files: BuildDeliveryFiles, phases: dict[str, float] | None = None, expect_audio: bool = True) -> int:
        problems = ProbeFactsChecker(self._probe, expect_audio=expect_audio).check(video, comp)
        failed = self._delivery_findings(video, files)
        self._phase(phases, "file probe checks", watch.seconds() - t4)
        self._reporter.info(f"video-build total: {watch.seconds() - t_start:.2f} s")
        msg = f"{video}: {'matches its composition' if not problems else '; '.join(p.message for p in problems)}"
        self._reporter.info(msg)
        self._reporter.record_output("video", video)
        for p in problems:
            self._reporter.record_finding(getattr(p, "code", "CHECK"), p.severity, p.message, getattr(p, "scene", None), getattr(p, "second", None), str(video))
        return 1 if failed or any(p.severity == "error" for p in problems) else 0


def _apply_profile(args: argparse.Namespace) -> tuple[str, float, int | None]:
    quality = getattr(args, "quality", "sample")
    draft_scale = getattr(args, "draft_scale", 1.0)
    draft_fps = getattr(args, "draft_fps", None)
    profile_name = getattr(args, "profile", None)
    if not profile_name:
        return quality, draft_scale, draft_fps
    from .render_profiles import resolve_render_profile
    prof = resolve_render_profile(profile_name)
    if prof["preset"] == "medium":
        return "final", 1.0, None
    return "sample", prof["size"][1] / (360.0 * 3.0), prof["fps"]


def run_video_build(args: argparse.Namespace, workers: int | None = None, reporter=None) -> int:
    """Build the video of the project, lint it, render it with its sound and check the file; return the exit code.

    >>> run_video_build.__name__
    'run_video_build'
    """
    from .command_wiring import CommandWiring
    from ..models.options import BuildOptions
    repo = getattr(args, "repo", None)
    quality, draft_scale, draft_fps = _apply_profile(args)
    opts = BuildOptions(
        folder=args.folder,
        quality=quality,
        encoder=getattr(args, "encoder", "auto"),
        accel=getattr(args, "accel", "auto"),
        workers=workers if workers is not None else getattr(args, "workers", None),
        repo=repo,
        lint_only=getattr(args, "lint_only", False),
        draft_scale=draft_scale,
        draft_fps=draft_fps,
        safe_zone=getattr(args, "safe_zone", False),
        motion=motion_settings(args),
        audio_only=getattr(args, "audio_only", False),
        no_audio=getattr(args, "no_audio", False),
        estimate_only=getattr(args, "estimate_only", False),
        scene_cache=getattr(args, "scene_cache", "off"),
        scene_cache_gb=getattr(args, "scene_cache_gb", 8.0),
        verify_scene_cache=getattr(args, "verify_scene_cache", False),
        clear_scene_cache=getattr(args, "clear_scene_cache", False),
    )
    return CommandWiring.create(repo_root=repo, reporter=reporter or ConsoleReporter()).build_command(workers=opts.workers).run(opts)
