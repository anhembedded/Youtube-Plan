"""The `video-subtitles` and `video-retime` commands: work on the voice of a project (VK-21, VK-22, VK-24)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.audio import (AbbreviationSentenceSplitter, CharShareCaptionSplitter, MarkdownScriptVoiceReader, MtimeFreshness, PausePlan, PauseSentenceTimer,
                          PauseVoiceTimeline, SrtWriter, VoiceSubtitleMaker, WavSceneVoiceJoiner, WavVoiceRetimer)
from vidkit.core import VidkitError
from vidkit.media import FfmpegAudioDecoder, FfmpegPauseDetector

from .json_project_loader import JsonProjectLoader
from .video_build_cli import load_pack

__all__ = ["add_join_arguments", "add_retime_arguments", "add_subtitle_arguments", "run_video_join_voice", "run_video_retime", "run_video_subtitles"]


def add_subtitle_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-subtitles`.

    >>> p = argparse.ArgumentParser(); add_subtitle_arguments(p); p.parse_args(["f"]).noise is None
    True
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--out", type=Path, default=None, help="where to write the SRT (default: the subtitles file of the project)")
    parser.add_argument("--force", action="store_true", help="make the subtitles even when the file is newer than the voice and the script")
    parser.add_argument("--accept", action="store_true", help="write the file even when sentences are noted for a listen")
    parser.add_argument("--noise", type=float, default=None, help="dB below which the voice is silent (default: the niche pack)")
    parser.add_argument("--min", type=float, default=None, help="shortest pause in seconds (default: the niche pack)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")


def add_retime_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-retime`: the pauses default to those of the niche pack.

    >>> p = argparse.ArgumentParser(); add_retime_arguments(p); p.parse_args(["f"]).scene_gap is None
    True
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--out", type=Path, default=None, help="the WAV to write (default: build/<name>_voice.wav in the project)")
    for name in ("sentence-gap", "scene-gap", "before-last", "lead", "end"):
        parser.add_argument("--" + name, type=float, default=None, help="seconds (default: the niche pack)")
    parser.add_argument("--drop", default="", help="sentences to leave out by their number in the script, e.g. 15,16,17")
    parser.add_argument("--noise", type=float, default=None, help="dB below which the voice is silent (default: the niche pack)")
    parser.add_argument("--min", type=float, default=None, help="shortest pause in seconds (default: the niche pack)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")


def _timeline(pack, noise: float | None, shortest: float | None) -> PauseVoiceTimeline:
    voice = pack.voice
    return PauseVoiceTimeline(AbbreviationSentenceSplitter(voice.abbreviations), PauseSentenceTimer(), FfmpegPauseDetector(),
                              voice.noise_db if noise is None else noise, voice.min_pause if shortest is None else shortest)


def _project(args: argparse.Namespace):
    from .video_project_cli import _repo_root
    repo = args.repo or _repo_root(args.folder)
    project = JsonProjectLoader(repo).load(args.folder)
    return project, load_pack(project, repo)


def _pick(value, default):
    """The value given on the command line, else the pack's."""
    return default if value is None else value


def _reader(pack) -> MarkdownScriptVoiceReader:
    return MarkdownScriptVoiceReader(pack.script.heading, pack.script.name_pattern, pack.script.column)


def run_video_subtitles(args: argparse.Namespace) -> int:
    """Make the SRT of a project from its voice and script when it is missing or older than either; 1 when sentences need a listen and `--accept` was not given.

    >>> run_video_subtitles.__name__
    'run_video_subtitles'
    """
    try:
        project, pack = _project(args)
        out = args.out or project.subtitles
        if not args.force and not MtimeFreshness().is_stale(out, [project.voice, project.script]):
            print(f"{out} is newer than the voice and the script: nothing to do (use --force to make it again)")
            return 0
        scenes = _reader(pack).read(project.script)
        style = pack.subtitles
        captions = CharShareCaptionSplitter(style.max_chars, style.punctuation_min, style.min_seconds, style.merge_max)
        draft = VoiceSubtitleMaker(_timeline(pack, args.noise, args.min), captions, max_cps=pack.review.max_chars_per_second).make(scenes, project.voice)
        for note in draft.notes:
            print("NOTE " + note)
        if draft.notes and not args.accept:
            print(f"{len(draft.notes)} note(s): listen to the voice; if the timing is right, run again with --accept", file=sys.stderr)
            return 1
        SrtWriter().write(draft.cues, out)
        print(f"wrote {out}: {len(draft.cues)} captions, {len(draft.notes)} noted and accepted")
        return 0
    except (VidkitError, OSError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1


def run_video_retime(args: argparse.Namespace) -> int:
    """Cut the voice of a project into sentences and join them with the pauses asked for; the input is never changed.

    >>> run_video_retime.__name__
    'run_video_retime'
    """
    try:
        project, pack = _project(args)
        drop = frozenset(int(x) for x in args.drop.split(",") if x.strip())
        base = pack.voice.plan
        plan = PausePlan(_pick(args.sentence_gap, base.sentence_gap), _pick(args.scene_gap, base.scene_gap), _pick(args.before_last, base.before_last), _pick(args.lead, base.lead),
                         _pick(args.end, base.end), drop)
        out = args.out or project.output / f"{project.name}_voice.wav"
        scenes = _reader(pack).read(project.script)
        path = WavVoiceRetimer(_timeline(pack, args.noise, args.min), FfmpegAudioDecoder()).retime(scenes, project.voice, plan, out)
        print(f"wrote {path}; make the subtitles again for it (video-subtitles): its timings are new")
        return 0
    except (VidkitError, OSError, ValueError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1


def add_join_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-join-voice`: the pauses default to those of the niche pack.

    >>> p = argparse.ArgumentParser(); add_join_arguments(p); p.parse_args(["f"]).scene_gap is None
    True
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--clips", type=Path, default=None, help="the folder of the scene clips SC-1.mp3, SC-2.mp3 ... (default: the folder of the project's voice file)")
    parser.add_argument("--out", type=Path, default=None, help="the WAV to write (default: the project's voice file with the suffix .wav)")
    for name in ("scene-gap", "before-last", "lead", "end"):
        parser.add_argument("--" + name, type=float, default=None, help="seconds (default: the niche pack)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")


def run_video_join_voice(args: argparse.Namespace) -> int:
    """Join the voice clips of the scenes (one file for each scene of the script) into the one voice file of the project; the clips are never changed.

    >>> run_video_join_voice.__name__
    'run_video_join_voice'
    """
    try:
        project, pack = _project(args)
        folder = args.clips or project.voice.parent
        names = [name for name, _ in _reader(pack).read(project.script)]
        clips = []
        for name in names:
            found = next((folder / f"{name}{suffix}" for suffix in (".mp3", ".wav") if (folder / f"{name}{suffix}").is_file()), None)
            if found is None:
                raise VidkitError(f"the voice clip of scene {name} is missing", file=str(folder), scene=name, fix=f"put {name}.mp3 in the clips folder, one file for each scene of the script")
            clips.append(found)
        base = pack.voice.plan
        plan = PausePlan(base.sentence_gap, _pick(args.scene_gap, base.scene_gap), _pick(args.before_last, base.before_last), _pick(args.lead, base.lead), _pick(args.end, base.end))
        out = args.out or project.voice.with_suffix(".wav")
        path = WavSceneVoiceJoiner(FfmpegAudioDecoder()).join(clips, plan, out)
        print(f"joined {len(clips)} clips into {path}; point `inputs.voice` of the project at it, then run video-subtitles")
        return 0
    except (VidkitError, OSError, ValueError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
