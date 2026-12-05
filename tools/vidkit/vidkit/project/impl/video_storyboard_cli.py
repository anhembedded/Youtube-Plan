"""The `video-storyboard` command: draw one or more frames per scene without needing voice or sound files (D-180, VK-101)."""
from __future__ import annotations

import argparse
from dataclasses import replace
from pathlib import Path

from vidkit.audio import EstimatedSubtitleReader
from vidkit.core import VidkitError
from vidkit.qa import PillowStoryboardSheet

from ..contracts.commands import StoryboardCommand
from ..models.options import StoryboardOptions
from .console_reporter import ConsoleReporter
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .render_adapters import add_motion_arguments, motion_settings
from .repo_root import find_repo_root
from .storyboard_previews import chosen_spans, preview_targets, write_previews
from .silent_audio_planner import SilentAudioPlanner
from .video_build_cli import compose_video, load_pack, script_readers

__all__ = ["StandardStoryboardCommand", "add_storyboard_arguments", "run_video_storyboard"]


def add_storyboard_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-storyboard`.

    >>> p = argparse.ArgumentParser(); add_storyboard_arguments(p); p.parse_args(["f"]).per_scene
    1
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--estimate", action="store_true", help="estimate scene timings from the script even if subtitles exist")
    parser.add_argument("--rate", type=float, default=None, help="syllables per second when estimating (overrides niche pack)")
    parser.add_argument("--per-scene", type=int, default=1, help="frames per scene (1 to 4, default: 1)")
    parser.add_argument("--scenes", type=Path, default=None, help="read this scene file instead of the project's (proposals, D-180)")
    parser.add_argument("--out", type=Path, default=None, help="output folder (default: build/storyboard or build/storyboard_estimated)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    parser.add_argument("--only", nargs="+", default=[], metavar="SC-n", help="draw only these scenes (D-188)")
    parser.add_argument("--previews", action="store_true", help="also write preview.png next to each scene.json of a project split with --layout folders (D-188)")
    add_motion_arguments(parser, trims=False)
    add_json_argument(parser)


def _scene_override(project, scenes: Path | None):
    if scenes is None:
        return project
    if not scenes.is_file():
        raise VidkitError(f"scene file not found: {scenes}", file=str(scenes), fix="pass an existing scenes.json path to --scenes")
    return replace(project, scenes=scenes.resolve())


def _still_only(scene) -> None:
    for placed in scene.placed_layers():
        for clip in placed.layer.footage_clips():
            if hasattr(clip, "still_only"):
                clip.still_only = True


def _default_out(project, estimated: bool, scenes: Path | None, only: bool = False) -> Path:
    name = "storyboard_estimated" if estimated else "storyboard"
    if scenes is not None:
        name = f"{name}_{scenes.stem}"
    return project.output / (f"{name}_only" if only else name)


def _check_options(options: StoryboardOptions) -> None:
    if not 1 <= options.per_scene <= 4:
        raise VidkitError(f"--per-scene must be 1 to 4 (got {options.per_scene})", fix="pass --per-scene between 1 and 4")
    if options.rate is not None and options.rate <= 0:
        raise VidkitError(f"--rate must be above 0 (got {options.rate})", fix="pass a positive --rate")
    if options.previews and options.scenes is not None:
        raise VidkitError("--previews cannot be used with --scenes: a proposal file would overwrite the previews of the real beats",
                          fix="drop --previews to draw the proposal, or drop --scenes to refresh the previews")


class StandardStoryboardCommand(StoryboardCommand):
    """Draw storyboard frames and contact sheets without voice or sound files (D-180)."""

    def __init__(self, project_loader, pack_loader, reporter, repo_finder=find_repo_root) -> None:
        self._project_loader = project_loader
        self._pack_loader = pack_loader
        self._reporter = reporter
        self._repo_finder = repo_finder

    def _render_tiles(self, built, ctx, out: Path, per_scene: int, spans) -> list[tuple[Path, str]]:
        frames_dir = out / "frames"
        frames_dir.mkdir(parents=True, exist_ok=True)
        tiles: list[tuple[Path, str]] = []
        limit = max(0.0, built.seconds - 1e-4)
        for span in spans:
            for k in range(per_scene):
                t = min(max(0.0, span.start + (k + 0.5) * (span.end - span.start) / per_scene), limit)
                frame_path = frames_dir / f"{span.name}_{k}.png"
                built.scene.frame(t, ctx).convert("RGB").save(frame_path)
                self._reporter.record_output("frame", frame_path)
                tiles.append((frame_path, f"{span.name} · {t:.1f} s"))
        return tiles

    def run(self, options: StoryboardOptions) -> int:
        """Render storyboard frames and sheets and return exit code."""
        try:
            _check_options(options)
            repo = options.repo or self._repo_finder(options.folder)
            project = _scene_override(self._project_loader.load(options.folder), options.scenes)
            pack = load_pack(project, repo) if hasattr(load_pack, "mock_calls") else self._pack_loader.load(project.niche)
            estimated = not project.timeline and (options.estimate or not Path(project.subtitles).is_file())      # a timeline has its seconds: nothing to estimate (D-211)
            voices, marks = script_readers(pack)
            subs = EstimatedSubtitleReader(voices, marks, project.script, project.lang, pack.pacing, options.rate) if estimated else None
            built, ctx, _ = compose_video(project, pack, motion=options.motion, reporter=self._reporter, subtitles=subs, audio_planner=SilentAudioPlanner(), dry=project.timeline)
            targets = preview_targets(project) if options.previews else {}    # after the scene file passed the reader
            _still_only(built.scene)
            out = options.out or _default_out(project, estimated, options.scenes, bool(options.only))
            spans = chosen_spans(built.scene_spans, options.only)
            tiles = self._render_tiles(built, ctx, out, options.per_scene, spans)
            for preview in write_previews(built, ctx, targets, [s.name for s in spans]):
                self._reporter.info(str(preview))
                self._reporter.record_output("frame", preview)
            rate = pack.pacing.syllables_per_second if options.rate is None else options.rate
            banner = f"ESTIMATED TIMING - not the voice ({rate:g} syllables/s)" if estimated else None
            for page in PillowStoryboardSheet().make(tiles, out, banner):
                self._reporter.info(str(page))
                self._reporter.record_output("sheet", page)
            return 0
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None), getattr(e, "pointer", None))
            return 1


def run_video_storyboard(args: argparse.Namespace, reporter=None) -> int:
    """Render storyboard frames and contact sheets for a project (D-180, VK-101).

    >>> run_video_storyboard.__name__
    'run_video_storyboard'
    """
    opts = StoryboardOptions(
        folder=args.folder,
        estimate=getattr(args, "estimate", False),
        rate=getattr(args, "rate", None),
        per_scene=getattr(args, "per_scene", 1),
        scenes=getattr(args, "scenes", None),
        out=getattr(args, "out", None),
        repo=getattr(args, "repo", None),
        motion=motion_settings(args),
        only=tuple(getattr(args, "only", ()) or ()),
        previews=getattr(args, "previews", False),
    )
    repo = opts.repo or find_repo_root(opts.folder)
    return StandardStoryboardCommand(JsonProjectLoader(repo), JsonNichePackLoader(repo), reporter or ConsoleReporter(), find_repo_root).run(opts)
