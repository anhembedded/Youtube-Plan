"""The `video-scene` command: render only the scenes asked for, to short clips to look at before the whole video is built (VK-59)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.core import VidkitError
from .encoder_choice import add_encoder_argument, make_encoder
from .render_adapters import add_acceleration_argument
from vidkit.media import EncodeProfile, FfmpegEncoder, FfmpegSoundMixer, FfmpegTrackCutter
from vidkit.scene import SceneSlice

from .json_project_loader import JsonProjectLoader
from .video_build_cli import compose_video, load_pack

__all__ = ["add_scene_arguments", "run_video_scene", "slices_of"]


def add_scene_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-scene`.

    >>> p = argparse.ArgumentParser(); add_scene_arguments(p); p.parse_args(["f", "SC-2", "sc-5"]).scenes
    ['SC-2', 'sc-5']
    """
    parser.add_argument("folder", type=Path, help="the project folder (holds project.json and scenes.json)")
    parser.add_argument("scenes", nargs="+", help="the scenes to render, by name as in the script (SC-2 SC-5)")
    parser.add_argument("--quality", choices=("sample", "final"), default="sample", help="sample: fast draft (default); final: delivery quality")
    add_encoder_argument(parser)
    add_acceleration_argument(parser)
    parser.add_argument("--workers", type=int, default=None, help="how many frames to draw at once (default: the processor cores this machine offers)")
    parser.add_argument("--out", type=Path, default=None, help="folder for the clips (default: build/scenes in the project)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")


def slices_of(video, wanted: list[str]) -> list[tuple[str, int, int]]:
    """`(name, first frame, frames)` of each scene asked for: from where its slot starts to where the next scene's slot starts, so the way in from the previous scene is
    in the clip and the way out is not; a name the video does not have is an error that lists the names.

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


def run_video_scene(args: argparse.Namespace, workers: int) -> int:
    """Render each scene asked for to `<project name>_<scene>.mp4` with its own part of the sound; the whole video, its manifest and its review are not touched.

    >>> run_video_scene.__name__
    'run_video_scene'
    """
    from .cli import renderer
    from .video_project_cli import _repo_root
    try:
        repo = args.repo or _repo_root(args.folder)
        project = JsonProjectLoader(repo).load(args.folder)
        built, ctx, linter = compose_video(project, load_pack(project, repo), accel=getattr(args, "accel", "auto"))
        findings = linter.run(built.scene)
        for f in findings:
            print(f"{f.severity.upper()} {f.code} {f.scene} {f.second if f.second is None else format(f.second, '.1f')} s: {f.message}")
        if any(f.severity == "error" for f in findings):
            return 1
        fps = built.scene.composition.fps
        wanted = slices_of(built.scene, args.scenes)
        out = args.out or project.output / "scenes"
        out.mkdir(parents=True, exist_ok=True)
        mix = FfmpegSoundMixer().mix(built.cues, built.seconds, out / f"{project.name}_mix.wav", built.loudness)
        encoder = make_encoder(args, EncodeProfile.final() if args.quality == "final" else EncodeProfile.sample())
        for name, first, frames in wanted:
            sound = FfmpegTrackCutter().cut(mix, first / fps, frames / fps, out / f"{project.name}_{name}.wav")
            clip = out / f"{project.name}_{name}.mp4"
            renderer(workers).render(SceneSlice(built.scene, first, frames, f"{project.name} {name}"), ctx, encoder, sound, clip)
            print(f"{clip}: {name} from {first / fps:.1f} s to {(first + frames) / fps:.1f} s of the video")
        return 0
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
