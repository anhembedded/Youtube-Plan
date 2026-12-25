"""Immutable options models for vidkit CLI commands (EPIC-016C, VK-79)."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from vidkit.core import DeliveryPlan
from typing import TYPE_CHECKING

from .render_profile import MotionSettings

if TYPE_CHECKING:
    from vidkit.core import MediaFacts
    from vidkit.qa import CheckRow, Levels

__all__ = [
    "BenchOptions",
    "BuildOptions",
    "CheckOptions",
    "CutoutOptions",
    "DescribeOptions",
    "FrameOptions",
    "FxDemoOptions",
    "MakeOptions",
    "NextOptions",
    "ReviewOptions",
    "ReviewResult",
    "SceneOptions",
    "StoryboardOptions",
]


@dataclass(frozen=True)
class BuildOptions:
    """Options for `video-build`."""
    folder: Path
    quality: str = "sample"
    encoder: str = "auto"
    accel: str = "auto"
    workers: int | None = None
    repo: Path | None = None
    lint_only: bool = False
    draft_scale: float = 1.0
    draft_fps: int | None = None       # frames a second of a draft build (`--draft-fps`, VK-179)
    safe_zone: bool = False            # paint the safe-zone strips on the video (`--safe-zone`, VK-182)
    audio_only: bool = False
    no_audio: bool = False
    estimate_only: bool = False
    motion: MotionSettings = field(default_factory=MotionSettings)
    scene_cache: str = "off"
    scene_cache_gb: float = 8.0
    verify_scene_cache: bool = False
    clear_scene_cache: bool = False


@dataclass(frozen=True)
class MakeOptions:
    """Options for `video-make`."""
    folder: Path
    quality: str = "sample"
    encoder: str = "auto"
    accel: str = "auto"
    workers: int | None = None
    accept: bool = False
    no_sheets: bool = False
    clips: Path | None = None
    longest_pauses: tuple[str, ...] = ()
    repo: Path | None = None
    draft_scale: float = 1.0
    draft_fps: int | None = None       # frames a second of a draft build (`--draft-fps`, VK-179)
    safe_zone: bool = False            # paint the safe-zone strips on the video (`--safe-zone`, VK-182)
    audio_only: bool = False
    estimate_only: bool = False
    motion: MotionSettings = field(default_factory=MotionSettings)
    scene_cache: str = "off"
    scene_cache_gb: float = 8.0
    verify_scene_cache: bool = False
    clear_scene_cache: bool = False

    def to_build_options(self, lint_only: bool = False) -> BuildOptions:
        """Forward applicable options to `BuildOptions` without manual Namespace construction."""
        return BuildOptions(
            folder=self.folder,
            quality=self.quality,
            encoder=self.encoder,
            accel=self.accel,
            workers=self.workers,
            repo=self.repo,
            lint_only=lint_only,
            draft_scale=self.draft_scale,
            draft_fps=self.draft_fps,
            safe_zone=self.safe_zone,
            audio_only=self.audio_only,
            estimate_only=self.estimate_only,
            motion=self.motion,
            scene_cache=self.scene_cache,
            scene_cache_gb=self.scene_cache_gb,
            verify_scene_cache=self.verify_scene_cache,
            clear_scene_cache=self.clear_scene_cache,
        )

    def to_review_options(self, video: Path, out: Path | None = None, plan: DeliveryPlan | None = None, srt: Path | None = None) -> ReviewOptions:
        """Forward applicable options to `ReviewOptions`."""
        return ReviewOptions(
            video=video,
            out=out or Path("review_out"),
            no_sheets=self.no_sheets,
            repo=self.repo,
            plan=plan,
            srt=srt,
        )


@dataclass(frozen=True)
class CheckOptions:
    """Options for `video-check`."""
    folder: Path
    repo: Path | None = None


@dataclass(frozen=True)
class SoundOptions:
    """Options for `video-sound`: the project and the margin (dB) `SOUND-UNDER` allows below the pack's bed limit (`None`: the tool's default)."""
    folder: Path
    repo: Path | None = None
    under_margin_db: float | None = None
    stems: bool = False
    dialogue_qc: bool = False


@dataclass(frozen=True)
class DoctorOptions:
    """Options for `video-doctor`: a project folder (to check the fonts of its niche pack too) and the repository root."""
    project: Path | None = None
    repo: Path | None = None


@dataclass(frozen=True)
class FrameOptions:
    """Options for `video-frame`."""
    folder: Path
    at: tuple[float, ...] = ()
    out: Path | None = None
    repo: Path | None = None
    accel: str = "auto"
    motion: MotionSettings = field(default_factory=MotionSettings)
    start: float | None = None
    end: float | None = None
    every: float | None = None
    count: int | None = None
    scenes_named: tuple[str, ...] = ()
    join: str | None = None
    scale: float = 1.0
    sheet: bool = False
    max_frames: int = 60
    info: bool = False
    no_image: bool = False
    with_audio: bool = False


@dataclass(frozen=True)
class SceneOptions:
    """Options for `video-scene`."""
    folder: Path
    scenes: tuple[str, ...]
    quality: str = "sample"
    encoder: str = "auto"
    accel: str = "auto"
    workers: int | None = None
    out: Path | None = None
    repo: Path | None = None
    draft_scale: float = 1.0
    draft_fps: int | None = None       # frames a second of a draft clip (`--draft-fps`, VK-179)
    motion: MotionSettings = field(default_factory=MotionSettings)
    alpha: str | None = None                       # `png` or `prores4444`: export with a transparent background and no sound (VK-140)


@dataclass(frozen=True)
class ReviewOptions:
    """Options for `video-review`."""
    video: Path
    srt: Path | None = None
    out: Path = Path("review_out")
    step: float | None = None
    no_sheets: bool = False
    niche: str | None = None
    repo: Path | None = None
    plan: DeliveryPlan | None = None
    project: Path | None = None


@dataclass(frozen=True)
class ReviewResult:
    """Findings and measurements collected during video review (EPIC-016C)."""
    rows: tuple
    facts: object
    levels: object
    exit_code: int


@dataclass(frozen=True)
class NextOptions:
    """Options for `video-next`."""
    folder: Path
    repo: Path | None = None


@dataclass(frozen=True)
class FxDemoOptions:
    """Options for `fx-demos`."""
    images: Path
    sounds: Path
    out: Path
    width: int | None = None
    height: int | None = None
    workers: int | None = None


@dataclass(frozen=True)
class BenchOptions:
    """Options for `video-bench`."""
    folder: Path
    workers: int | None = None
    sweep_workers: str | None = None
    every_k: int = 1
    override_size: str | None = None
    override_fps: int | None = None
    format: str = "markdown"
    json_out: Path | None = None
    profile_only: bool = False
    repo: Path | None = None
    encoder: str = "auto"
    accel: str = "auto"


@dataclass(frozen=True)
class CutoutOptions:
    """Options for `video-cutout`."""
    inputs: tuple[Path, ...]
    out: Path
    model: str = "birefnet-general"        # D-174
    erode_px: int = 0
    defringe: bool = True
    crop_margin: int | None = None
    sheet: Path | None = None
    background: tuple[int, int, int] = (24, 28, 44)
    force: bool = False
    manual_mask: Path | None = None
    background_fill: str | None = None


@dataclass(frozen=True)
class StoryboardOptions:
    """Options for `video-storyboard`."""
    folder: Path
    per_scene: int = 1
    out: Path | None = None
    repo: Path | None = None
    motion: MotionSettings = field(default_factory=MotionSettings)
    only: tuple[str, ...] = ()
    previews: bool = False


@dataclass(frozen=True)
class DescribeOptions:
    """Options for `video-describe`."""
    target: str | None = None
    all_keys: bool = False
    markdown: bool = False
    write_docs: bool = False
    repo: Path | None = None
