"""Shared value types (contracts-lite of the walking skeleton; EPIC-009A makes them official).

Conventions: a Frame is a Pillow RGBA image with straight (not premultiplied) alpha, sRGB 8 bit, origin top-left, y down. Time is in seconds;
frame `i` is at `t = i / fps`.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path

from PIL import Image

from .errors import VidkitError

__all__ = ["Frame", "Colour", "Composition", "Picture", "Theme", "MediaFacts", "DeliveryPlan", "SubtitleStreamFacts", "SubtitleTrack"]

Frame = Image.Image
Colour = tuple[int, int, int]


@dataclass(frozen=True)
class Composition:
    """Size, frame rate and length of a video (VK-03).

    >>> c = Composition(1080, 1920, 30, 2.0)
    >>> (c.frames, c.time_of(45), c.size)
    (60, 1.5, (1080, 1920))
    """
    width: int
    height: int
    fps: int
    seconds: float

    def __post_init__(self) -> None:
        if self.width < 2 or self.height < 2 or self.width % 2 or self.height % 2:
            raise VidkitError(f"size {self.width}x{self.height} is not usable", fix="use an even width and height of at least 2")
        if self.fps < 1 or self.seconds <= 0 or round(self.seconds * self.fps) < 1:
            raise VidkitError(f"fps {self.fps} and length {self.seconds} s give no frame", fix="use fps of at least 1 and a length of at least one frame")

    @property
    def frames(self) -> int:
        return round(self.seconds * self.fps)

    @property
    def size(self) -> tuple[int, int]:
        return (self.width, self.height)

    def time_of(self, i: int) -> float:
        return i / self.fps


@dataclass(frozen=True)
class Picture:
    """A loaded image and the colour of its own backdrop (VK-07).

    >>> Picture(Image.new("RGBA", (4, 4)), (143, 140, 142)).backdrop
    (143, 140, 142)
    """
    image: Image.Image
    backdrop: Colour
    array: object | None = None
    path: str = ""

    @property
    def size(self) -> tuple[int, int]:
        return self.image.size

    def with_backdrop(self, colour: Colour) -> Picture:
        return replace(self, backdrop=colour)


@dataclass(frozen=True)
class Theme:
    """Colours and layout bands of one niche, as plain values `core` can use. Positions (`title_y`, `source_y`, `safe_*`) and the base font sizes are written
    for a frame of `reference_width` x `reference_height` pixels and are scaled to the real frame, so any frame size works (D-076).

    >>> (Theme().title_y, Theme().reference_width, Theme().card_style)
    (400, 1080, 'panel')
    """
    background: Colour = (18, 22, 26)
    text: Colour = (255, 255, 255)
    stroke: Colour = (20, 20, 20)
    accent: Colour = (222, 180, 90)
    title_y: int = 400
    source_y: int = 90
    safe_left: int = 120
    safe_right: int = 960
    reference_width: int = 1080
    reference_height: int = 1920
    paper: Colour = (243, 240, 233)
    ink: Colour = (31, 31, 33)
    accent_deep: Colour = (150, 122, 52)
    patina: Colour = (104, 114, 98)
    rule: Colour = (120, 120, 118)
    rule_weight: int = 1
    subtitle_text: Colour = (255, 255, 255)
    subtitle_stroke: Colour = (20, 20, 20)
    card_style: str = "panel"
    map_style: str = "paper"
    corner_radius: int = 28
    panel_opacity: float = 0.84
    pulse: bool = True
    caps_tracking: float = 0.12
    source_testimony: Colour = (36, 59, 85)
    source_record: Colour = (140, 74, 47)
    source_photo: Colour = (70, 68, 62)
    source_today: Colour = (84, 102, 86)

    def __post_init__(self) -> None:
        if self.card_style not in ("panel", "label", "editorial"):
            raise VidkitError(f"card_style must be 'panel', 'label' or 'editorial', got '{self.card_style}'", fix="use 'panel', 'label' or 'editorial'")
        if self.map_style not in ("paper", "dark", "glass", "vellum"):
            raise VidkitError(f"unknown map_style {self.map_style!r}", fix="use 'paper', 'dark', 'glass' or 'vellum'")
        if self.corner_radius < 0:
            raise VidkitError(f"corner_radius must be at least 0, got {self.corner_radius}", fix="use corner_radius >= 0")
        if not 0.0 <= self.panel_opacity <= 1.0:
            raise VidkitError(f"panel_opacity must be between 0.0 and 1.0, got {self.panel_opacity}", fix="use a value between 0.0 and 1.0")
        if self.rule_weight < 1:
            raise VidkitError(f"rule_weight must be at least 1, got {self.rule_weight}", fix="use rule_weight >= 1")


@dataclass(frozen=True)
class SubtitleTrack:
    """The subtitle track to mux into a video: an SRT file, its ISO 639-2 language, its name and whether a player shows it by itself.

    >>> SubtitleTrack(Path("a.srt"), "eng", "English", True).language
    'eng'
    """
    path: Path
    language: str
    title: str
    default: bool


@dataclass(frozen=True)
class SubtitleStreamFacts:
    """What a probe says about one subtitle stream of a file.

    >>> SubtitleStreamFacts("subrip", "vie", False, False).forced
    False
    """
    codec: str
    language: str
    default: bool
    forced: bool


@dataclass(frozen=True)
class DeliveryPlan:
    """How the speech of one video reaches the viewer (D-186): whether there is speech, whether the words are drawn into the picture, whether the subtitle track
    is on by itself, and the language code and name of the track (empty without speech).

    >>> DeliveryPlan(True, False, True, "eng", "English").burned
    False
    """
    speech: bool
    burned: bool
    track_default: bool
    language: str
    title: str


@dataclass(frozen=True)
class MediaFacts:
    """What ffprobe says about a file.

    >>> MediaFacts(1080, 1920, 30.0, 2.0, 1, 1).duration
    2.0
    """
    width: int
    height: int
    fps: float
    duration: float
    video_streams: int
    audio_streams: int
    container: str = ""
    subtitles: tuple = ()
