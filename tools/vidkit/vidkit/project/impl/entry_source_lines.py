"""The source lines of one scene entry: one line, placed where the entry says, or one line per column for a picture pair."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import SourceLineLayer
from vidkit.scene import Layer

from ..models.video_build import SceneScope
from ..models.scene_model import BaseLayerSpec

__all__ = ["entry_source", "entry_source_lines", "paired_sources"]

COLUMNS = ("left", "right")
JOINER = " | "


def paired_sources(entry: BaseLayerSpec, scope: SceneScope) -> tuple[str, ...]:
    """The two validated credits of a pair, preserving any punctuation inside a credit."""
    sources = entry.extra.get("sources")
    if sources is None:
        return ()
    if not isinstance(sources, (list, tuple)) or len(sources) != 2 or not all(isinstance(x, str) and x.strip() for x in sources):
        raise VidkitError(f"the {entry.fx} entry has `sources` {sources!r}", scene=scope.name, fix='write two texts, the left picture\'s source and the right one\'s: "sources": ["A", "B"]')
    return tuple(x.strip() for x in sources)


def entry_source(entry: BaseLayerSpec, scope: SceneScope) -> str:
    """The source text of an entry, with paired credits joined for display."""
    return JOINER.join(paired_sources(entry, scope)) or entry.source or ""


def entry_source_lines(entry, layer: Layer, scope: SceneScope) -> list[Layer]:
    """The source line layers for `entry`, covering the span of its `layer`. With `sources` each text sits centred in its own column (left, right); otherwise the entry's `source` is one line, at the entry's
    `source_y` (a share of the frame height) and in its `source_column` when it gives them."""
    extra = getattr(entry, "extra", {})
    y = extra.get("source_y")
    sources = paired_sources(entry, scope)
    if sources:
        return [SourceLineLayer(text, layer.span, scope.source_size, y, column) for text, column in zip(sources, COLUMNS)]
    if entry.source and entry.source.lower() not in ("backdrop", "none", "background"):
        return [SourceLineLayer(entry.source, layer.span, scope.source_size, y, extra.get("source_column"))]
    return []
