"""Tells what to do next with a project, from its files."""
from __future__ import annotations

import json

from vidkit.audio import ScriptVoiceReader
from vidkit.core import VidkitError

from ..contracts.manifest import BuildManifest
from ..contracts.next_steps import NextStepAdvisor
from ..contracts.video_projects import ProjectChecker
from ..models.next_step import NextStep
from ..models.video_project import VideoProject

__all__ = ["FileNextStepAdvisor"]


class FileNextStepAdvisor(NextStepAdvisor):
    """The stages in order: script, scene file, voice (the clips of the scenes joined, or recorded), subtitles, the other inputs and the asset register, the build, and the
    review of the rows of the last build that were not `PASS`. The checker, the manifest and the script reader are injected.

    >>> FileNextStepAdvisor(None, None, None).advise.__name__
    'advise'
    """

    def __init__(self, checker: ProjectChecker, manifests: BuildManifest, reader: ScriptVoiceReader) -> None:
        self._checker, self._manifests, self._reader = checker, manifests, reader

    def advise(self, project: VideoProject) -> NextStep:
        folder = str(project.folder)
        if project.timeline:
            return self._timeline(project, folder)
        if not project.script.is_file():
            return NextStep("script", f"write the script: {project.script}", None)
        scenes = project.scenes or (project.folder / "scenes.json")
        if not scenes.is_file():
            return NextStep("scenes", f"write the scene file {scenes} (copy a finished video's with `video-new --like`; see docs/TUTORIAL.md)", None)
        if not project.voice.is_file():
            return self._voice(project, folder)
        if not project.subtitles.is_file():
            return NextStep("subtitles", "make the subtitles from the voice and the script", f"vidkit video-subtitles {folder}")
        errors = [f for f in self._checker.check(project) if f.severity == "error"]
        if errors:
            return NextStep("inputs", f"{errors[0].message} ({len(errors)} problem(s) in all)", f"vidkit video-check {folder}")
        stale = self._manifests.check(project)
        manifest = project.folder / "build-manifest.json"
        if not manifest.is_file() or any(f.code.startswith("MANIFEST-STALE") for f in stale):
            why = "the video was not built yet" if not manifest.is_file() else stale[0].message
            return NextStep("build", why, f"vidkit video-make {folder}")
        return NextStep("review", self._review(manifest), None)

    def _timeline(self, project: VideoProject, folder: str) -> NextStep:
        """A timeline project: the timeline, then the files it names, then the build (the voice and the captions are made by the build)."""
        if not project.script.is_file():
            return NextStep("timeline", f"write the timeline: {project.script}", None)
        errors = [f for f in self._checker.check(project) if f.severity == "error"]
        if errors:
            return NextStep("inputs", f"{errors[0].message} ({len(errors)} problem(s) in all)", f"vidkit video-check {folder}")
        stale = self._manifests.check(project)
        manifest = project.folder / "build-manifest.json"
        if not manifest.is_file() or any(f.code.startswith("MANIFEST-STALE") for f in stale):
            why = "the video was not built yet" if not manifest.is_file() else stale[0].message
            return NextStep("build", why, f"vidkit video-make {folder}")
        return NextStep("review", self._review(manifest), None)

    def _voice(self, project: VideoProject, folder: str) -> NextStep:
        try:
            names = [name for name, _ in self._reader.read(project.script)]
        except VidkitError as e:
            return NextStep("script", f"the script cannot be read: {e}", f"vidkit video-check {folder}")
        clips = project.voice.parent
        have = [n for n in names if any((clips / f"{n}{s}").is_file() for s in (".mp3", ".wav"))]
        if names and len(have) == len(names):
            return NextStep("voice", f"the {len(names)} scene clips are in {clips}: join them into the voice file, then point `inputs.voice` at it", f"vidkit video-join-voice {folder}")
        missing = [n for n in names if n not in have]
        return NextStep("voice", f"the voice file {project.voice} is missing; put one clip for each scene in {clips} (missing: {', '.join(missing) or 'all'}), named SC-n.mp3, "
                        "or put the whole voice in that file", None)

    @staticmethod
    def _review(manifest) -> str:
        try:
            rows = json.loads(manifest.read_text(encoding="utf-8"))["checks"]["review"]
        except (OSError, ValueError, KeyError, TypeError):
            rows = []
        listen = f"listen to and look at the rows marked REVIEW ({', '.join(map(str, rows))})" if rows else "no check is marked REVIEW"
        return f"the build is up to date; {listen}, then the owner approves the cut"
