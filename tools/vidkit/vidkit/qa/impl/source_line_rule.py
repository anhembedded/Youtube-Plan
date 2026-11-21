"""VK-16: a picture carries a source line on the screen (a switchable rule, D-076)."""
from __future__ import annotations

from vidkit.scene import LayerKind, Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["SourceLineRule"]


class SourceLineRule(LintRule):
    """Each image layer needs a non-empty `source` and a `source_line` layer of the same scene with the same text that covers the image's whole span.
    Works on the layers of a sequence too (through `placed_layers`).

    >>> SourceLineRule().code
    'LINT-SOURCE-LINE'
    """

    @staticmethod
    def _covered(item, every) -> bool:
        """True when a source line of the scene covers the image's span with the image's source, or, for a picture pair whose source reads "A | B", with each of its parts (one line per picture)."""
        def line(text: str, column: tuple[float, float] | None = None) -> bool:
            return any(o.layer.kind == LayerKind.SOURCE_LINE and o.scene == item.scene and o.layer.text == text
                       and (column is None or o.layer.source_column == column) and o.start <= item.start and o.end >= item.end for o in every)
        source = item.layer.source
        if item.layer.source_parts:
            return all(line(part, column) for part, column in zip(item.layer.source_parts, ((0.0, 0.5), (0.5, 1.0))))
        return line(source) or (" | " in source and all(line(part) for part in source.split(" | ")))

    @property
    def code(self) -> str:
        return "LINT-SOURCE-LINE"

    def check(self, scene: Scene) -> list[Finding]:
        every, found = items(scene), []
        for item in every:
            if item.layer.kind != LayerKind.IMAGE:
                continue
            if item.layer.source.lower() in ("backdrop", "none", "background", "natural earth"):
                continue
            tags = [o for o in every if o.scene == item.scene and getattr(o.layer, "fx_id", None) == "FX-19"
                    and o.start < item.end and o.end > item.start]
            if tags:
                continue
            if not item.layer.source.strip():
                found.append(Finding(self.code, "image layer has an empty source", item.scene, item.start))
            elif not self._covered(item, every):
                found.append(Finding(self.code, f"image source {item.layer.source!r} has no source line covering its span", item.scene, item.start))
        return found
