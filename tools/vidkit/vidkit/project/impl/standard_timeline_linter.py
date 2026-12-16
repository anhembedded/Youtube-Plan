"""Lints the timeline of a built video with the BP-08 rules of its niche (VK-178)."""
from __future__ import annotations

from collections.abc import Callable

from vidkit.assets import AssetRegister
from vidkit.qa import Finding, RuleSetTimelineRules

from ..contracts.timeline_lint import TimelineLinter, TimelineViewBuilder
from ..models.niche_pack import NichePack
from ..models.video_build import BuiltVideo
from ..models.video_project import VideoProject
from .register_origin_resolver import RegisterOriginResolver
from .timeline_lint_rules import timeline_rules

__all__ = ["StandardTimelineLinter"]


class StandardTimelineLinter(TimelineLinter):
    """Reads the plan the build kept (`BuiltVideo.plan`), so the timeline is not analysed twice. `register_of` makes the reader of the asset register for a pack (its marks of a dropped row).

    >>> StandardTimelineLinter.findings.__name__
    'findings'
    """

    def __init__(self, views: TimelineViewBuilder, register_of: Callable[[NichePack], AssetRegister]) -> None:
        self._views, self._register_of = views, register_of

    def findings(self, built: BuiltVideo, project: VideoProject, pack: NichePack) -> list[Finding]:
        lint, plan = getattr(pack, "lint", None), getattr(built, "plan", None)      # a build wired with a test pack or a bare build has neither
        rules = timeline_rules(lint) if lint is not None else ()
        if not rules or plan is None:
            return []
        spec, placed, sizes = plan
        sources = {r.id: r.source for r in self._register_of(pack).read(project.register)} if project.register else {}
        view = self._views.build(spec, placed, sizes, (project.width, project.height), str(project.script), RegisterOriginResolver(sources))
        return RuleSetTimelineRules(rules).run(view)
