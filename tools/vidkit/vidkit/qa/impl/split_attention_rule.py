"""VK-161: Split-Attention Guard for comic FX vs speech phrases and deadpan silence (`CH-6`, `A38`, `R-44`)."""
from __future__ import annotations

from vidkit.comic import ComicMotionTag
from vidkit.scene import Scene

from ..contracts.checks import LintRule
from ..models.finding import Finding
from .timeline import items

__all__ = ["SplitAttentionRule"]


def _overlap(a0: float, a1: float, b0: float, b1: float) -> float | None:
    s0, s1 = max(a0, b0), min(a1, b1)
    return s0 if s0 < s1 else None


class SplitAttentionRule(LintRule):
    """Flags disruptive comic FX overlapping target speech phrases and short/interrupted deadpan holds.

    >>> SplitAttentionRule().code
    'LINT-COMIC-SPLIT-ATTENTION'
    """

    @property
    def code(self) -> str:
        return "LINT-COMIC-SPLIT-ATTENTION"

    def check(self, scene: Scene) -> list[Finding]:
        tagged: list[tuple[object, ComicMotionTag]] = []
        for it in items(scene):
            if hasattr(it.layer, "comic_tag"):
                tagged.append((it, it.layer.comic_tag()))

        speech_windows = [
            (it, tag.target_phrase_span.start + it.origin, tag.target_phrase_span.end + it.origin)
            for it, tag in tagged
            if tag.role == "comic_speech" and tag.target_phrase_span is not None
        ]
        findings: list[Finding] = []
        for it, tag in tagged:
            if tag.role == "comic_fx" and tag.disruptive:
                for _sp_it, sp_s, sp_e in speech_windows:
                    ov = _overlap(it.start, it.end, sp_s, sp_e)
                    if ov is not None:
                        findings.append(Finding(code=self.code, message="disruptive comic_fx overlaps target phrase",
                                                scene=it.scene, second=ov, severity="error",
                                                fix="move disruptive FX at least 0.3s outside target_phrase_span"))
            elif tag.role == "deadpan_hold":
                dur = it.end - it.start
                if tag.min_silence_seconds > 0 and dur + 1e-6 < tag.min_silence_seconds:
                    findings.append(Finding(code=self.code, message=f"deadpan_hold ({dur:.2f}s) shorter than {tag.min_silence_seconds:.2f}s",
                                            scene=it.scene, second=it.start, severity="warning",
                                            fix="extend deadpan_hold span to preserve silence beat (CH-6)"))
                for other_it, otag in tagged:
                    if other_it is not it and (otag.role == "comic_speech" or (otag.role == "comic_fx" and otag.disruptive)):
                        ov = _overlap(it.start, it.end, other_it.start, other_it.end)
                        if ov is not None:
                            findings.append(Finding(code=self.code, message="speech or disruptive FX interrupts deadpan_hold",
                                                    scene=it.scene, second=ov, severity="warning",
                                                    fix="keep deadpan_hold silent and free of disruptive overlays"))
        return findings
