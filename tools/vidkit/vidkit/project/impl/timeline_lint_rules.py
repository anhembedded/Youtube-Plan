"""The BP-08 rules a niche switched on (VK-178)."""
from __future__ import annotations

from vidkit.qa import BedRangeRule, CameraMixRule, DoubleCropRule, JoinMixRule, OriginDwellRule, OverlayMotionRule, TimelineRule

from ..models.niche_pack import LintSettings

__all__ = ["timeline_rules"]


def timeline_rules(lint: LintSettings) -> tuple[TimelineRule, ...]:
    """One rule for each BP-08 limit the pack writes, all at the severity `lint.bp08_level`; a limit left out switches its rule off (D-076).

    >>> timeline_rules(LintSettings())
    ()
    >>> [r.code for r in timeline_rules(LintSettings(dwell_seconds=7.0, join_mix=True))]
    ['LINT-DWELL', 'LINT-JOIN-MIX']
    """
    level, rules = lint.bp08_level, []
    if lint.dwell_seconds is not None:
        rules.append(OriginDwellRule(lint.dwell_seconds, lint.dwell_portrait_only, level))
    if lint.crop_zoom_warn is not None and lint.crop_zoom_error is not None:
        rules.append(DoubleCropRule(lint.crop_loss_min, lint.crop_zoom_warn, lint.crop_zoom_error, level))
    if lint.overlay_static:
        rules.append(OverlayMotionRule("error"))
    if lint.zoom_in_share is not None:
        rules.append(CameraMixRule(lint.zoom_in_share, level))
    if lint.join_mix:
        rules.append(JoinMixRule(level))
    if lint.bed_db_range is not None:
        rules.append(BedRangeRule(lint.bed_db_range[0], lint.bed_db_range[1], level))
    return tuple(rules)
