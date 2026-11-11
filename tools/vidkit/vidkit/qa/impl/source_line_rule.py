"""VK-16: every picture carries an on-screen source line."""
from __future__ import annotations

from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding

__all__ = ["SourceLineRule"]


class SourceLineRule(LintRule):
    """An image layer needs a non-empty `source` and a `source_line` layer with the same text that covers its whole span.

    >>> SourceLineRule().code
    'LINT-SOURCE-LINE'
    """

    @property
    def code(self) -> str:
        return "LINT-SOURCE-LINE"

    def check(self, scene: Scene) -> list[Finding]:
        found: list[Finding] = []
        lines = [layer for layer in scene.layers if layer.kind == "source_line"]
        for layer in scene.layers:
            if layer.kind != "image":
                continue
            start, end = layer.span
            if not layer.source.strip():
                found.append(Finding(self.code, "image layer has an empty source", scene.name, start))
            elif not any(line.text == layer.source and line.span[0] <= start and line.span[1] >= end for line in lines):
                found.append(Finding(self.code, f"image source {layer.source!r} has no source line covering its span", scene.name, start))
        return found
