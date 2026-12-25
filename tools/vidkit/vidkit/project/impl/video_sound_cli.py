"""The `video-sound` command: the sound of each scene as a table, before the video is drawn (D-191 3.5, VK-110)."""
from __future__ import annotations

import argparse
from pathlib import Path

from vidkit.core import SoundCue, SoundMixer, VidkitError
from vidkit.media import FfmpegMeter, FfmpegSoundMixer
from vidkit.qa import MediaMeter

from ..contracts.commands import SoundCommand
from ..contracts.environment import ToolRunner
from ..models.options import SoundOptions
from .console_reporter import ConsoleReporter
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .output_mode import add_json_argument
from .repo_root import find_repo_root, repo_or_report
from .subprocess_tool_runner import SubprocessToolRunner
from .scene_sound_report import DEFAULT_UNDER_MARGIN_DB, classify, cue_row, measure_scenes, sound_findings, table_lines
from .video_build_cli import compose_video

__all__ = ["StandardSoundCommand", "add_sound_arguments", "run_video_sound"]


def add_sound_arguments(parser: argparse.ArgumentParser) -> None:
    """Options of `video-sound`.

    >>> p = argparse.ArgumentParser(); add_sound_arguments(p); p.parse_args(["f", "--under-margin", "4"]).under_margin
    4.0
    """
    parser.add_argument("folder", type=Path, help="the project folder")
    parser.add_argument("--under-margin", dest="under_margin", type=float, default=None, help=f"dB of slack below the niche pack's lower bed limit before SOUND-UNDER (default {DEFAULT_UNDER_MARGIN_DB:g}: the mean level of a scene moves a few dB)")
    parser.add_argument("--repo", type=Path, default=None, help="the repository root (default: found by walking up from the project folder)")
    parser.add_argument("--stems", action="store_true", help="export post-duck BGM and separate effects WAVs")
    add_json_argument(parser)


class StandardSoundCommand(SoundCommand):
    """Builds the scenes without drawing, mixes the sound three times into `<output>/sound/` (the full mix as `video-build` makes it, the voice alone and the music alone, both left at their real levels) and measures
    each scene. It touches no video, manifest or review (VK-110)."""

    def __init__(self, project_loader, pack_loader, meter: MediaMeter, mixer: SoundMixer, reporter, repo_finder=find_repo_root, runner: ToolRunner | None = None) -> None:
        self._project_loader, self._pack_loader, self._meter, self._mixer, self._reporter, self._repo_finder = project_loader, pack_loader, meter, mixer, reporter, repo_finder
        self._runner = runner

    def _length(self, cue: SoundCue) -> float | None:
        """The seconds of the file of a cue that has no length of its own and does not loop (asked of ffprobe); `None` when it cannot be told."""
        if cue.seconds is not None or cue.loop or self._runner is None:
            return None
        done = self._runner.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", cue.path.as_posix()])
        try:
            return float(done[1]) if done and done[0] == 0 else None
        except ValueError:
            return None

    def _mix(self, built, rows, out: Path, name: str) -> dict[str, Path | None]:
        """The full mix (normalised as the build does), the voice alone and the music alone (not normalised, so the real difference between them stays)."""
        out.mkdir(parents=True, exist_ok=True)
        voice, music = [c for c, kind, _ in rows if kind == "voice"], [c for c, kind, _ in rows if kind == "music"]
        mixes = {"full": self._mixer.mix(built.cues, built.seconds, out / f"{name}_all.wav", built.loudness),
                 "voice": self._mixer.mix(voice, built.seconds, out / f"{name}_voice.wav", None),
                 "music": self._mixer.mix(music, built.seconds, out / f"{name}_music.wav", None) if music else None}
        for kind, path in mixes.items():
            if path is not None:
                self._reporter.record_output(f"sound-{kind}", path)
        return mixes

    def _export_stems(self, rows, seconds: float, folder: Path, name: str) -> tuple[Path, Path]:
        voice_and_music = [cue for cue, kind, _ in rows if kind in ("voice", "music")]
        effects = [cue for cue, kind, _ in rows if kind == "sfx"]
        background = self._mixer.mix_ducked_background(
            voice_and_music, seconds, folder / f"{name}_bgm-ducked.wav")
        sfx = self._mixer.mix(effects, seconds, folder / f"{name}_sfx.wav")
        self._reporter.record_output("sound-bgm-ducked", background)
        self._reporter.record_output("sound-sfx", sfx)
        return background, sfx

    def _dialogue_metrics(self, voice: Path, background: Path, seconds: float, sfx: Path | None = None, noise_db: float = -45.0) -> list[dict]:
        # Clip the detected gaps and measure the remaining windows across voice, BGM and SFX stems.
        quiet = self._meter.silence(voice, 0.25, noise_db)
        windows = []
        cursor = 0.0
        for start, end in (*quiet, (seconds, seconds)):
            start = min(seconds, start)
            if start - cursor >= 0.1:
                levels = self._meter.levels_between(voice, cursor, start)
                voice_mean = self._meter.mean_between(voice, cursor, start)
                bgm_mean = self._meter.mean_between(background, cursor, start)
                sfx_mean = self._meter.mean_between(sfx, cursor, start) if sfx is not None else None
                windows.append({
                    "start": cursor, "end": start,
                    "voice_lufs": levels.integrated if start - cursor >= 0.4 else None,
                    "voice_mean_db": voice_mean,
                    "bgm_mean_db": bgm_mean,
                    "sfx_mean_db": sfx_mean,
                    "voice_over_bgm_db": round(voice_mean - bgm_mean, 2) if voice_mean is not None and bgm_mean is not None else None,
                    "voice_over_sfx_db": round(voice_mean - sfx_mean, 2) if voice_mean is not None and sfx_mean is not None else None,
                })
            cursor = max(cursor, seconds if end is None else end)
        return windows

    def run(self, options: SoundOptions) -> int:
        """Mix, measure, print the table, record the `sound` key and the findings; returns 0 unless an error stops it."""
        try:
            repo = options.repo or self._repo_finder(options.folder)
            project = self._project_loader.load(options.folder)
            pack = self._pack_loader.load(project.niche)
            built, _, _ = compose_video(project, pack, reporter=self._reporter)
            spec = built.scene_file
            rows = [(cue, kind, cue_row(cue, kind, built.seconds, self._length(cue))) for cue in built.cues for kind in [classify(cue, project, spec)]]
            mixes = self._mix(built, rows, project.output / "sound", project.name)
            background = sfx = None
            if options.stems:
                background, sfx = self._export_stems(rows, built.seconds, project.output / "sound", project.name)
            scenes = measure_scenes(self._meter, mixes, built.scene_spans, rows, built.seconds, pack.review.silence_seconds, pack.review.silence_noise_db)
            whole = self._meter.levels(mixes["full"])
            if background is not None and sfx is not None:
                windows = self._dialogue_metrics(mixes["voice"], background, built.seconds, sfx, pack.review.silence_noise_db)
                self._reporter.record_data("sound_dialogue", {
                    "windows": windows,
                    "stem_level": "before master normalization",
                    "master_lra_lu": whole.range, "master_true_peak_dbtp": whole.peak,
                })
            if whole.peak is not None and whole.peak > -1.0:
                msg = f"master true peak {whole.peak:.2f} dBTP exceeds -1.0 dBTP ceiling"
                self._reporter.info(f"WARNING SOUND-PEAK master: {msg}")
                self._reporter.record_finding("SOUND-PEAK", "warning", msg, "", 0.0, None, "lower gain or enable alimiter ceiling <= -1.5 dBTP")
            margin = DEFAULT_UNDER_MARGIN_DB if options.under_margin_db is None else options.under_margin_db
            for line in table_lines(scenes, (whole.integrated, whole.peak)):
                self._reporter.info(line)
            for code, message, scene, second, fix in sound_findings(scenes, pack.review.silence_noise_db, *pack.bed_below_db, margin):
                self._reporter.info(f"WARNING {code} {scene} {second:.1f} s: {message}")
                self._reporter.record_finding(code, "warning", message, scene, second, None, fix)
            self._reporter.record_data("sound", {"scenes": [s.to_dict() for s in scenes], "whole": {"lufs": whole.integrated, "peak_dbfs": whole.peak}})
            return 0
        except (VidkitError, OSError) as e:
            self._reporter.error(f"ERROR: {e}")
            self._reporter.record_error(str(getattr(e, "message", e)), getattr(e, "file", None), getattr(e, "scene", None), getattr(e, "second", None), getattr(e, "fix", None), getattr(e, "pointer", None))
            return 1


def run_video_sound(args: argparse.Namespace, reporter=None) -> int:
    """Measure the sound of each scene of a project and return the exit code.

    >>> run_video_sound.__name__
    'run_video_sound'
    """
    options = SoundOptions(args.folder, getattr(args, "repo", None), getattr(args, "under_margin", None), getattr(args, "stems", False))
    reporter = reporter or ConsoleReporter()
    repo = repo_or_report(options.repo, options.folder, reporter)
    if repo is None:
        return 1
    command = StandardSoundCommand(JsonProjectLoader(repo), JsonNichePackLoader(repo), FfmpegMeter(), FfmpegSoundMixer(), reporter, find_repo_root, SubprocessToolRunner())
    return command.run(options)
