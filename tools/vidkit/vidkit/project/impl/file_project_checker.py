"""Checks a video project against the files."""
from __future__ import annotations

import os
from dataclasses import replace
from pathlib import Path

from vidkit.assets import AssetRegister
from vidkit.core import VidkitError
from vidkit.qa import Finding

from ..contracts.delivery import DeliveryPolicy
from .composition_delivery_policy import CompositionDeliveryPolicy
from .timeline_assets import timeline_files
from ..contracts.video_projects import ProjectChecker
from ..models.video_project import VideoProject

__all__ = ["FileProjectChecker"]


class FileProjectChecker(ProjectChecker):
    """Each input must exist; the asset register of the script is read and checked against the folder of the script (VK-20). The register is injected, so a
    niche that words its register differently passes its own.

    >>> FileProjectChecker(None).check.__name__
    'check'
    """

    def __init__(self, register: AssetRegister, policy: DeliveryPolicy | None = None) -> None:
        self._register, self._policy = register, policy or CompositionDeliveryPolicy()

    def check(self, project: VideoProject) -> list[Finding]:
        found = []
        wanted = (("script", project.script, True), ("voice", project.voice, True), ("subtitles", project.subtitles, True), ("images", project.images, False),
                  ("sounds", project.sounds, False), ("legacy_segments", project.legacy_segments, True), ("music", project.music, True), ("scenes", project.scenes, True), ("register", project.register, True))
        if project.timeline:     # the voice and the subtitles are made by the build; what the timeline points to must be there (VK-168)
            wanted = (("timeline", project.script, True), ("images", project.images, False), ("sounds", project.sounds, False), ("music", project.music, True), ("register", project.register, True),
                      *((name, path, True) for name, path in timeline_files(project).items()))
        for name, path, is_file in wanted:
            if path is not None and not (path.is_file() if is_file else path.is_dir()):
                found.append(Finding("PROJECT-INPUT", f"input `{name}` does not exist: {path}", project.name, None, file=str(path)))
        found.extend(self._delivery(project))
        holder = project.register or project.script
        if holder.is_file():
            found.extend(self._assets(project, holder))
        return found

    def _delivery(self, project: VideoProject) -> list[Finding]:
        try:
            self._policy.plan(project)
        except VidkitError as e:
            return [Finding("PROJECT-DELIVERY", str(e), project.name, None, file=str(project.folder / "project.json"))]
        return []

    def _assets(self, project: VideoProject, holder) -> list[Finding]:
        try:
            records = self._register.read(holder)
        except VidkitError as e:
            return [Finding("PROJECT-ASSET", str(e), project.name, None, file=str(holder))]
        root = self._video_folder(project, holder)
        return [Finding("PROJECT-ASSET", f"{i.id}: {i.message}", project.name, None, file=i.file) for i in self._register.check(self._rebased(records, holder.parent, root), root)]

    @staticmethod
    def _rebased(records: list, written_from: Path, root: Path) -> list:
        """The records with their file paths written from `root` instead of from the folder of the register file (the paths are written against the script).

        >>> FileProjectChecker._rebased([], Path("a"), Path("."))
        []
        """
        if written_from.resolve() == root.resolve():
            return records
        return [replace(r, files=tuple(os.path.relpath((written_from / f).resolve(), root.resolve()).replace(os.sep, "/") for f in r.files)) for r in records]

    @staticmethod
    def _video_folder(project: VideoProject, holder) -> Path:
        """The folder the register's files must stay inside: the folder of the register file, or, when it sits in the project folder `produce/VP-nnn/`, the video folder two levels up (VK-20).

        >>> from pathlib import Path
        >>> FileProjectChecker._video_folder.__name__
        '_video_folder'
        """
        return holder.parent.parent.parent if holder.parent.resolve() == project.folder.resolve() else holder.parent
