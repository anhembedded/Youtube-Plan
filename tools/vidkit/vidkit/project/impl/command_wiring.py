"""Composition root: single place where adapters are wired to commands (EPIC-016C, VK-79)."""
from __future__ import annotations

import os
from pathlib import Path
from typing import Callable

from vidkit.assets import MarkdownAssetRegister
from vidkit.audio import MarkdownScriptVoiceReader, SrtReader, SrtWriter
from vidkit.core import VidkitError
from vidkit.media import FallbackProbe, FfmpegFrameGrabber, FfmpegInfoProbe, FfmpegMeter, FfmpegRemuxer, FfmpegSoundMixer, FfmpegTrackCutter, FfprobeProbe
from vidkit.qa import GridSheetMaker, MeterVideoChecks

from ..contracts.commands import (
    BenchCommand,
    BuildCommand,
    CheckCommand,
    FrameCommand,
    FxDemoCommand,
    JoinVoiceCommand,
    MakeCommand,
    NewCommand,
    NextCommand,
    PacingCommand,
    RetimeCommand,
    ReviewCommand,
    SceneCommand,
    SubtitlesCommand,
)
from ..contracts.review import VideoReviewer
from ..contracts.wiring import CommandFactory
from .console_reporter import ConsoleReporter
from .file_next_step_advisor import FileNextStepAdvisor
from .file_project_checker import FileProjectChecker
from .file_project_scaffolder import FileProjectScaffolder
from .json_build_manifest import JsonBuildManifest
from .json_niche_pack_loader import JsonNichePackLoader
from .json_project_loader import JsonProjectLoader
from .repo_root import find_repo_root
from .standard_fx_demo_suite import StandardFxDemoSuite
from .system_clock import SystemClock

__all__ = ["CommandWiring"]


class CommandWiring(CommandFactory):
    """Wires adapters and builds command instances for a run."""

    def __init__(
        self,
        repo_root: Path | None = None,
        reporter=None,
        clock=None,
        probe=None,
        meter=None,
        frame_grabber=None,
        sound_mixer=None,
        renderer_factory=None,
        remuxer=None,
    ) -> None:
        self._repo_root = repo_root
        self._reporter = reporter or ConsoleReporter()
        self._clock = clock or SystemClock()
        self._probe = probe or FallbackProbe(FfprobeProbe(), FfmpegInfoProbe())
        self._meter = meter or FfmpegMeter()
        self._frame_grabber = frame_grabber or FfmpegFrameGrabber(reporter=self._reporter)
        self._sound_mixer = sound_mixer or FfmpegSoundMixer()
        self._remuxer = remuxer or FfmpegRemuxer()
        self._track_cutter = FfmpegTrackCutter()
        self._srt_reader = SrtReader()
        self._srt_writer = SrtWriter()
        self._renderer_factory = renderer_factory

    @classmethod
    def create(cls, repo_root: Path | None = None, reporter=None) -> CommandWiring:
        """Create wiring with production adapters."""
        return cls(repo_root=repo_root, reporter=reporter)

    def _repo_for(self, folder: Path) -> Path:
        return self._repo_root or find_repo_root(folder)

    def _loader_for(self, folder: Path) -> JsonProjectLoader:
        return JsonProjectLoader(self._repo_for(folder))

    def _pack_loader_for(self, folder: Path) -> JsonNichePackLoader:
        return JsonNichePackLoader(self._repo_for(folder))

    def _manifest_for(self, repo: Path) -> JsonBuildManifest:
        return JsonBuildManifest(repo, self._clock)

    def _get_renderer(self, workers: int | None = None):
        if self._renderer_factory:
            return self._renderer_factory(workers or 1)
        from .runtime import available_cores, renderer, workers_for
        return renderer(workers_for(available_cores(), workers))

    def build_command(self, workers: int | None = None) -> BuildCommand:
        from .video_build_cli import StandardBuildCommand
        return StandardBuildCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            reporter=self._reporter,
            renderer=self._get_renderer(workers),
            probe=self._probe,
            sound_mixer=self._sound_mixer,
            srt_reader=self._srt_reader,
            srt_writer=self._srt_writer,
            repo_finder=self._repo_for,
            remuxer=self._remuxer,
        )

    def reviewer(self) -> VideoReviewer:
        from .video_review_cli import StandardVideoReviewer
        return StandardVideoReviewer(
            probe=self._probe,
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            meter=self._meter,
            frame_grabber=self._frame_grabber,
            srt_reader=self._srt_reader,
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )

    def review_command(self) -> ReviewCommand:
        from .review_target_resolver import ProjectReviewTargetResolver
        from .video_review_cli import StandardReviewCommand
        return StandardReviewCommand(reviewer=self.reviewer(), reporter=self._reporter, resolver=ProjectReviewTargetResolver())

    def subtitles_command(self) -> SubtitlesCommand:
        from .voice_cli import StandardSubtitlesCommand
        return StandardSubtitlesCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )

    def join_voice_command(self) -> JoinVoiceCommand:
        from .voice_cli import StandardJoinVoiceCommand
        return StandardJoinVoiceCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )

    def pacing_command(self) -> PacingCommand:
        from .video_pacing_cli import StandardPacingCommand
        return StandardPacingCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )

    def retime_command(self) -> RetimeCommand:
        from .voice_cli import StandardRetimeCommand
        return StandardRetimeCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )

    def check_command(self) -> CheckCommand:
        from .video_project_cli import StandardCheckCommand
        return StandardCheckCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            clock=self._clock,
            reporter=self._reporter,
            repo_finder=self._repo_for,
            checker_factory=lambda dropped: FileProjectChecker(MarkdownAssetRegister(dropped=dropped)),
            manifest_factory=self._manifest_for,
        )

    def frame_command(self) -> FrameCommand:
        from .video_frame_cli import StandardFrameCommand
        return StandardFrameCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )

    def scene_command(self, workers: int | None = None) -> SceneCommand:
        from .video_scene_cli import StandardSceneCommand
        return StandardSceneCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            renderer=self._get_renderer(workers),
            reporter=self._reporter,
            repo_finder=self._repo_for,
            sound_mixer=self._sound_mixer,
            track_cutter=self._track_cutter,
        )

    def new_command(self) -> NewCommand:
        from .video_new_cli import StandardNewCommand
        return StandardNewCommand(
            reporter=self._reporter,
            repo_finder=self._repo_for,
            scaffolder_factory=FileProjectScaffolder,
        )

    def next_command(self) -> NextCommand:
        from .video_next_cli import StandardNextCommand
        return StandardNextCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            clock=self._clock,
            reporter=self._reporter,
            repo_finder=self._repo_for,
            advisor_factory=lambda pack, repo, clock: FileNextStepAdvisor(
                FileProjectChecker(MarkdownAssetRegister(dropped=pack.script.dropped)),
                JsonBuildManifest(repo, clock),
                MarkdownScriptVoiceReader(pack.script.heading, pack.script.name_pattern, pack.script.column),
            ),
        )

    def fx_demo_command(self, workers: int | None = None) -> FxDemoCommand:
        from .fx_demo_cli import StandardFxDemoCommand
        return StandardFxDemoCommand(
            renderer_factory=self._renderer_factory or (lambda w: self._get_renderer(w)),
            reporter=self._reporter,
            sound_mixer=self._sound_mixer,
        )

    def bench_command(self, workers: int | None = None) -> BenchCommand:
        from .video_bench_cli import StandardBenchCommand
        return StandardBenchCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )

    def make_command(
        self,
        workers: int | None = None,
        build_cmd: BuildCommand | None = None,
        subtitles_cmd: SubtitlesCommand | None = None,
    ) -> MakeCommand:
        from .video_make_cli import StandardMakeCommand
        return StandardMakeCommand(
            project_loader=self._loader_for(self._repo_root or Path(".")),
            pack_loader=self._pack_loader_for(self._repo_root or Path(".")),
            checker_factory=lambda dropped: FileProjectChecker(MarkdownAssetRegister(dropped=dropped)),
            manifest_factory=self._manifest_for,
            subtitles_cmd=subtitles_cmd or self.subtitles_command(),
            build_cmd=build_cmd or self.build_command(workers),
            reviewer=self.reviewer(),
            reporter=self._reporter,
            repo_finder=self._repo_for,
        )
