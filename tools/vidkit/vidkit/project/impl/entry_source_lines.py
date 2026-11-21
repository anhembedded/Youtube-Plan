"""The source lines of one scene entry: one line, placed where the entry says, or one line per column for a picture pair."""
from __future__ import annotations

from vidkit.core import VidkitError
from vidkit.fx import SourceLineLayer
from vidkit.scene import Layer

from ..models.video_build import SceneScope

__all__ = ["entry_source", "entry_source_lines"]

COLUMNS = ("left", "right")
JOINER = " | "


def entry_source(entry, scope: SceneScope) -> str:
    """The source text of an entry: its `source`, or its two `sources` joined by " | " (what the effect names as its source and the lint compares with the lines)."""
    sources = getattr(entry, "extra", {}).get("sources")
    if sources is None:
        return entry.source or ""
    if not isinstance(sources, (list, tuple)) or len(sources) != 2 or not all(isinstance(x, str) and x.strip() for x in sources):
        raise VidkitError(f"the {entry.fx} entry has `sources` {sources!r}", scene=scope.name, fix='write two texts, the left picture\'s source and the right one\'s: "sources": ["A", "B"]')
    return JOINER.join(x.strip() for x in sources)


def entry_source_lines(entry, layer: Layer, scope: SceneScope) -> list[Layer]:
    """The source line layers for `entry`, covering the span of its `layer`. With `sources` each text sits centred in its own column (left, right); otherwise the entry's `source` is one line, at the entry's
    `source_y` (a share of the frame height) and in its `source_column` when it gives them."""
    extra = getattr(entry, "extra", {})
    y = extra.get("source_y")
    if extra.get("sources") is not None:
        return [SourceLineLayer(text, layer.span, scope.source_size, y, column) for text, column in zip(entry_source(entry, scope).split(JOINER), COLUMNS)]
    return [SourceLineLayer(entry.source, layer.span, scope.source_size, y, extra.get("source_column"))] if entry.source else []
