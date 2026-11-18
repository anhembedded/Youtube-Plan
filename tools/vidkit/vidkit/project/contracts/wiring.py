"""Abstract contract for command factory and wiring (EPIC-016C)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from .commands import (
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
from .review import VideoReviewer

__all__ = ["CommandFactory"]


class CommandFactory(ABC):
    """Composition root interface creating fully-wired command instances."""

    @abstractmethod
    def build_command(self, workers: int | None = None) -> BuildCommand:
        """Create video-build command."""

    @abstractmethod
    def make_command(self, workers: int | None = None) -> MakeCommand:
        """Create video-make command."""

    @abstractmethod
    def check_command(self) -> CheckCommand:
        """Create video-check command."""

    @abstractmethod
    def frame_command(self) -> FrameCommand:
        """Create video-frame command."""

    @abstractmethod
    def scene_command(self, workers: int | None = None) -> SceneCommand:
        """Create video-scene command."""

    @abstractmethod
    def review_command(self) -> ReviewCommand:
        """Create video-review command."""

    @abstractmethod
    def reviewer(self) -> VideoReviewer:
        """Create video reviewer service."""

    @abstractmethod
    def subtitles_command(self) -> SubtitlesCommand:
        """Create video-subtitles command."""

    @abstractmethod
    def join_voice_command(self) -> JoinVoiceCommand:
        """Create video-join-voice command."""

    @abstractmethod
    def pacing_command(self) -> PacingCommand:
        """Create video-pacing command."""

    @abstractmethod
    def retime_command(self) -> RetimeCommand:
        """Create video-retime command."""

    @abstractmethod
    def new_command(self) -> NewCommand:
        """Create video-new command."""

    @abstractmethod
    def next_command(self) -> NextCommand:
        """Create video-next command."""

    @abstractmethod
    def fx_demo_command(self, workers: int | None = None) -> FxDemoCommand:
        """Create fx-demos command."""

    @abstractmethod
    def bench_command(self, workers: int | None = None) -> BenchCommand:
        """Create video-bench command."""
