"""Reads, measures, places and checks the timeline of a project (VK-165, VK-168)."""
from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path

from vidkit.assets import AssetRegister
from vidkit.core import VidkitError
from vidkit.qa import MediaProbe
from vidkit.timeline import EditChecker, EditDefaults, EditIssue, EditParser, EditResolver, EditTimeline, KeyCatalogue, PlacedClip, TimelineError

from ..contracts.picture_sizer import PictureSizer
from ..contracts.timeline_analyst import TimelineAnalyst
from ..models.video_project import VideoProject
from .timeline_assets import registered_files, sound_file, unregistered
from .timeline_scene_data import relative_to

__all__ = ["StandardTimelineAnalyst"]


class StandardTimelineAnalyst(TimelineAnalyst):
    """Every step is a collaborator given in the constructor; the checker is made for the frame size of the project.

    >>> StandardTimelineAnalyst.analyse.__name__
    'analyse'
    """

    def __init__(self, sizer: PictureSizer, probe: MediaProbe, register: AssetRegister, parser: EditParser, resolver: EditResolver, keys: KeyCatalogue,
                 defaults: EditDefaults, checker_of: Callable[[tuple[int, int]], EditChecker]) -> None:
        self._sizer, self._probe, self._register, self._parser, self._resolver = sizer, probe, register, parser, resolver
        self._keys, self._defaults, self._checker_of = keys, defaults, checker_of

    def analyse(self, project: VideoProject) -> tuple[EditTimeline, dict[str, float], dict[str, tuple[int, int]], tuple[PlacedClip, ...], tuple[EditIssue, ...]]:
        file = project.script
        spec = self._parse(file)
        self._check_register(spec, project, file)
        lengths = self._lengths(spec, project, file)
        files = {p.id: relative_to(project.images, p.file, file.parent) for p in spec.pictures}
        sizes = self._sizer.sizes(files, {p.id: dict(p.tone) for p in spec.pictures if p.tone is not None}, project, str(file))
        try:
            placed = self._resolver.resolve(spec, lengths)
        except TimelineError as e:
            return spec, lengths, sizes, (), (EditIssue.of(e),)
        return spec, lengths, sizes, placed, self._checker_of((project.width, project.height)).check(spec, placed, lengths, sizes, self._defaults)

    def _parse(self, file: Path) -> EditTimeline:
        if not file.is_file():
            raise VidkitError("the project has no timeline file", file=str(file), fix="create timeline.json or correct `inputs.timeline` in project.json")
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise VidkitError(f"the timeline file is not valid JSON: {e.msg} at line {e.lineno}", file=str(file), fix="fix the syntax of timeline.json") from e
        try:
            return self._parser.parse(data, str(file), self._keys)
        except TimelineError as e:
            raise VidkitError(f"{e.code or 'TL-00'}: {e.plain}", file=str(file), pointer=e.pointer, fix=e.fix) from e

    def _lengths(self, spec: EditTimeline, project: VideoProject, file: Path) -> dict[str, float]:
        """Seconds of the file of every clip that has one (a voice line, an effect, a bed), by clip id."""
        out = {}
        for c in spec.clips():
            if not (c.audio or c.sound):
                continue
            path = file.parent / c.audio if c.audio else sound_file(c.sound, project, file.parent)
            if path is None or not path.is_file():
                raise VidkitError(f"the file of clip {c.id} does not exist: {path or c.sound}", file=str(file), pointer=c.pointer or None,
                                  fix="record the file, or correct `audio` or `sound` of the clip (an effect or bed is found by its id in the sound or music folder)")
            out[c.id] = self._probe.facts(path).duration
        return out

    def _check_register(self, spec: EditTimeline, project: VideoProject, file: Path) -> None:
        if project.register is None:
            raise VidkitError("a timeline project needs an asset register", file=str(project.folder / "project.json"), fix="write `inputs.register` in project.json (VK-168)")
        known, ids = registered_files(self._register.read(project.register), project.register.parent)
        missing = unregistered(spec, file.parent, known, ids)
        if missing:
            raise VidkitError(f"{len(missing)} file(s) of the timeline are not in the asset register: {', '.join(missing[:5])}", file=str(project.register),
                              fix="add a row for each with its source and licence (VK-20); only a shared `SFX-nn` effect needs no row")
