"""The values of a niche pack: everything one niche decides, as plain data (VK-36, D-076, D-077)."""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from vidkit.audio import PacingRules, PausePlan
from vidkit.core import Loudness, Theme
from vidkit.qa import ReviewProfile

__all__ = ["AssetSettings", "JoinSettings", "LintSettings", "MapPolicy", "NichePack", "ScriptTemplate", "SubtitleStyle", "VoiceSettings"]


@dataclass(frozen=True)
class LintSettings:
    """Which lint rules of the timeline a niche switches on, with their limits. A rule that is `None` or `False` is off: the tool has no opinion (D-076).

    >>> LintSettings().source_line
    False
    """
    still_seconds: float | None = None        # longest a picture may stand still, in seconds (VK-15)
    luma_floor: float | None = None           # the darkest a soft opening may go, of 255 (VK-11)
    source_line: bool = False                 # every picture needs a source line over it (VK-16)
    text_overlap: bool = False                # texts may not cover each other (VK-08)
    aspect_ratio: bool = False                # pictures must match composition aspect (no pillarbox)
    map_content: bool = True                  # check for empty map plates
    footage_fit: str | None = None            # required FX-17 `fit` mode (`'contain'` prevents cropping archival 4:3 clips)
    safe_area: dict[str, float] | None = None # strips of the reference frame the platform covers: top, bottom, left, right in pixels; none: no rule (LINT-SAFE-AREA, VK-108)
    contrast: dict[str, float] | None = None  # {"min": WCAG contrast ratio} letters need against what is behind them; none: no rule (LINT-CONTRAST, VK-108)
    banding: int | None = None                # longest one-level step, in pixels of a 1080-wide frame, a dark gradient may show; none: no rule (LINT-BANDING, VK-137)
    split_attention: bool = False             # comic effects may not cover the words they mark, deadpan holds stay silent (LINT-COMIC-SPLIT-ATTENTION, VK-161)
    sound_max_offset_db: dict[str, float] = field(default_factory=dict)   # per-SFX upper offset cap in dB (e.g. room tone <= -32)
    dwell_seconds: float | None = None        # longest one `VA-nn` picture may stay on screen in a row, in seconds; none: no rule (LINT-DWELL, VK-178)
    dwell_portrait_only: bool = True          # LINT-DWELL checks a portrait frame only (the long videos hold longer)
    crop_loss_min: float = 0.10               # share of a picture the fit may cut before a deep zoom counts as a double crop (BP-08 section 1)
    crop_zoom_warn: float | None = None       # zoom from which a picture that is cut by the fit is reported; none, with `crop_zoom_error`: no rule (LINT-DOUBLE-CROP, VK-178)
    crop_zoom_error: float | None = None      # zoom from which that report takes `bp08_level`
    overlay_static: bool = False              # text and badge overlays must have `dz` 0 and be transparent (LINT-TEXT-MOTION, VK-178)
    zoom_in_share: float | None = None        # most picture clips that may zoom in, as a share from 0 to 1; none: no rule (LINT-CAMERA-MIX, VK-178)
    join_mix: bool = False                    # the named joins may not all be one effect (LINT-JOIN-MIX, VK-178)
    bed_db_range: tuple[float, float] | None = None   # advised dB of the music under the voice, lowest then highest; none: no rule; the hard limit stays `bed_below_db` (LINT-BED-DB, VK-178)
    safe_zone: dict[str, dict[str, float]] | dict[str, float] | None = None   # strips the `--safe-zone` draft paints, only for the eye: `{"portrait": {...}, "landscape": {...}}` or one set of top, bottom, left, right in pixels of the reference frame; none: no overlay (VK-182)
    bp08_level: str = "warning"               # `warning` or `error`: what the BP-08 rules do to a build (VK-178)


@dataclass(frozen=True)
class SubtitleStyle:
    """How subtitles look and are cut: text size (for the theme's reference frame), the fraction of the frame height where the last line ends, the fade, whether the
    word being said is drawn in the accent colour (VK-24, D-082), and the limits of a caption.

    >>> SubtitleStyle().max_chars
    44
    """
    size: int = 48
    bottom: float = 0.84
    edge: float = 0.12
    highlight: bool = False
    max_chars: int = 44
    punctuation_min: int = 20
    min_seconds: float = 0.8
    merge_max: int = 68


@dataclass(frozen=True)
class ScriptTemplate:
    """The words of a niche's script template: the heading of the scene table, the pattern of a scene's name, the column that holds the voice-over (from 0) and the
    words that mark a dropped row of the asset register.

    >>> ScriptTemplate().column
    2
    """
    heading: str = "^## 2[.]"
    name_pattern: str = "SC-[0-9]+"
    column: int = 2
    dropped: tuple[str, ...] = ("dropped",)


@dataclass(frozen=True)
class VoiceSettings:
    """How the voice is read: the noise level and shortest pause that count as a pause of the speech, the abbreviations that do not end a sentence and the pauses
    put back when a voice is retimed.

    >>> VoiceSettings().noise_db
    -35.0
    """
    noise_db: float = -35.0
    min_pause: float = 0.18
    abbreviations: tuple[str, ...] = ("Mr.", "Mrs.", "Ms.", "Dr.", "St.", "No.", "ca.", "vs.", "c.")
    plan: PausePlan = field(default_factory=PausePlan)


@dataclass(frozen=True)
class JoinSettings:
    """The default join between two scenes: an effect `FX-nn` and its seconds.

    >>> JoinSettings().fx
    'FX-11'
    """
    fx: str = "FX-11"
    seconds: float = 0.5


@dataclass(frozen=True)
class AssetSettings:
    """The cap on one picture file in bytes (`None`: no cap).

    >>> AssetSettings().max_image_bytes is None
    True
    """
    max_image_bytes: int | None = None


@dataclass(frozen=True)
class MapPolicy:
    """What a niche forbids on a map: layers that may not be drawn and names that may not appear (VK-17, D-022), and the effects (`FX-nn`) whose scene entry must
    declare the map it shows, so that a forgotten declaration cannot pass the check unseen. `layers_allowed_in` lists, per language, forbidden layers that a cut in that language may draw (a pair of the language and its layers). Empty lists forbid and require nothing.

    >>> MapPolicy().forbidden_layers
    ()
    """
    forbidden_layers: tuple[str, ...] = ()
    forbidden_names: tuple[str, ...] = ()
    declare_for: tuple[str, ...] = ()
    layers_allowed_in: tuple[tuple[str, tuple[str, ...]], ...] = ()


@dataclass(frozen=True)
class NichePack:
    """One niche as data: its look, the lint rules it switches on, the review thresholds, the subtitle style, the script template, the voice settings, the loudness,
    the join, the asset cap, the map policy and the sound level of a music bed below the voice (lowest and highest dB). Chosen by `name`, never edited into the core.

    >>> NichePack("N").theme.title_y
    400
    """
    name: str
    font_family: str = "BeVietnamPro"
    fonts: dict[str, str] = field(default_factory=dict)
    niche_dir: Path | None = None
    theme: Theme = field(default_factory=Theme)
    lint: LintSettings = field(default_factory=LintSettings)
    review: ReviewProfile = field(default_factory=ReviewProfile)
    sheet_step: float = 1.0
    subtitles: SubtitleStyle = field(default_factory=SubtitleStyle)
    subtitles_portrait: SubtitleStyle | None = None
    script: ScriptTemplate = field(default_factory=ScriptTemplate)
    voice: VoiceSettings = field(default_factory=VoiceSettings)
    join: JoinSettings = field(default_factory=JoinSettings)
    assets: AssetSettings = field(default_factory=AssetSettings)
    map: MapPolicy = field(default_factory=MapPolicy)
    loudness: Loudness | None = None
    bed_below_db: tuple[float, float] = (26.0, 30.0)
    bed_default_db: float = 28.0
    sfx_gain_db: float = 0.0
    sfx_max_gain_db: float = 6.0
    focus_height: float = 0.5
    pacing: PacingRules = field(default_factory=PacingRules)
    particle_presets: dict[str, dict] = field(default_factory=dict)
    looks: dict[str, dict] = field(default_factory=dict)
    easings: dict[str, str] = field(default_factory=dict)
    defaults: dict = field(default_factory=dict)
