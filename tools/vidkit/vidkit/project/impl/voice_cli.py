"""The `video-subtitles` and `video-retime` commands: work on the voice of a project (VK-21, VK-22, VK-24)."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from vidkit.audio import (AbbreviationSentenceSplitter, CharShareCaptionSplitter, MarkdownScriptVoiceReader, MtimeFreshness, PausePlan, PauseSentenceTimer,
                          PauseVoiceTimeline, SrtWriter, VoiceSubtitleMaker, WavVoiceRetimer)
from vidkit.core import VidkitError
from vidkit.media import FfmpegAudioDecoder, FfmpegPauseDetector

from .json_project_loader import JsonProjectLoader

PAUSE_NOISE_DB, PAUSE_MIN_SECONDS = -35.0, 0.18      # the thresholds of the old `make_srt.py` for finding the pauses of a voice

__all__ = ["PAUSE_MIN_SECONDS", "PAUSE_NOISE_DB", "add_retime_arguments", "add_subtitle_arguments", "run_video_retime", "run_video_subtitles"]


def add_subtitle_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-subtitles`.

    >>> p = argparse.ArgumentParser(); add_subtitle_arguments(p); p.parse_args(["f"]).noise
    -35.0
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--out", type=Path, default=None, help="where to write the SRT (default: the subtitles file of the project)")
    parser.add_argument("--force", action="store_true", help="make the subtitles even when the file is newer than the voice and the script")
    parser.add_argument("--accept", action="store_true", help="write the file even when sentences are noted for a listen")
    parser.add_argument("--noise", type=float, default=PAUSE_NOISE_DB, help="dB below which the voice is silent")
    parser.add_argument("--min", type=float, default=PAUSE_MIN_SECONDS, help="shortest pause in seconds")
    parser.add_argument("--repo", type=Path, default=None)


def add_retime_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-retime`: the defaults are the pauses of the old tool.

    >>> p = argparse.ArgumentParser(); add_retime_arguments(p); p.parse_args(["f"]).scene_gap
    0.85
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--out", type=Path, default=None, help="the WAV to write (default: build/<name>_voice.wav in the project)")
    plan = PausePlan()
    parser.add_argument("--sentence-gap", type=float, default=plan.sentence_gap)
    parser.add_argument("--scene-gap", type=float, default=plan.scene_gap)
    parser.add_argument("--before-last", type=float, default=plan.before_last)
    parser.add_argument("--lead", type=float, default=plan.lead)
    parser.add_argument("--end", type=float, default=plan.end)
    parser.add_argument("--drop", default="", help="sentences to leave out by their number in the script, e.g. 15,16,17")
    parser.add_argument("--noise", type=float, default=PAUSE_NOISE_DB)
    parser.add_argument("--min", type=float, default=PAUSE_MIN_SECONDS)
    parser.add_argument("--repo", type=Path, default=None)


def _timeline(noise: float, shortest: float) -> PauseVoiceTimeline:
    return PauseVoiceTimeline(AbbreviationSentenceSplitter(), PauseSentenceTimer(), FfmpegPauseDetector(), noise, shortest)


def _project(args: argparse.Namespace):
    from .video_project_cli import _repo_root
    return JsonProjectLoader(args.repo or _repo_root(args.folder)).load(args.folder)


def run_video_subtitles(args: argparse.Namespace) -> int:
    """Make the SRT of a project from its voice and script when it is missing or older than either; 1 when sentences need a listen and `--accept` was not given.

    >>> run_video_subtitles.__name__
    'run_video_subtitles'
    """
    try:
        project = _project(args)
        out = args.out or project.subtitles
        if not args.force and not MtimeFreshness().is_stale(out, [project.voice, project.script]):
            print(f"{out} is newer than the voice and the script: nothing to do (use --force to make it again)")
            return 0
        scenes = MarkdownScriptVoiceReader().read(project.script)
        draft = VoiceSubtitleMaker(_timeline(args.noise, args.min), CharShareCaptionSplitter()).make(scenes, project.voice)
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
        project = _project(args)
        drop = frozenset(int(x) for x in args.drop.split(",") if x.strip())
        plan = PausePlan(args.sentence_gap, args.scene_gap, args.before_last, args.lead, args.end, drop)
        out = args.out or project.output / f"{project.name}_voice.wav"
        scenes = MarkdownScriptVoiceReader().read(project.script)
        path = WavVoiceRetimer(_timeline(args.noise, args.min), FfmpegAudioDecoder()).retime(scenes, project.voice, plan, out)
        print(f"wrote {path}; make the subtitles again for it (video-subtitles): its timings are new")
        return 0
    except (VidkitError, OSError, ValueError) as e:
        print("ERROR: " + str(e), file=sys.stderr)
        return 1
