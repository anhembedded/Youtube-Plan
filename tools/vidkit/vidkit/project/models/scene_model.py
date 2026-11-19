"""Immutable value objects representing the scene file structure (EPIC-016D, CR-5)."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

__all__ = [
    "BaseLayerSpec", "BracketLayerSpec", "CameraKeySpec", "CameraSpec", "CardLayerSpec",
    "DatelineLayerSpec", "Diagnostic", "EndCardLayerSpec", "FootageLayerSpec", "GridLayerSpec", "JoinSpec",
    "JourneyLayerSpec", "LoudnessSpec", "LoupeLayerSpec", "MapDeclarationSpec", "MiniMapLayerSpec",
    "ObjectCaptionLayerSpec", "PanLayerSpec", "PushLayerSpec", "SceneFileSpec", "SceneMusicSpec",
    "SceneSpec", "SfxSpec", "SoundLevelSpec", "SourceTagLayerSpec", "SplitLayerSpec",
    "SpotlightLayerSpec", "SubtitleOverrideSpec", "TimelineLayerSpec", "TitleSpec", "TrackLayerSpec",
]


@dataclass(frozen=True)
class Diagnostic:
    """A validation issue found in a scene file."""
    severity: str
    file: str
    scene: str | None
    entry_index: int | None
    key: str | None
    message: str
    fix: str


@dataclass(frozen=True)
class CameraKeySpec:
    """A keyframe for a camera: moment in scene time and bounding box."""
    time: object
    x: float
    y: float
    w: float


@dataclass(frozen=True)
class CameraSpec:
    """A named camera looking at a picture through keyframes."""
    name: str
    picture: str
    keys: tuple[CameraKeySpec, ...]
    ease: str = "smooth"
    through: float = 0.0


@dataclass(frozen=True)
class TitleSpec:
    """A text title overlay on a scene."""
    text: str
    at: object = 0.0
    until: object = None
    size: int = 64


@dataclass(frozen=True)
class SubtitleOverrideSpec:
    """Per-scene subtitle styling overrides."""
    size: int | None = None
    bottom: float | None = None
    edge: float | None = None
    highlight: bool | None = None


@dataclass(frozen=True)
class BaseLayerSpec:
    """Base specification for any visual layer."""
    fx: str
    source: str | None = None
    span: tuple[object, object] | None = None
    extra: dict[str, Any] = field(default_factory=dict)

    def __getattr__(self, name: str) -> Any:
        if name in self.extra:
            return self.extra[name]
        raise AttributeError(f"{type(self).__name__} has no attribute {name!r}")

    def __contains__(self, key: str) -> bool:
        if hasattr(self, key):
            val = getattr(self, key)
            return val is not None and val != "" and val != ()
        return key in self.extra

    def get(self, key: str, default: Any = None) -> Any:
        if hasattr(self, key):
            val = getattr(self, key)
            return val if val is not None else default
        return self.extra.get(key, default)

    def __getitem__(self, key: str) -> Any:
        if hasattr(self, key):
            val = getattr(self, key)
            if val is not None:
                return val
        if key in self.extra:
            return self.extra[key]
        raise KeyError(key)


@dataclass(frozen=True)
class PushLayerSpec(BaseLayerSpec):
    """FX-01: slow push zoom on a picture."""
    picture: str = ""
    dz: float = 0.03
    max_zoom: float | None = None
    backdrop: tuple[int, int, int] | None = None


@dataclass(frozen=True)
class PanLayerSpec(BaseLayerSpec):
    """FX-02: picture seen through a camera."""
    camera: str = ""
    picture: str = ""
    backdrop: tuple[int, int, int] | None = None


@dataclass(frozen=True)
class SpotlightLayerSpec(BaseLayerSpec):
    """FX-03: dim outside a highlighted box."""
    camera: str = ""
    box: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)
    dim: float = 0.6


@dataclass(frozen=True)
class BracketLayerSpec(BaseLayerSpec):
    """FX-04: dimension bracket with measurement text."""
    camera: str = ""
    box: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)
    label: str = ""
    horizontal: bool = True


@dataclass(frozen=True)
class LoupeLayerSpec(BaseLayerSpec):
    """FX-05: circular loupe zoom on a region."""
    picture: str = ""
    camera: str = ""
    box: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)


@dataclass(frozen=True)
class SplitLayerSpec(BaseLayerSpec):
    """FX-06: split compare between two pictures."""
    pictures: tuple[str, str] = ("", "")
    boxes: tuple[tuple[float, ...], ...] | None = None
    real_widths: tuple[float, float] | None = None
    labels: tuple[str, str] | None = None
    reveal_under: bool = False
    slide: float = 0.6
    push: float = 0.05
    margin: float = 1.7
    label_gap: float | None = None
    fade_out: float | None = None


@dataclass(frozen=True)
class CardLayerSpec(BaseLayerSpec):
    """FX-07, FX-09, FX-10: graphical text / info cards."""
    lines: tuple[Any, ...] = ()
    card: str | None = None
    camera: str | None = None
    box: tuple[float, float, float, float] | None = None
    backdrop: tuple[int, int, int] | None = None
    question: str | None = None
    options: tuple[str, ...] | None = None
    answer: int | None = None
    y: float | None = None
    size: int | None = None
    opacity: float | None = None
    emphasis: tuple[Any, ...] = ()


@dataclass(frozen=True)
class MapDeclarationSpec:
    """Declaration of map layers and geographic names."""
    layers: tuple[str, ...] = ()
    names: tuple[str, ...] = ()


@dataclass(frozen=True)
class JourneyLayerSpec(BaseLayerSpec):
    """FX-08: map journey route animation."""
    map_declaration: MapDeclarationSpec | None = None
    routes: tuple[Any, ...] = ()
    stops: tuple[Any, ...] = ()
    points: tuple[tuple[float, float], ...] = ()
    camera: str = ""
    draw_seconds: float = 2.0
    style: str | None = None
    window: tuple[float, float, float, float] | None = None
    places: tuple[Any, ...] = ()
    rivers: tuple[Any, ...] = ()
    border_policy: str = "none"
    fig: str = "FIG. 1"
    title: str = ""
    subtitle: str = ""
    footer: str = ""
    source_name: str = "Natural Earth"
    map_box: tuple[float, float, float, float] | None = None
    route_label: str = ""
    push: float = 0.0
    zoom_from: tuple[float, float, float, float] | None = None
    route_span: tuple[float, float] | None = None
    relief: bool = True


@dataclass(frozen=True)
class TimelineLayerSpec(BaseLayerSpec):
    """FX-15: visual timeline or ruler timeline."""
    entries: tuple[Any, ...] = ()
    figure: tuple[str, str] | None = None
    style: str | None = None
    start_year: float | None = None
    end_year: float | None = None
    title: str = ""
    fig: str = ""
    subtitle: str = ""
    footer: str = ""
    events: tuple[Any, ...] = ()
    dimensions: tuple[Any, ...] = ()
    silences: tuple[Any, ...] = ()
    scale_break: Any | None = None
    major_step: float = 20.0
    minor_step: float = 5.0
    y: float = 0.60


@dataclass(frozen=True)
class GridLayerSpec(BaseLayerSpec):
    """FX-16: multi-cell detail grid."""
    pictures: tuple[str, ...] = ()
    focus: tuple[float, float, float, float] = (0.0, 0.0, 0.0, 0.0)
    cells: tuple[Any, ...] = ()
    boxes: tuple[tuple[float, ...], ...] = ()
    labels: tuple[str, ...] = ()
    camera: str = ""
    columns: int | None = None
    split: float | None = None
    slide: float | None = None
    push: float | None = None
    margin: float | None = None
    since: object | None = None


@dataclass(frozen=True)
class FootageLayerSpec(BaseLayerSpec):
    """FX-17: B-roll video clip."""
    clip: str = ""
    mode: str = "fill"
    from_sec: float = 0.0
    speed: float = 1.0
    fade: tuple[float, float] = (0.0, 0.0)
    push: float | None = None
    grain: float | None = None
    vignette: float | None = None
    fit: str | None = None
    focus: tuple[float, float] | None = None
    seed: int = 0
    crop: tuple[float, float, float, float] | None = None
    box: tuple[float, float, float, float] | None = None
    rect: tuple[float, float, float, float] | None = None
    border: bool = True


@dataclass(frozen=True)
class TrackLayerSpec(BaseLayerSpec):
    """FX-18: animated tracks and trails."""
    picture: str = ""
    camera: str = ""
    tracks: tuple[dict[str, Any], ...] = ()


@dataclass(frozen=True)
class SourceTagLayerSpec(BaseLayerSpec):
    """FX-19: archive source tag."""
    category: str = ""
    text: str = ""
    country: str = ""
    badge: str | None = None
    y: float = 0.08
    x: float | None = None
    size: int = 36


@dataclass(frozen=True)
class DatelineLayerSpec(BaseLayerSpec):
    """FX-20: historical dateline / location tag."""
    text: str = ""
    y: float = 0.12
    x: float | None = None
    size: int = 42
    align: str = "center"


@dataclass(frozen=True)
class EndCardLayerSpec(BaseLayerSpec):
    """FX-21: closing credits / end card."""
    title: str = ""
    eyebrow: str = ""
    subtitle: str = ""
    fields: tuple[tuple[str, str], ...] = ()
    museum: str = ""
    credit: str = ""
    promise: str = ""
    follow: str = ""
    bottom: float | None = None


@dataclass(frozen=True)
class ObjectCaptionLayerSpec(BaseLayerSpec):
    """FX-22: museum object detail caption."""
    name: str = ""
    lines: tuple[str, ...] = ()
    top: float | None = None


@dataclass(frozen=True)
class MiniMapLayerSpec(BaseLayerSpec):
    """FX-23: geographic minimap locator."""
    camera: str | None = None
    picture: str = ""
    labels: tuple[str, ...] | None = None
    view: tuple[float, float] | None = None
    width: float | None = None
    top: float | None = None


@dataclass(frozen=True)
class SfxSpec:
    """A sound effect event."""
    id: str
    at: object
    until: object | None = None
    seconds: float | None = None
    loop: bool = False
    fade: tuple[float, float] = (0.0, 0.0)


@dataclass(frozen=True)
class SceneMusicSpec:
    """Music cue specific to a scene."""
    id: str
    below_db: float | None = None
    from_moment: object = 0.0
    until_moment: object = "end"
    fade: tuple[float, float] = (1.5, 1.5)


@dataclass(frozen=True)
class JoinSpec:
    """Transition between scenes."""
    fx: str
    seconds: float


@dataclass(frozen=True)
class LoudnessSpec:
    """Loudness specification."""
    lufs: float
    true_peak_db: float | None = None


@dataclass(frozen=True)
class SoundLevelSpec:
    """Measured or offset sound level."""
    offset_db: float
    file_mean_db: float | None = None


@dataclass(frozen=True)
class SceneSpec:
    """Specification of one scene in scenes.json."""
    name: str
    source: str = ""
    cameras: dict[str, CameraSpec] = field(default_factory=dict)
    layers: tuple[BaseLayerSpec, ...] = ()
    title: TitleSpec | None = None
    subtitles: bool = True
    subtitle_override: SubtitleOverrideSpec | None = None
    sfx: tuple[SfxSpec, ...] = ()
    music: tuple[SceneMusicSpec, ...] = ()


@dataclass(frozen=True)
class SceneFileSpec:
    """Complete strongly-typed specification of a scenes.json file."""
    version: int = 1
    tail: float = 0.0
    lang: str | None = None
    phrases: dict[str, dict[str, str]] = field(default_factory=dict)
    pictures: dict[str, str] = field(default_factory=dict)
    clips: dict[str, str] = field(default_factory=dict)
    scenes: tuple[SceneSpec, ...] = ()
    join: JoinSpec | None = None
    loudness: LoudnessSpec | None = None
    sound_levels: dict[str, SoundLevelSpec] = field(default_factory=dict)
    voice_mean_db: float | None = None
    music_below_db: float | None = None
    source_size: int | None = None
