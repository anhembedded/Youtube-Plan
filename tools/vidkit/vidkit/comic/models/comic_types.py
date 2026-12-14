"""Immutable value types and errors for `vidkit.comic` (VK-156..161)."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Literal

from vidkit.core import Colour, Span, VidkitError

__all__ = [
    "CharacterBundle",
    "CharacterProfile",
    "ComicError",
    "ComicMotionTag",
    "LayerRegion",
    "ManpuAnchorSpec",
    "MasterFrameSpec",
    "PanelSpec",
    "PolygonPoint",
    "SfxTextSpec",
    "SignatureFxPreset",
    "SpeechBubbleSpec",
    "SplitKeyframe",
]


class ComicError(VidkitError):
    """User-facing input, mask, or bundle error in `vidkit.comic` (VK-42).

    >>> e = ComicError("bad polygon", fix="use >= 3 points")
    >>> "bad polygon" in str(e)
    True
    """


@dataclass(frozen=True)
class PolygonPoint:
    """Normalized 2D point in frame ratio coordinates (`[-0.25, 1.25]`).

    >>> PolygonPoint(0.5, 0.25).x
    0.5
    """

    x: float
    y: float

    def __post_init__(self) -> None:
        if not (-0.25 <= self.x <= 1.25 and -0.25 <= self.y <= 1.25):
            raise ComicError(f"polygon point ({self.x}, {self.y}) out of range [-0.25, 1.25]", fix="use normalized coordinates within [-0.25, 1.25]")


@dataclass(frozen=True)
class SplitKeyframe:
    """One deterministic keyframe for animated `DiagonalSplitLayer` (VK-170).

    >>> SplitKeyframe(0.35, 0.48, 0.40).easing
    'ease_in_out'
    """

    at: float
    split_top_x: float
    split_bottom_x: float
    easing: Literal["linear", "ease_in", "ease_out", "ease_in_out"] = "ease_in_out"

    @classmethod
    def from_mapping(cls, raw: object) -> "SplitKeyframe":
        """Build a `SplitKeyframe` from a JSON mapping (`VK-170`).

        >>> SplitKeyframe.from_mapping({"at": 0.2, "split_top_x": 0.5, "split_bottom_x": 0.4}).split_top_x
        0.5
        """
        if not isinstance(raw, dict) or not {"at", "split_top_x", "split_bottom_x"} <= raw.keys():
            raise ComicError(f"incomplete split_keys entry {raw!r}", fix="include `at`, `split_top_x` and `split_bottom_x`")
        try:
            return cls(float(raw["at"]), float(raw["split_top_x"]), float(raw["split_bottom_x"]), str(raw.get("easing", "ease_in_out")))
        except (TypeError, ValueError) as exc:
            raise ComicError(f"invalid split_keys numeric value in {raw!r}: {exc}", fix="use numeric `at`, `split_top_x` and `split_bottom_x`") from exc

    def __post_init__(self) -> None:
        if self.at < 0:
            raise ComicError(f"SplitKeyframe.at must be >= 0, got {self.at}", fix="use non-negative seconds from clip start")
        if not (0.0 <= self.split_top_x <= 1.0 and 0.0 <= self.split_bottom_x <= 1.0):
            raise ComicError("split_top_x and split_bottom_x must be in [0.0, 1.0]", fix="use normalized x ratios")
        if self.easing not in {"linear", "ease_in", "ease_out", "ease_in_out"}:
            raise ComicError(f"unsupported SplitKeyframe.easing {self.easing!r}", fix="use linear, ease_in, ease_out or ease_in_out")


@dataclass(frozen=True)
class PanelSpec:
    """Polygon panel layout configuration on a MasterFrame (VK-156, VK-170).

    >>> pts = (PolygonPoint(0.0, 0.0), PolygonPoint(1.0, 0.0), PolygonPoint(1.0, 1.0))
    >>> PanelSpec(kind="inset", polygon=pts).kind
    'inset'
    """

    kind: Literal["full_bleed", "diagonal_split", "inset", "panel_breaking"]
    polygon: tuple[PolygonPoint, ...]
    border_width_ratio: float = 0.006
    border_colour: Colour = (255, 255, 255)
    gutter_colour: Colour = (20, 20, 24)
    enter_offset: tuple[float, float] = (0.0, 0.0)
    enter_seconds: float = 0.0
    split_keys: tuple[SplitKeyframe, ...] = ()
    placement: Literal["canvas", "panel"] = "canvas"
    focal: tuple[float, float] = (0.5, 0.5)
    zoom: float = 1.0
    enter_scale: float = 1.0
    exit_seconds: float = 0.0
    exit_offset: tuple[float, float] = (0.0, 0.0)
    exit_scale: float = 1.0

    def __post_init__(self) -> None:
        if len(self.polygon) < 3:
            raise ComicError(f"panel polygon needs >= 3 points, got {len(self.polygon)}", fix="provide at least 3 PolygonPoint vertices")
        if self.border_width_ratio < 0 or self.enter_seconds < 0:
            raise ComicError("border_width_ratio and enter_seconds must be >= 0", fix="set non-negative ratio and seconds")
        self._check_placement()

    def _check_placement(self) -> None:
        """Validate the panel-local placement and open/collapse keys (VK-175, VK-176)."""
        if self.placement not in ("canvas", "panel"):
            raise ComicError(f"unknown placement {self.placement!r}", fix="use `placement` canvas (default) or panel")
        if not all(0.0 <= v <= 1.0 for v in self.focal):
            raise ComicError(f"focal {self.focal} is outside 0..1", fix="write `focal` as [x, y] with each value from 0 to 1")
        if self.zoom < 1.0:
            raise ComicError(f"zoom {self.zoom} is below 1", fix="use `zoom` >= 1 (1 fills the panel)")
        if self.enter_scale <= 0 or self.exit_scale <= 0 or self.exit_seconds < 0:
            raise ComicError("enter_scale and exit_scale must be > 0 and exit_seconds >= 0", fix="use positive scales and non-negative `exit_seconds`")


@dataclass(frozen=True)
class LayerRegion:
    """One foreground or inset region to decompose from a MasterFrame (VK-157).

    >>> LayerRegion(name="fg", mask_path=Path("mask.png")).name
    'fg'
    """

    name: str
    mask_path: Path | None = None
    polygon: tuple[PolygonPoint, ...] | None = None
    z_order: int = 1
    depth: float = 1.0
    motion_kind: Literal["static", "breath", "bob", "slide_in", "parallax", "pop_in"] = "static"
    amplitude_ratio: float = 0.015
    period_seconds: float = 2.0
    inpaint_radius_ratio: float = 0.01

    def __post_init__(self) -> None:
        if self.mask_path is None and self.polygon is None:
            raise ComicError(f"layer region '{self.name}' requires mask_path or polygon", fix="set mask_path or polygon")
        if self.motion_kind != "static" and self.period_seconds <= 0:
            raise ComicError(f"layer region '{self.name}' period_seconds must be > 0", fix="set positive period_seconds")


@dataclass(frozen=True)
class MasterFrameSpec:
    """Cohesive 16:9 MasterFrame plate and its decomposed regions (VK-156..157).

    >>> MasterFrameSpec(image_path=Path("beat1.png")).push_zoom
    (1.0, 1.0)
    """

    image_path: Path
    regions: tuple[LayerRegion, ...] = ()
    push_zoom: tuple[float, float] = (1.0, 1.0)
    tilt_deg: float = 0.0
    shake_px_ratio: float = 0.0

    def __post_init__(self) -> None:
        if not str(self.image_path):
            raise ComicError("image_path must not be empty", fix="provide a valid Path to the master frame image")
        if self.push_zoom[0] <= 0 or self.push_zoom[1] <= 0:
            raise ComicError("push_zoom factors must be > 0", fix="set positive start and end zoom factors")


@dataclass(frozen=True)
class SpeechBubbleSpec:
    """Comic speech bubble specification (VK-158).

    >>> SpeechBubbleSpec(style="normal", text="Hi!", box_ratio=(0.1, 0.1, 0.5, 0.3)).text
    'Hi!'
    """

    style: Literal["normal", "spiky_shout", "dashed_whisper", "cloud_thought", "hesitation", "deadpan_minimal", "extracted_overlay"]
    text: str
    box_ratio: tuple[float, float, float, float]
    tail_tip_ratio: tuple[float, float] | None = None
    target_phrase: str | None = None
    overlay_image_path: Path | None = None
    pop_seconds: float = 0.14
    text_box_ratio: tuple[float, float, float, float] | None = None
    font_role: str = "serif_semibold"
    hold_highlight: bool = False
    max_font_ratio: float | None = None

    def __post_init__(self) -> None:
        if self.style == "extracted_overlay" and self.overlay_image_path is None:
            raise ComicError("extracted_overlay bubble requires overlay_image_path", fix="set overlay_image_path to extracted RGBA bubble")
        if self.style != "extracted_overlay" and not self.text:
            raise ComicError("speech bubble text must not be empty", fix="provide spoken dialogue text")
        x0, y0, x1, y1 = self.box_ratio
        if x1 <= x0 or y1 <= y0:
            raise ComicError(f"invalid box_ratio {self.box_ratio}", fix="ensure x1 > x0 and y1 > y0")
        if self.text_box_ratio is not None:
            a, b, c, d = self.text_box_ratio
            if self.style != "extracted_overlay" or not self.text.strip() or not (0 <= a < c <= 1 and 0 <= b < d <= 1):
                raise ComicError("invalid paper bubble text box", fix="use extracted_overlay with text and a text_box_ratio inside the bubble")
        if self.max_font_ratio is not None and not (0.0 < self.max_font_ratio <= 1.0):
            raise ComicError(f"invalid max_font_ratio {self.max_font_ratio}", fix="set max_font_ratio within (0, 1]")


@dataclass(frozen=True)
class SfxTextSpec:
    """Stylized comic SFX lettering specification (VK-158).

    >>> SfxTextSpec(text="SPLASH!", anchor_ratio=(0.5, 0.3)).text
    'SPLASH!'
    """

    text: str
    anchor_ratio: tuple[float, float]
    tilt_deg: float = -8.0
    scale: float = 1.0
    burst_style: Literal["none", "impact", "radial"] = "impact"

    def __post_init__(self) -> None:
        if not self.text or self.scale <= 0:
            raise ComicError("SfxTextSpec requires non-empty text and scale > 0", fix="set valid text and positive scale")


@dataclass(frozen=True)
class ManpuAnchorSpec:
    """Head-unit (`U`) anchored comic emotion symbol specification (VK-159).

    >>> ManpuAnchorSpec(kind="sweat").kind
    'sweat'
    """

    kind: str
    asset_path: Path | None = None
    head_center_ratio: tuple[float, float] = (0.5, 0.35)
    head_height_u_ratio: float = 0.25
    offset_u: tuple[float, float] = (-0.6, -0.2)
    size_u: float = 0.35
    pulse_hz: float = 0.0

    def __post_init__(self) -> None:
        if self.head_height_u_ratio <= 0 or self.size_u <= 0 or self.pulse_hz < 0:
            raise ComicError("ManpuAnchorSpec requires head_height_u_ratio > 0, size_u > 0, pulse_hz >= 0", fix="use positive U ratios")


@dataclass(frozen=True)
class CharacterProfile:
    """Anatomical and visual identity target for one character (VK-160).

    >>> CharacterProfile("gemma", "Gemma", 164.0, 7.25, 3.0, (), "jessica", ()).char_id
    'gemma'
    """

    char_id: str
    display_name: str
    height_cm: float
    heads_tall: float
    footwear_cm: float
    palette: tuple[tuple[str, Colour], ...]
    voice_preset: str
    ref_plate_paths: tuple[Path, ...]

    def __post_init__(self) -> None:
        if self.height_cm <= 0 or self.heads_tall <= 0 or self.footwear_cm < 0:
            raise ComicError("CharacterProfile dimensions must be positive", fix="check height_cm, heads_tall and footwear_cm")


@dataclass(frozen=True)
class SignatureFxPreset:
    """Named signature FX preset with strictly immutable primitive parameters (VK-159..160).

    >>> SignatureFxPreset(name="panic-shift", kind="color_shift").kind
    'color_shift'
    """

    name: str
    kind: Literal["speed_lines", "impact_frame", "color_shift", "deadpan_hold", "screen_shake"]
    params: tuple[tuple[str, str | int | float | bool], ...] = ()

    def __post_init__(self) -> None:
        if not self.name:
            raise ComicError("SignatureFxPreset name must not be empty", fix="provide a kebab-case preset name")


@dataclass(frozen=True)
class CharacterBundle:
    """Independent per-character data & preset package (VK-160).

    >>> prof = CharacterProfile("cap", "Cap", 182.0, 7.75, 2.5, (), "mark", ())
    >>> CharacterBundle(schema_version="1.0", profile=prof).profile.char_id
    'cap'
    """

    schema_version: str
    profile: CharacterProfile
    signature_fx: tuple[SignatureFxPreset, ...] = ()
    manpu_assets: tuple[tuple[str, Path], ...] = ()

    def __post_init__(self) -> None:
        if not self.schema_version:
            raise ComicError("CharacterBundle schema_version must not be empty", fix="set schema_version e.g. '1.0'")


@dataclass(frozen=True)
class ComicMotionTag:
    """Static lint metadata emitted by comic layers for `SplitAttentionRule` (VK-161).

    >>> ComicMotionTag(role="deadpan_hold", min_silence_seconds=1.0).min_silence_seconds
    1.0
    """

    role: Literal["comic_panel", "comic_layer", "comic_speech", "comic_fx", "deadpan_hold"]
    disruptive: bool = False
    target_phrase_span: Span | None = None
    min_silence_seconds: float = 0.0

    def __post_init__(self) -> None:
        if self.min_silence_seconds < 0:
            raise ComicError("min_silence_seconds must be >= 0", fix="use a non-negative silence duration")
