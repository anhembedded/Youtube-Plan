"""VK-82: pictures must match composition aspect ratio to prevent unintended pillarboxing."""
from __future__ import annotations

from vidkit.scene import LayerKind, Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["AspectRatioRule"]


class AspectRatioRule(LintRule):
    """Reports portrait images used as base image layers in landscape compositions (e.g. 16:9).

    >>> AspectRatioRule().code
    'LINT-ASPECT'
    """

    @property
    def code(self) -> str:
        return "LINT-ASPECT"

    def check(self, scene: Scene) -> list[Finding]:
        comp = scene.composition
        if comp.width <= comp.height:
            return []
        found = []
        for item in items(scene):
            if item.layer.kind != LayerKind.IMAGE:
                continue
            pic = getattr(item.layer, "picture", None)
            if pic is None or not hasattr(pic, "image"):
                continue
            iw, ih = pic.image.size
            if iw < ih:
                found.append(Finding(
                    self.code,
                    f"portrait image ({iw}x{ih}) in landscape composition ({comp.width}x{comp.height}) causes pillarbox black bars",
                    item.scene,
                    item.start
                ))
        return found
