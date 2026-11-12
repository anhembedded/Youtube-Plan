"""The `video-build` command: build, lint, render, mix and check the video of a project."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.assets import FileFontSource, ImageStore
from vidkit.audio import MarkdownScriptVoiceReader, SrtReader, SrtWriter, WordSceneAligner
from vidkit.core import Ctx, FocusCropPlanner, PaddedLanczosSampler, PillowFrameBlender, PillowTextRenderer, PlannedCameraFactory, SmoothStep, VidkitError
from vidkit.media import EncodeProfile, FfmpegEncoder, FfmpegInfoProbe, FfmpegLevelMeter, FfmpegSoundMixer, FfprobeProbe, FallbackProbe
from vidkit.niche import NicheProfile
from vidkit.qa import ProbeFactsChecker, RuleLinter, SourceLineRule, StillnessRule, TextOverlapRule, TransitionFloorRule, UnknownLayerRule
from vidkit.scene import CumulativeBoundary

from .console_reporter import ConsoleReporter
from .json_project_loader import JsonProjectLoader
from .layer_factories import standard_layer_registry
from .project_video_builder import ProjectVideoBuilder
from .transition_factories import standard_transition_registry

__all__ = ["add_build_arguments", "compose_video", "run_video_build"]

# Rules the AMN-8 channel switches on (CH-9, CH-15) and their limits; D-077 moves them into the niche pack, until then the command carries them here.
STILL_SECONDS, LUMA_FLOOR = 3.0, 26.0
# Where the camera planner puts the focus point in the frame (a fraction of its height): the value of the old build, `render_lib.py`.
FOCUS_HEIGHT = 0.5


def add_build_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-build`.

    >>> p = argparse.ArgumentParser(); add_build_arguments(p); p.parse_args(["folder"]).quality
    'sample'
    """
    parser.add_argument("folder", type=Path, help="the project folder (holds project.json and scenes.json)")
    parser.add_argument("--quality", choices=("sample", "final"), default="sample")
    parser.add_argument("--workers", type=int, default=None)
    parser.add_argument("--repo", type=Path, default=None)
    parser.add_argument("--lint-only", action="store_true", help="build the scenes and lint them without rendering")


def compose_video(project):
    """Wire the builder and the context for a project; returns `(built video, ctx, linter)`.

    >>> compose_video.__name__
    'compose_video'
    """
    profile = NicheProfile(project.niche, "BeVietnamPro")
    ctx = Ctx(profile.to_theme(), FileFontSource(profile.font_family), ConsoleReporter(), PillowTextRenderer())
    builder = ProjectVideoBuilder(ImageStore(), SrtReader(), MarkdownScriptVoiceReader(), WordSceneAligner(), standard_layer_registry(), standard_transition_registry(),
                                  PaddedLanczosSampler(), PillowFrameBlender(), PlannedCameraFactory(FocusCropPlanner(FOCUS_HEIGHT, project.height), SmoothStep()),
                                  CumulativeBoundary(), FfmpegLevelMeter())
    linter = RuleLinter((SourceLineRule(), StillnessRule(STILL_SECONDS), TextOverlapRule(ctx), TransitionFloorRule(LUMA_FLOOR), UnknownLayerRule()))
    return builder.build(project), ctx, linter


def run_video_build(args: argparse.Namespace, workers: int) -> int:
    """Build the video of the project, lint it, render it with its sound and check the file; return the exit code.

    >>> run_video_build.__name__
    'run_video_build'
    """
    from .cli import renderer
    from .video_project_cli import _repo_root
    try:
        project = JsonProjectLoader(args.repo or _repo_root(args.folder)).load(args.folder)
        built, ctx, linter = compose_video(project)
        findings = linter.run(built.scene)
        for f in findings:
            print(f"{f.severity.upper()} {f.code} {f.scene} {f.second if f.second is None else format(f.second, '.1f')} s: {f.message}")
        if args.lint_only or any(f.severity == "error" for f in findings):
            return 1 if any(f.severity == "error" for f in findings) else 0
        out = project.output
        out.mkdir(parents=True, exist_ok=True)
        track = FfmpegSoundMixer().mix(built.cues, built.seconds, out / f"{project.name}_mix.wav", built.loudness)
        video = out / f"{project.name}.mp4"
        SrtWriter().write(SrtReader().read(project.subtitles), out / f"{project.name}.srt")
        encoder = FfmpegEncoder(profile=EncodeProfile.final() if args.quality == "final" else EncodeProfile.sample())
        renderer(workers).render(built.scene, ctx, encoder, track, video)
        probe = FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        problems = ProbeFactsChecker(probe).check(video, built.scene.composition)
        print(f"{video}: {'matches its composition' if not problems else '; '.join(p.message for p in problems)}")
        return 1 if any(p.severity == "error" for p in problems) else 0
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
