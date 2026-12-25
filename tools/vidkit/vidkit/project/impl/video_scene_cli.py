"""The `video-scene` command: render only the scenes asked for, to short clips to look at before the whole video is built (VK-59)."""
from __future__ import annotations

import argparse
import dataclasses
import sys
from pathlib import Path

from vidkit.audio import CueClipper, DeliveryCueClipper, SrtReader, SrtWriter, SubtitleReader, SubtitleWriter
from vidkit.core import DeliveryPlan, SubtitleTrack, TransparentCanvasFactory, VidkitError
from vidkit.media import FfmpegEncoder, FfprobeAlphaProbe, FfmpegSoundMixer, FfmpegTrackCutter, PngSequenceEncoder, ProResAlphaEncoder
from vidkit.render import AlphaSceneRenderer, MonotonicStopwatch
from vidkit.scene import SceneSlice

from ..contracts.commands import SceneCommand
from ..contracts.delivery import DeliveryPolicy
from ..models.options import SceneOptions
from .composition_delivery_policy import CompositionDeliveryPolicy
from .console_reporter import ConsoleReporter
from .encoder_choice import add_encoder_argument, make_encoder
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .render_adapters import (
    add_acceleration_argument, add_draft_fps_argument, add_draft_scale_argument, add_motion_arguments, add_quality_argument, encode_profile, make_sampler, motion_settings, render_profile,
    scaled_project,
)
from .sequential_motion_preparer import SequentialMotionPreparer
from .repo_root import find_repo_root
from .video_build_cli import compose_video, load_pack

__all__ = ["StandardSceneCommand", "add_scene_arguments", "run_video_scene", "slices_of"]


def add_scene_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-scene`.

    >>> p = argparse.ArgumentParser(); add_scene_arguments(p); p.parse_args(["f", "SC-2", "sc-5"]).scenes
    ['SC-2', 'sc-5']
    """
    parser.add_argument("folder", type=Path, help="the project folder (holds project.json and scenes.json)")
    parser.add_argument("scenes", nargs="+", help="the scenes to render, by name as in the script (SC-2 SC-5)")
    add_quality_argument(parser)
    add_motion_arguments(parser, trims=False)
    add_encoder_argument(parser)
    add_acceleration_argument(parser)
    add_draft_scale_argument(parser)
    add_draft_fps_argument(parser)
    parser.add_argument("--workers", type=int, default=None, help="how many frames to draw at once (default: the processor cores this machine offers)")
    parser.add_argument("--out", type=Path, default=None, help="folder for the clips (default: build/scenes in the project)")
    parser.add_argument("--alpha", choices=("png", "prores4444"), default=None, help="export each scene with a transparent background and no sound: a PNG sequence in a folder, or a ProRes 4444 .mov (VK-140)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    add_json_argument(parser)


def slices_of(video, wanted: list[str]) -> list[tuple[str, int, int]]:
    """`(name, first frame, frames)` of each scene asked for.

    >>> slices_of.__name__
    'slices_of'
    """
    names, slots = video.scene_names, video.slots
    out = []
    for given in wanted:
        match = [n for n in names if n.upper() == given.upper()]
        if not match:
            raise VidkitError(f"the video has no scene {given}", fix=f"use one of {', '.join(names)}")
        slot = slots[names.index(match[0])]
        out.append((match[0], slot.start, slot.frames))
    return out


class StandardSceneCommand(SceneCommand):
    """Render named scenes with typed options (EPIC-016C)."""

    def __init__(
        self,
        project_loader,
        pack_loader,
        renderer,
        reporter,
        repo_finder=find_repo_root,
        sound_mixer=None,
        track_cutter=None,
        motion_preparer=None,
        delivery_policy: DeliveryPolicy | None = None,
        cue_clipper: CueClipper | None = None,
        srt_reader: SubtitleReader | None = None,
        srt_writer: SubtitleWriter | None = None,
    ) -> None:
        self._policy = delivery_policy or CompositionDeliveryPolicy()
        self._clipper = cue_clipper or DeliveryCueClipper()
        self._srt_reader = srt_reader or SrtReader()
        self._srt_writer = srt_writer or SrtWriter()
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._renderer = renderer
        self._reporter = reporter
        self._repo_finder = repo_finder
        self._sound_mixer = sound_mixer or FfmpegSoundMixer()
        self._track_cutter = track_cutter or FfmpegTrackCutter()
        self._preparer = motion_preparer or SequentialMotionPreparer(reporter, MonotonicStopwatch())

    def _track_of(self, plan: DeliveryPlan, cues: list, temp: Path) -> SubtitleTrack | None:
        """The track of one clip, written to `temp`; none when it has no cue or words are burned in."""
        if not cues or plan.burned:
            return None
        self._srt_writer.write(cues, temp, keep_lines=True)
        return SubtitleTrack(temp, plan.language, plan.title, plan.track_default)

    def _render_clip(self, options: SceneOptions, project, ctx, part, sound: Path, clip: Path, window: tuple[float, float], name: str) -> None:
        """Render one scene with the cues heard in it, timed from its start, as its own subtitle track."""
        start, length = window
        plan = self._policy.plan(project)
        mine = self._clipper.clip(self._srt_reader.read(project.subtitles), start, length) if plan.speech else []
        if plan.speech and not mine:
            self._reporter.info(f"{name}: no speech in this scene, so the clip has no subtitle track")
        temp = clip.with_name(f".{clip.stem}.tmp.srt")
        try:
            track = self._track_of(plan, mine, temp)
            encoder = make_encoder(options, encode_profile(options.quality), reporter=self._reporter, subtitle=track)
            renderer_inst = self._renderer(options.workers) if callable(self._renderer) else self._renderer
            renderer_inst.render(part, ctx, encoder, sound, clip)
        finally:
            temp.unlink(missing_ok=True)
        self._reporter.info(f"{clip}: {name} from {start:.1f} s to {start + length:.1f} s of the video")
        self._reporter.record_output("clip", clip)

    def _export_alpha(self, options: SceneOptions, ctx, built, wanted: list, out: Path, stem: str) -> int:
        """Export each scene named with a transparent background, as a PNG sequence or a ProRes 4444 file, and say how much of it is clear (VK-140)."""
        ctx = dataclasses.replace(ctx, canvas_factory=TransparentCanvasFactory())
        encoder = PngSequenceEncoder() if options.alpha == "png" else ProResAlphaEncoder()
        for name, first, frames in wanted:
            renderer = AlphaSceneRenderer(MonotonicStopwatch())
            target = out / f"{stem}_{name}_alpha" if options.alpha == "png" else out / f"{stem}_{name}_alpha.mov"
            renderer.render(SceneSlice(built.scene, first, frames, f"{stem} {name}"), ctx, encoder, None, target)
            if options.alpha != "png" and not FfprobeAlphaProbe().has_alpha(target):
                raise VidkitError(f"{target.name} has no alpha channel although it was exported with `--alpha {options.alpha}`", file=str(target), fix="use `--alpha png`, or an ffmpeg build with the `prores_ks` encoder")
            self._reporter.info(f"{target}: {name} alpha {options.alpha}, {renderer.transparent_share * 100:.1f}% of the pixels are transparent, lowest alpha of the first frame {renderer.first_alpha_min}")
            self._reporter.record_output("alpha", target)
        return 0

    def run(self, options: SceneOptions) -> int:
        """Render each scene asked for to a short clip."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            suffix = render_profile(options.quality, options.draft_scale, options.draft_fps).suffix
            project = scaled_project(self._project_loader.load(options.folder), options.draft_scale, quality=options.quality, draft_fps=options.draft_fps)
            pack = load_pack(project, repo) if hasattr(load_pack, "mock_calls") else self._pack_loader.load(project.niche)
            sampler_name = type(make_sampler(options.accel, quality=options.quality)).__name__
            self._reporter.info(f"sampler: {sampler_name} (quality={options.quality}, size={project.width}x{project.height})")
            built, ctx, linter = compose_video(project, pack, accel=options.accel, quality=options.quality, motion=options.motion, reporter=self._reporter, dry=False)
            findings = linter.run(built.scene)
            for f in findings:
                self._reporter.info(f"{f.severity.upper()} {f.code} {f.scene} {f.second if f.second is None else format(f.second, '.1f')} s: {f.message}")
                self._reporter.record_finding(f.code, f.severity, f.message, getattr(f, "scene", None), getattr(f, "second", None), getattr(f, "file", None), getattr(f, "fix", None), getattr(f, "pointer", None))
            if any(f.severity == "error" for f in findings):
                return 1
            fps = built.scene.composition.fps
            wanted = slices_of(built.scene, list(options.scenes))
            out = options.out or project.output / "scenes"
            out.mkdir(parents=True, exist_ok=True)
            if options.alpha:
                return self._export_alpha(options, ctx, built, wanted, out, f"{project.name}{suffix}")
            mix = self._sound_mixer.mix(built.cues, built.seconds, out / f"{project.name}{suffix}_mix.wav", built.loudness)
            windows = tuple((first / fps, (first + frames) / fps) for _, first, frames in wanted)
            self._preparer.prepare(built, None, windows)
            for name, first, frames in wanted:
                stem = f"{project.name}_{name}{suffix}"
                sound = self._track_cutter.cut(mix, first / fps, frames / fps, out / f"{stem}.wav")
                part = SceneSlice(built.scene, first, frames, f"{project.name} {name}")
                self._render_clip(options, project, ctx, part, sound, out / f"{stem}.mkv", (first / fps, frames / fps), name)
            return 0
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None), getattr(e, "pointer", None))
            return 1


def run_video_scene(args: argparse.Namespace, workers: int | None = None, reporter=None) -> int:
    """Render each scene asked for to `<project name>_<scene>.mkv` with its own part of the sound and subtitles.

    >>> run_video_scene.__name__
    'run_video_scene'
    """
    from .runtime import available_cores, renderer, workers_for
    from ..models.options import SceneOptions
    opts = SceneOptions(
        folder=args.folder,
        scenes=tuple(args.scenes),
        quality=getattr(args, "quality", "sample"),
        encoder=getattr(args, "encoder", "auto"),
        accel=getattr(args, "accel", "auto"),
        workers=workers if workers is not None else getattr(args, "workers", None),
        out=getattr(args, "out", None),
        repo=getattr(args, "repo", None),
        draft_scale=getattr(args, "draft_scale", 1.0),
        draft_fps=getattr(args, "draft_fps", None),
        motion=motion_settings(args),
        alpha=getattr(args, "alpha", None),
    )
    repo = opts.repo or find_repo_root(opts.folder)
    actual_workers = workers_for(available_cores(), opts.workers)
    cmd = StandardSceneCommand(
        project_loader=JsonProjectLoader(repo),
        pack_loader=JsonNichePackLoader(repo),
        renderer=renderer(actual_workers),
        reporter=reporter or ConsoleReporter(),
        repo_finder=find_repo_root,
    )
    return cmd.run(opts)
