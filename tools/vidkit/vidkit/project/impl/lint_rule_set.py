"""The lint rules of a scene that a niche switched on (VK-36); moved out of `video_build_cli` to keep that file small (VK-178)."""
from __future__ import annotations

from vidkit.qa import (
    AiDisclosureRule, AspectRatioRule, BandingRule, ContrastRule, FootageFitRule, GlyphRule, LookDriftRule, MapContentRule, MaskSubjectRule, SafeAreaRule, SourceLineRule, SplitAttentionRule,
    StillnessRule, SubjectRule, TextOverlapRule, TrackLostRule, TransitionFloorRule, UnknownLayerRule
)

__all__ = ["lint_rules"]


def lint_rules(pack, ctx, origins=None, motion_texts=()) -> tuple:
    """The lint rules a niche switched on, each with its limit; the check for layers the lint does not know always runs, and so do `LINT-SUBJECT` (it finds nothing unless the scene file has `subjects`)
    and `LINT-GLYPH`. `origins` is `BuiltVideo.origins` (where each layer was written, for the `pointer` of a finding) and `motion_texts` the strings of the `motions` (VK-108).

    >>> lint_rules.__name__
    'lint_rules'
    """
    lint, rules = pack.lint, []
    pointers = {key: origin.ref for key, origin in (origins or {}).items()}
    if lint.source_line:
        rules.append(SourceLineRule())
        rules.append(AiDisclosureRule())
    if lint.still_seconds is not None:
        rules.append(StillnessRule(lint.still_seconds))
    if lint.text_overlap:
        rules.append(TextOverlapRule(ctx))
    if lint.luma_floor is not None:
        rules.append(TransitionFloorRule(lint.luma_floor))
    if getattr(lint, "aspect_ratio", False):
        rules.append(AspectRatioRule())
    if getattr(lint, "map_content", True):
        rules.append(MapContentRule())
    if getattr(lint, "footage_fit", None):
        rules.append(FootageFitRule(lint.footage_fit))
    rules.append(SubjectRule(ctx, pointers))
    rules.append(MaskSubjectRule())
    rules.append(TrackLostRule())
    rules.append(LookDriftRule(getattr(lint, "look_target", None), ctx=ctx))
    if getattr(lint, "safe_area", None):
        rules.append(SafeAreaRule(ctx, lint.safe_area, pointers))
    if getattr(lint, "split_attention", False):
        rules.append(SplitAttentionRule())
    if getattr(lint, "banding", None):
        rules.append(BandingRule(ctx, int(lint.banding)))
    if getattr(lint, "contrast", None):
        rules.append(ContrastRule(ctx, float(lint.contrast["min"]), pointers))
    rules.append(GlyphRule(ctx, motion_texts, pointers))
    return tuple(rules) + (UnknownLayerRule(),)
