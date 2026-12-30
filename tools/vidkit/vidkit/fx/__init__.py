"""fx: the catalogue of visual effects (docs/fx/README.md, D-078)."""
from .contracts.card_painter import CardPainter
from .contracts.card_style import CardStyle
from .contracts.map_style import MapStyle
from .contracts.motion import Motion
from .contracts.overlay import Overlay
from .contracts.parallax_policy import ParallaxPolicy
from .contracts.path_trimmer import PathTrimmer, TrimSchedule
from .contracts.light_effect import LightEffect, LightEffectCatalogue
from .contracts.particle_presets import ParticlePresetBook
from .contracts.shape_anchor import ShapeAnchor
from .contracts.warp_field import WarpField
from .models.warp_pin import WarpPin
from .impl.mesh_warp import MeshWarp
from .impl.warp_fields import BendField, PinField, WaveField
from .impl.warp_layer import WarpLayer
from .impl.depth_layer import DepthLayer
from .contracts.time_remapper import TimeRemapper
from .models.time_map_point import TimeMapPoint
from .impl.time_remappers import FreezeRemap, PointRemap, ReverseRemap, SpeedRemap
from .models.particle_preset import ParticlePreset
from .impl.particle_field import ParticleField
from .impl.standard_particle_presets import StandardParticlePresets, preset_from
from .models.effect_spec import EffectSpec
from .impl.effect_layer import EffectLayer
from .impl.standard_light_effects import StandardLightEffects
from .impl.light_effects import ChromaticOffset, FilmGrain, Glow, LightSweep, Vignette
from .models.trim_range import TrimRange
from .impl.trim_path import TrimPath
from .impl.trim_schedules import KeyedTrim, StaticTrim, WriteOnTrim
from .contracts.text_animator import TextAnimator
from .contracts.track_snapper import TrackSnapper
from .models.card_line import CARD_STYLES, CardLine
from .models.grid_cell import GridCell
from .models.highlight_mark import MARK_KINDS, HighlightMark
from .models.track import TRACK_KINDS, Track
from .impl.anchored_shape import AnchoredShapeLayer, CameraShapeAnchor
from .impl.artillery_flash import ArtilleryFlash
from .impl.bare_card_painter import BareCardPainter
from .impl.cell_grid import CellGrid
from .impl.night_grade import NightGrade
from .impl.sonar_rings import SonarRings
from .impl.card_styles import LabelCardStyle, PanelCardStyle
from .impl.cards import InfoCard, QuestionCard, TwoLayerCard
from .impl.dateline import Dateline
from .impl.column_canvas import ColumnCanvas
from .impl.column_card_painter import ColumnCardPainter
from .impl.document_highlight import DocumentHighlight
from .impl.editorial_card_painter import EditorialCardPainter
from .impl.editorial_title import EditorialTitle
from .impl.end_card import EndCard
from .impl.mini_map import MiniMap
from .impl.object_caption import ObjectCaption
from .impl.detail_grid import DetailGrid
from .impl.footage_layer import FootageLayer
from .impl.image_layer import ImageLayer
from .impl.label_card_painter import LabelCardPainter
from .impl.loupe import Loupe
from .impl.map_journey import MapJourney
from .impl.map_plate import MapPlate
from .impl.map_styles import DarkMapStyle, GlassMapStyle, PaperMapStyle, VellumMapStyle
from .impl.chart_tone import ChartTone
from .contracts.picture_tone import PictureTone
from .impl.micro_push import MicroPush
from .impl.panel_card_painter import PanelCardPainter
from .impl.pan_tilt_reveal import PanTiltReveal
from .impl.parallax_layer import DriftParallaxPolicy, ParallaxLayer
from .impl.ridge_snapper import RidgeSnapper
from .impl.ruler_timeline import RulerTimeline
from .impl.scale_bracket import ScaleBracket
from .impl.source_line_layer import SourceLineLayer
from .impl.source_tag import SOURCE_CATEGORIES, SourceTag
from .impl.subtitle_layer import SubtitleLayer
from .impl.split_compare import SplitCompare
from .impl.spotlight import Spotlight
from .impl.text_animators import AnimatedTextLayer, DefaultTextAnimator
from .impl.text_layer import TextLayer
from .impl.timeline import Timeline
from .impl.track_animation import TrackAnimation
from .impl.transitions import SoftOpen, Wipe
from .impl.cinematic_depth import DepthPlate, as_depth_plate, as_plate_spec, depth_plate_spec, plate_shift_bounds, plate_shift_px
from .impl.cinematic_fullbleed import CinematicFullbleed, CinematicTypography, effective_grain, zoom_cap

__all__ = ["DepthLayer", "BendField", "MeshWarp", "PinField", "WarpField", "WarpLayer", "WarpPin", "WaveField", "FreezeRemap", "PointRemap", "ReverseRemap", "SpeedRemap", "TimeMapPoint", "TimeRemapper", "ParticleField", "ParticlePreset", "ParticlePresetBook", "StandardParticlePresets", "preset_from", "ChromaticOffset", "EffectLayer", "EffectSpec", "FilmGrain", "Glow", "LightEffect", "LightEffectCatalogue", "LightSweep", "StandardLightEffects", "Vignette", "KeyedTrim", "PathTrimmer", "StaticTrim", "TrimPath", "TrimRange", "TrimSchedule", "WriteOnTrim", "AnchoredShapeLayer", "AnimatedTextLayer", "ArtilleryFlash", "BareCardPainter", "CameraShapeAnchor", "CellGrid", "DefaultTextAnimator", "DriftParallaxPolicy", "NightGrade", "ParallaxLayer", "ParallaxPolicy", "ShapeAnchor", "SonarRings", "TextAnimator", "CARD_STYLES", "ColumnCanvas", "ColumnCardPainter", "ChartTone", "GlassMapStyle", "PictureTone", "CardLine", "CardPainter", "CardStyle", "DarkMapStyle", "Dateline", "DetailGrid", "DocumentHighlight", "EditorialCardPainter", "EditorialTitle", "EndCard", "FootageLayer", "GridCell", "HighlightMark", "ImageLayer", "InfoCard", "LabelCardPainter", "LabelCardStyle", "Loupe", "MARK_KINDS", "MapJourney", "MapPlate", "MapStyle", "MicroPush", "MiniMap", "Motion", "ObjectCaption", "Overlay", "PanTiltReveal", "PanelCardPainter", "PanelCardStyle", "PaperMapStyle", "QuestionCard", "RidgeSnapper", "RulerTimeline", "ScaleBracket", "SoftOpen",
           "CinematicFullbleed", "CinematicTypography", "DepthPlate", "as_depth_plate", "as_plate_spec", "depth_plate_spec", "plate_shift_bounds", "plate_shift_px", "effective_grain", "zoom_cap", "SOURCE_CATEGORIES", "SourceLineLayer", "SourceTag", "SplitCompare", "SubtitleLayer", "Spotlight", "TextLayer", "TRACK_KINDS", "Timeline", "Track", "TrackAnimation", "TrackSnapper", "TwoLayerCard", "VellumMapStyle", "Wipe"]
