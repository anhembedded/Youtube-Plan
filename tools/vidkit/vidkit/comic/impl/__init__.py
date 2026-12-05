"""Implementations package for `vidkit.comic`."""
from .comic_sfx_text import ComicSfxTextLayer
from .diagonal_split import DiagonalSplitLayer
from .extracted_bubble_overlay import ExtractedBubbleOverlayLayer
from .inset_panel import InsetPanelLayer
from .manpu_overlay import ManpuOverlayLayer
from .master_frame_motion import MasterFrameMotionLayer
from .opencv_decomposer import OpenCvLayerDecomposer
from .panel_breaking import PanelBreakingLayer
from .pillow_decomposer import PillowLayerDecomposer
from .polygon_panel import PolygonPanelLayout
from .manga_fx import (
    DirectionalSpeedLinesLayer,
    ImpactBurstLayer,
    RadialFocusLinesLayer,
    VerticalGloomLinesLayer,
)
from .signature_fx import ColorShiftLayer, DeadpanHoldLayer, ImpactFrameLayer, SpeedLinesLayer
from .vector_speech_bubble import VectorSpeechBubbleLayer

__all__ = [
    "ColorShiftLayer",
    "ComicSfxTextLayer",
    "DeadpanHoldLayer",
    "DiagonalSplitLayer",
    "DirectionalSpeedLinesLayer",
    "ExtractedBubbleOverlayLayer",
    "ImpactBurstLayer",
    "ImpactFrameLayer",
    "InsetPanelLayer",
    "ManpuOverlayLayer",
    "MasterFrameMotionLayer",
    "OpenCvLayerDecomposer",
    "PanelBreakingLayer",
    "PillowLayerDecomposer",
    "PolygonPanelLayout",
    "RadialFocusLinesLayer",
    "SpeedLinesLayer",
    "VectorSpeechBubbleLayer",
    "VerticalGloomLinesLayer",
]
