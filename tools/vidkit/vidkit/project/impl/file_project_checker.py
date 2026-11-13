"""Checks a video project against the files."""
from __future__ import annotations

from vidkit.assets import AssetRegister
from vidkit.core import VidkitError
from vidkit.qa import Finding

from ..contracts.video_projects import ProjectChecker
from ..models.video_project import VideoProject

__all__ = ["FileProjectChecker"]


class FileProjectChecker(ProjectChecker):
    """Each input must exist; the asset register of the script is read and checked against the folder of the script (VK-20). The register is injected, so a
    niche that words its register differently passes its own.

    >>> FileProjectChecker(None).check.__name__
    'check'
    """

    def __init__(self, register: AssetRegister) -> None:
        self._register = register

    def check(self, project: VideoProject) -> list[Finding]:
        found = []
        wanted = (("script", project.script, True), ("voice", project.voice, True), ("subtitles", project.subtitles, True), ("images", project.images, False),
                  ("sounds", project.sounds, False), ("legacy_segments", project.legacy_segments, True), ("music", project.music, True), ("scenes", project.scenes, True), ("register", project.register, True))
        for name, path, is_file in wanted:
            if path is not None and not (path.is_file() if is_file else path.is_dir()):
                found.append(Finding("PROJECT-INPUT", f"input `{name}` does not exist: {path}", project.name, None, file=str(path)))
        holder = project.register or project.script
        if holder.is_file():
            found.extend(self._assets(project, holder))
        return found

    def _assets(self, project: VideoProject, holder) -> list[Finding]:
        try:
            records = self._register.read(holder)
        except VidkitError as e:
            return [Finding("PROJECT-ASSET", str(e), project.name, None, file=str(holder))]
        return [Finding("PROJECT-ASSET", f"{i.id}: {i.message}", project.name, None, file=i.file) for i in self._register.check(records, holder.parent)]
