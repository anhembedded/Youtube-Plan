"""Abstract contracts for vidkit CLI commands (EPIC-016C, VK-79)."""
from __future__ import annotations

from abc import ABC, abstractmethod

from ..models.options import (
    BenchOptions,
    BuildOptions,
    CheckOptions,
    CutoutOptions,
    DescribeOptions,
    DoctorOptions,
    FrameOptions,
    FxDemoOptions,
    JoinVoiceOptions,
    MakeOptions,
    NewOptions,
    NextOptions,
    PacingOptions,
    RetimeOptions,
    ReviewOptions,
    SceneOptions,
    SoundOptions,
    SplitOptions,
    StoryboardOptions,
    SubtitlesOptions,
)

__all__ = [
    "BenchCommand",
    "BuildCommand",
    "CheckCommand",
    "CutoutCommand",
    "DescribeCommand",
    "FrameCommand",
    "FxDemoCommand",
    "JoinVoiceCommand",
    "MakeCommand",
    "NewCommand",
    "NextCommand",
    "PacingCommand",
    "RetimeCommand",
    "ReviewCommand",
    "SceneCommand",
    "SplitCommand",
    "StoryboardCommand",
    "SubtitlesCommand",
]


class BuildCommand(ABC):
    """Build, lint, render, and check the video of a project."""

    @abstractmethod
    def run(self, options: BuildOptions) -> int:
        """Run video build with typed options and return exit code."""


class MakeCommand(ABC):
    """Check, subtitles, build, review and manifest of one video in one command."""

    @abstractmethod
    def run(self, options: MakeOptions) -> int:
        """Run video make pipeline with typed options and return exit code."""


class CheckCommand(ABC):
    """Check the vidkit project of a video folder."""

    @abstractmethod
    def run(self, options: CheckOptions) -> int:
        """Run video check with typed options and return exit code."""


class SoundCommand(ABC):
    """Measure the sound of each scene before the video is drawn."""

    @abstractmethod
    def run(self, options: SoundOptions) -> int:
        """Mix and measure; return 0 unless an error stops it (the `SOUND-*` findings are warnings)."""


class DoctorCommand(ABC):
    """Check what this machine has for vidkit."""

    @abstractmethod
    def run(self, options: DoctorOptions) -> int:
        """Print the checks and return 1 when something required is missing, else 0."""


class FrameCommand(ABC):
    """Render single frames of a project."""

    @abstractmethod
    def run(self, options: FrameOptions) -> int:
        """Render single frames with typed options and return exit code."""


class SceneCommand(ABC):
    """Render only the scenes named, to short clips."""

    @abstractmethod
    def run(self, options: SceneOptions) -> int:
        """Render named scenes with typed options and return exit code."""


class ReviewCommand(ABC):
    """Numbered checks and contact sheets of a rendered video."""

    @abstractmethod
    def run(self, options: ReviewOptions) -> int:
        """Run video review with typed options and return exit code."""


class SubtitlesCommand(ABC):
    """Make the SRT of a project from its voice and script."""

    @abstractmethod
    def run(self, options: SubtitlesOptions) -> int:
        """Make subtitles with typed options and return exit code."""


class JoinVoiceCommand(ABC):
    """Join the voice clips of the scenes into one voice file."""

    @abstractmethod
    def run(self, options: JoinVoiceOptions) -> int:
        """Join voice clips with typed options and return exit code."""


class PacingCommand(ABC):
    """Measure pauses and breaths against script pause marks."""

    @abstractmethod
    def run(self, options: PacingOptions) -> int:
        """Inspect pacing with typed options and return exit code."""


class RetimeCommand(ABC):
    """Cut and retime voice into sentences with chosen pauses."""

    @abstractmethod
    def run(self, options: RetimeOptions) -> int:
        """Retime voice with typed options and return exit code."""


class NewCommand(ABC):
    """Make the folder of a new video project."""

    @abstractmethod
    def run(self, options: NewOptions) -> int:
        """Create new video project with typed options and return exit code."""


class NextCommand(ABC):
    """Where a project stands and the one step to take next."""

    @abstractmethod
    def run(self, options: NextOptions) -> int:
        """Print next step with typed options and return exit code."""


class FxDemoCommand(ABC):
    """Render one demo clip per effect, with its sounds."""

    @abstractmethod
    def run(self, options: FxDemoOptions) -> int:
        """Render fx demo clips with typed options and return exit code."""


class BenchCommand(ABC):
    """Benchmark frame rendering and full build performance of a project."""

    @abstractmethod
    def run(self, options: BenchOptions) -> int:
        """Benchmark performance with typed options and return exit code."""


class CutoutCommand(ABC):
    """Cut museum objects out of their photographs."""

    @abstractmethod
    def run(self, options: CutoutOptions) -> int:
        """Cut each input out and return the exit code."""


class StoryboardCommand(ABC):
    """Render one or more frames per scene to storyboard sheets."""

    @abstractmethod
    def run(self, options: StoryboardOptions) -> int:
        """Draw storyboard frames and contact sheets and return exit code."""


class SplitCommand(ABC):
    """Split `scenes.json` into one file per scene with `include` entries."""

    @abstractmethod
    def run(self, options: SplitOptions) -> int:
        """Split the project's scene file and return exit code."""


class DescribeCommand(ABC):
    """Print `scenes.json` key docs or regenerate schemas and `KEYS.md`."""

    @abstractmethod
    def run(self, options: DescribeOptions) -> int:
        """Print key docs or write generated schema/markdown docs and return exit code."""
