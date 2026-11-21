"""VK-84: AI generated illustrations must carry explicit non-archival disclosure tags."""
from __future__ import annotations

from vidkit.scene import LayerKind, Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["AiDisclosureRule"]

VALID_KEYWORDS = ("illustrative", "not archival", "minh họa", "không phải ảnh", "không phải hình")


class AiDisclosureRule(LintRule):
    """Enforces that AI illustrations carry an FX-19 disclosure tag indicating illustrative nature.

    >>> AiDisclosureRule().code
    'LINT-AI-DISCLOSURE'
    """

    @property
    def code(self) -> str:
        return "LINT-AI-DISCLOSURE"

    def check(self, scene: Scene) -> list[Finding]:
        every = items(scene)
        found = []
        for item in every:
            if item.layer.kind != LayerKind.IMAGE:
                continue
            pic = getattr(item.layer, "picture", None)
            path = getattr(pic, "path", "") if pic is not None else ""
            if not path and hasattr(item.layer, "source"):
                path = item.layer.source
            path_lower = path.lower()
            if not ("_ai-" in path_lower or "ai-" in path_lower or "_ai_" in path_lower or "-ai-" in path_lower):
                continue
            tags = [
                o for o in every
                if o.scene == item.scene
                and getattr(o.layer, "fx_id", None) == "FX-19"
                and o.start < item.end and o.end > item.start
            ]
            if not tags:
                found.append(Finding(
                    self.code,
                    f"AI illustration {path!r} has no active FX-19 disclosure tag",
                    item.scene,
                    item.start
                ))
            else:
                has_valid = any(any(kw in t.layer.text.lower() for kw in VALID_KEYWORDS) for t in tags)
                if not has_valid:
                    found.append(Finding(
                        self.code,
                        f"AI illustration {path!r} disclosure tag must state 'illustrative' or 'not archival', got {tags[0].layer.text!r}",
                        item.scene,
                        item.start
                    ))
        return found
