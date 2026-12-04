"""Value types for the intent module."""
from __future__ import annotations

from dataclasses import dataclass

__all__ = [
    "ExpandedEntry", "ExpansionResult", "IntentPack", "IntentScene",
    "PictureMeta", "ShotIntent", "VideoRegistry",
]


@dataclass(frozen=True)
class PictureMeta:
    """Picture dimensions and named subject boxes in source pixels.

    >>> PictureMeta("VA-01", (1920, 1080), (("hero", (100, 100, 500, 600)),)).picture_id
    'VA-01'
    """

    picture_id: str
    size: tuple[int, int]
    subjects: tuple[tuple[str, tuple[int, int, int, int]], ...] = ()


@dataclass(frozen=True)
class IntentPack:
    """Niche-level defaults for intent expansion (no channel constants in core).

    >>> IntentPack("AMN-13").aspect
    (16, 9)
    """

    name: str
    aspect: tuple[int, int] = (16, 9)
    card: tuple[tuple[str, object], ...] = ()
    credit: tuple[tuple[str, object], ...] = ()
    map_defaults: tuple[tuple[str, object], ...] = ()
    clip_defaults: tuple[tuple[str, object], ...] = ()
    picture_defaults: tuple[tuple[str, object], ...] = ()
    over_defaults: tuple[tuple[str, object], ...] = ()
    moods: tuple[tuple[str, tuple[tuple[str, object], ...]], ...] = ()
    moves: tuple[tuple[str, tuple[tuple[str, object], ...]], ...] = ()


@dataclass(frozen=True)
class VideoRegistry:
    """Per-video shared lookups: places, credits, pictures, and region styles.

    >>> VideoRegistry().places
    ()
    """

    places: tuple[tuple[str, tuple[float, float]], ...] = ()
    credits: tuple[tuple[str, tuple[tuple[str, object], ...]], ...] = ()
    pictures: tuple[PictureMeta, ...] = ()
    region_datasets: tuple[str, ...] = ()
    region_styles: tuple[tuple[str, tuple[tuple[str, object], ...]], ...] = ()


@dataclass(frozen=True)
class ShotIntent:
    """One narrative shot in a scene expressed by intent.

    >>> ShotIntent(until="end").until
    'end'
    """

    until: object
    picture: tuple[tuple[str, object], ...] | None = None
    over: str | list[dict] | None = None
    mood: str | None = None
    clip: tuple[tuple[str, object], ...] | None = None
    map_data: tuple[tuple[str, object], ...] | None = None
    card: tuple[str, ...] | dict | None = None
    credit: str | dict | None = None
    transition: str | None = None
    comic: tuple[dict, ...] | None = None


@dataclass(frozen=True)
class IntentScene:
    """A scene written as a sequence of shots.

    >>> IntentScene("SC-1", (ShotIntent("end"),)).name
    'SC-1'
    """

    name: str
    shots: tuple[ShotIntent, ...]
    raw: tuple[tuple[str, object], ...] = ()


@dataclass(frozen=True)
class ExpandedEntry:
    """Trace record of one low-level layer produced by intent expansion.

    >>> ExpandedEntry(0, "FX-02", "shot+pack", "picture VA-01").fx
    'FX-02'
    """

    layer_index: int
    fx: str
    source_kind: str
    detail: str


@dataclass(frozen=True)
class ExpansionResult:
    """Low-level scene dictionary items paired with the expansion report.

    >>> ExpansionResult((("name", "SC-1"),), ()).report
    ()
    """

    scene_items: tuple[tuple[str, object], ...]
    report: tuple[ExpandedEntry, ...]
