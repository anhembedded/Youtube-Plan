"""Additional typed layer spec models for war documentary effects (FX-24, FX-25, EPIC-018)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .scene_model import BaseLayerSpec

__all__ = ["ArtilleryFlashLayerSpec", "DocumentHighlightLayerSpec"]


@dataclass(frozen=True)
class DocumentHighlightLayerSpec(BaseLayerSpec):
    """FX-24: timed underline, highlight, and box annotations on documents."""
    camera: str = ""
    marks: tuple[dict[str, Any], ...] = ()
    dim: float = 0.0
    edge: float = 0.3


@dataclass(frozen=True)
class ArtilleryFlashLayerSpec(BaseLayerSpec):
    """FX-25: timed muzzle/horizon flash bursts for night artillery scenes."""
    bursts: tuple[Any, ...] = ()
    peak: float = 0.55
    decay: float = 0.45
    center: tuple[float, float] = (0.5, 0.45)
    colour: tuple[int, int, int] | None = None
    edge: float = 0.1
