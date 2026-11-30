"""Finds the delivery plan and subtitle file of a reviewed video from its project (VK-105)."""
from __future__ import annotations

from dataclasses import replace
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.delivery import DeliveryPolicy
from ..contracts.review import ReviewTargetResolver
from ..models.options import ReviewOptions
from .composition_delivery_policy import CompositionDeliveryPolicy
from .json_project_loader import JsonProjectLoader
from .repo_root import find_repo_root

__all__ = ["ProjectReviewTargetResolver"]


class ProjectReviewTargetResolver(ReviewTargetResolver):
    """The suffix of the build is what follows the project's name in the file's name: nothing, `_preview` or `_draft`; a scene clip is not reviewed.

    >>> ProjectReviewTargetResolver().resolve(ReviewOptions(Path("v.mkv"))).plan is None
    True
    """
    SUFFIXES = ("", "_preview", "_draft")

    def __init__(self, policy: DeliveryPolicy | None = None) -> None:
        self._policy = policy or CompositionDeliveryPolicy()

    def resolve(self, options: ReviewOptions) -> ReviewOptions:
        if options.project is None:
            return options
        repo = options.repo or find_repo_root(options.project)
        project = JsonProjectLoader(repo).load(options.project)
        stem = Path(options.video).stem
        suffix = stem[len(project.name):] if stem.startswith(project.name) else None
        if suffix not in self.SUFFIXES:
            raise VidkitError(f"{Path(options.video).name} is not a build of the project {project.name}", file=str(options.video),
                              fix="give the full, preview or draft build; scene clips are not reviewed")
        plan = self._policy.plan(project)
        srt = options.srt
        if srt is None and plan.speech:
            made = project.output / self._policy.srt_name(project.name, suffix, plan)
            srt = made if made.is_file() else None               # an older build has none: DL-3 then asks for a person
        return replace(options, plan=plan, srt=srt if plan.speech else None)
