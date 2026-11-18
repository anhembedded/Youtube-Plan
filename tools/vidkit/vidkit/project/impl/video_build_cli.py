"""The `video-build` command: build, lint, render, mix and check the video of a project."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import CachedNaturalEarthSource, FileFontSource, ImageStore
from vidkit.audio import MarkdownScriptVoiceReader, SrtReader, SrtWriter, WordSceneAligner
from vidkit.core import Ctx, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PillowTextRenderer, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.media import EncodeProfile, FfmpegEncoder, FfmpegFootageSource, FfmpegInfoProbe, FfmpegLevelMeter, FfmpegSoundMixer, FfprobeProbe, FallbackProbe
from vidkit.qa import ProbeFactsChecker, RuleLinter, SourceLineRule, StillnessRule, TextOverlapRule, TransitionFloorRule, UnknownLayerRule
from vidkit.render import MonotonicStopwatch
from vidkit.scene import CumulativeBoundary

from .console_reporter import ConsoleReporter
from .encoder_choice import add_encoder_argument, make_encoder
from .render_adapters import add_acceleration_argument, make_blender, make_sampler
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .policy_map_checker import PolicyMapChecker
from .layer_factories import standard_layer_registry
from .project_video_builder import ProjectVideoBuilder
from .transition_factories import standard_transition_registry

__all__ = ["add_build_arguments", "compose_video", "lint_rules", "load_pack", "run_video_build"]

def add_build_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-build`.

    >>> p = argparse.ArgumentParser(); add_build_arguments(p); p.parse_args(["folder"]).quality
    'sample'
    """
    parser.add_argument("folder", type=Path, help="the project folder (holds project.json and scenes.json)")
    parser.add_argument("--quality", choices=("sample", "final"), default="sample", help="sample: fast draft to check a cut (default); final: delivery quality, slower and larger")
    add_encoder_argument(parser)
    add_acceleration_argument(parser)
    parser.add_argument("--workers", type=int, default=None, help="how many frames to draw at once (default: the processor cores this machine offers)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    parser.add_argument("--lint-only", action="store_true", help="build the scenes and lint them without rendering")


def compose_video(project, pack, accel: str = "auto"):
    """Wire the builder and the context for a project from the pack of its niche; returns `(built video, ctx, linter)`. The pack decides the look, the font, the cap on
    a picture file, the focus of the camera, the join, the subtitle style, the loudness and which lint rules run with which limits (VK-36).

    >>> compose_video.__name__
    'compose_video'
    """
    ctx = Ctx(pack.theme, FileFontSource(pack.font_family, fonts=pack.fonts, niche_dir=pack.niche_dir), ConsoleReporter(), PillowTextRenderer())
    builder = ProjectVideoBuilder(ImageStore(pack.assets.max_image_bytes), SrtReader(), MarkdownScriptVoiceReader(pack.script.heading, pack.script.name_pattern, pack.script.column),
                                  WordSceneAligner(), standard_layer_registry(pack.theme, CachedNaturalEarthSource()), standard_transition_registry(), make_sampler(accel), make_blender(accel),
                                  PlannedCameraFactory(FocusCropPlanner(pack.focus_height, project.height), SmoothStep()), CumulativeBoundary(), FfmpegLevelMeter(), pack,
                                  PolicyMapChecker(pack.map), FfmpegFootageSource(Path(project.folder) / "build" / "footage"))
    return builder.build(project), ctx, RuleLinter(lint_rules(pack, ctx))


def lint_rules(pack, ctx) -> tuple:
    """The lint rules a niche switched on, each with its limit; the check for layers the lint does not know always runs.

    >>> lint_rules.__name__
    'lint_rules'
    """
    lint, rules = pack.lint, []
    if lint.source_line:
        rules.append(SourceLineRule())
    if lint.still_seconds is not None:
        rules.append(StillnessRule(lint.still_seconds))
    if lint.text_overlap:
        rules.append(TextOverlapRule(ctx))
    if lint.luma_floor is not None:
        rules.append(TransitionFloorRule(lint.luma_floor))
    return tuple(rules) + (UnknownLayerRule(),)


def load_pack(project, repo: Path):
    """The niche pack of a project, found by its `niche` name.

    >>> load_pack.__name__
    'load_pack'
    """
    return JsonNichePackLoader(repo).load(project.niche)


def _check_output(video: Path, comp, reporter, t4: float, t_start: float, watch: MonotonicStopwatch) -> int:
    probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
    problems = ProbeFactsChecker(probe).check(video, comp)
    reporter.info(f"phase file probe checks: {watch.seconds() - t4:.2f} s")
    reporter.info(f"video-build total: {watch.seconds() - t_start:.2f} s")
    print(f"{video}: {'matches its composition' if not problems else '; '.join(p.message for p in problems)}")
    return 1 if any(p.severity == "error" for p in problems) else 0


def run_video_build(args: argparse.Namespace, workers: int) -> int:
    """Build the video of the project, lint it, render it with its sound and check the file; return the exit code.

    >>> run_video_build.__name__
    'run_video_build'
    """
    from .cli import renderer
    from .video_project_cli import _repo_root
    try:
        watch = MonotonicStopwatch()
        t_start, t0 = watch.seconds(), watch.seconds()
        repo = args.repo or _repo_root(args.folder)
        project = JsonProjectLoader(repo).load(args.folder)
        built, ctx, linter = compose_video(project, load_pack(project, repo), accel=getattr(args, "accel", "auto"))
        ctx.reporter.info(f"phase scene build: {watch.seconds() - t0:.2f} s")
        t1 = watch.seconds()
        findings = linter.run(built.scene)
        ctx.reporter.info(f"phase lint: {watch.seconds() - t1:.2f} s")
        for f in findings:
            print(f"{f.severity.upper()} {f.code} {f.scene} {f.second if f.second is None else format(f.second, '.1f')} s: {f.message}")
        if args.lint_only or any(f.severity == "error" for f in findings):
            return 1 if any(f.severity == "error" for f in findings) else 0
        out = project.output
        out.mkdir(parents=True, exist_ok=True)
        t2 = watch.seconds()
        track = FfmpegSoundMixer().mix(built.cues, built.seconds, out / f"{project.name}_mix.wav", built.loudness)
        ctx.reporter.info(f"phase audio mix: {watch.seconds() - t2:.2f} s")
        video = out / f"{project.name}.mp4"
        SrtWriter().write(SrtReader().read(project.subtitles), out / f"{project.name}.srt")
        encoder = make_encoder(args, EncodeProfile.final() if args.quality == "final" else EncodeProfile.sample())
        t3 = watch.seconds()
        renderer(workers).render(built.scene, ctx, encoder, track, video)
        ctx.reporter.info(f"phase render and encode: {watch.seconds() - t3:.2f} s")
        return _check_output(video, built.scene.composition, ctx.reporter, watch.seconds(), t_start, watch)
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
