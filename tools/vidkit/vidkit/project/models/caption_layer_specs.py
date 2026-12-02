"""Typed layer spec models of the museum-look text effects: source tag, dateline, end card, object caption and mini map (FX-19 to FX-23)."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from .scene_model import BaseLayerSpec

__all__ = ["DatelineLayerSpec", "EndCardLayerSpec", "MiniMapLayerSpec", "ObjectCaptionLayerSpec", "SourceTagLayerSpec"]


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
    edge: float = 0.3
    panel: bool = True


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
    align: str | None = None
