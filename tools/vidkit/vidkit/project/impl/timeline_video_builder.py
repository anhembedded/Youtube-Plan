"""Builds a video from `timeline.json`: analyses, compiles, joins the voice, writes the captions, draws the scenes (VK-167, VK-168, D-211)."""
from __future__ import annotations

import dataclasses
import time

from vidkit.audio import SceneSpan, SubtitleWriter
from vidkit.core import Reporter, VidkitError
from vidkit.timeline import EditCompiler, EditDefaults, TimelineError

from ..contracts.audio_planner import AudioPlanner
from ..contracts.caption_planner import CaptionPlanner
from ..contracts.scene_reader import SceneReader
from ..contracts.timeline_analyst import TimelineAnalyst
from ..contracts.video_builder import VideoBuilder
from ..contracts.voice_joiner import VoiceJoiner
from ..models.frame_info import LayerOrigin
from ..models.video_build import BuiltVideo
from ..models.video_project import VideoProject
from .numeric_moment_resolver import NumericMomentResolver
from .project_scene_builder import ProjectSceneBuilder
from .scene_file_guard import guarded
from .timeline_scene_data import scene_data

__all__ = ["TimelineVideoBuilder"]


class TimelineVideoBuilder(VideoBuilder):
    """One pass from the file to a `BuiltVideo`; every step is a collaborator given in the constructor, so a test wires fakes (code rules 2). The video it builds has no script, long voice file
    or subtitle file: the voice track and the captions are made from the lines of the timeline and written under `build/` (D-212).

    >>> TimelineVideoBuilder.build.__name__
    'build'
    """

    def __init__(self, analyst: TimelineAnalyst, compiler: EditCompiler, scenes: ProjectSceneBuilder, audio: AudioPlanner, reader: SceneReader,
                 voice: VoiceJoiner, captions: CaptionPlanner, srt: SubtitleWriter, defaults: EditDefaults, dry: bool = False, reporter: Reporter | None = None) -> None:
        self._analyst, self._compiler, self._scenes, self._audio, self._reader = analyst, compiler, scenes, audio, reader
        self._voice, self._captions, self._srt, self._defaults = voice, captions, srt, defaults
        self._dry = dry      # an estimate: the scenes are built but no voice track and no caption file is written (VK-112)
        self._reporter = reporter

    def _timed(self, label: str, fn, detail: str = ""):
        if self._reporter is not None:
            self._reporter.info(f"scene build: {label}" + (f" ({detail})" if detail else ""))
        started = time.monotonic()
        status = "done"
        try:
            return fn()
        except BaseException:
            status = "failed"
            raise
        finally:
            if self._reporter is not None:
                self._reporter.info(f"scene build: {label} {status} in {time.monotonic() - started:.2f} s")

    def build(self, project: VideoProject) -> BuiltVideo:
        file = project.script
        with guarded(str(file)):
            spec, _, sizes, placed, issues = self._timed("analyse timeline", lambda: self._analyst.analyse(project), file.name)
            if issues:
                first = issues[0]
                more = f" (and {len(issues) - 1} more: run `video-timeline`)" if len(issues) > 1 else ""
                raise VidkitError(f"{first.code}: {first.message}{more}", file=str(file), pointer=first.pointer or None, fix=first.fix)
            try:
                compiled = self._compiler.compile(spec, placed, sizes, (project.width, project.height), self._defaults)
            except TimelineError as e:
                raise VidkitError(f"{e.code or 'TL-00'}: {e.plain}", file=str(file), pointer=e.pointer, fix=e.fix) from e
            if not compiled.voice:
                raise VidkitError("the timeline has no spoken line: a timeline project needs a `voice` track with at least one clip", file=str(file),
                                  fix="add a `voice` track with an `audio` file for each spoken line (D-212)")
            voice = project.voice if self._dry else self._timed("voice join", lambda: self._voice.join([(file.parent / f, s, n, g) for f, s, n, g in compiled.voice], compiled.seconds, project.voice), f"{len(compiled.voice)} lines, {compiled.seconds:.1f} s")
            cues = self._captions.cues(compiled.lines)
            if not cues and not self._dry:
                project.subtitles.unlink(missing_ok=True)      # an old caption file must never stay beside a build with none
                raise VidkitError("no spoken line of the timeline has a subtitle: the build needs at least one caption cue", file=str(file),
                                  fix="leave `subtitle` on (the default) for the lines that should be captioned")
            if cues and not self._dry:
                self._srt.write(cues, project.subtitles)
            scene_spec = self._reader.read_data(scene_data(spec, compiled, sizes, file.parent, project.images), str(file))
            if self._dry and scene_spec.voice_mean_db is None:
                scene_spec = dataclasses.replace(scene_spec, voice_mean_db=-20.0)     # no voice file exists to measure; an estimate needs no level
            scene_spec = dataclasses.replace(scene_spec, scenes=tuple(dataclasses.replace(s, times=t) for s, t in zip(scene_spec.scenes, compiled.times)))
        spans = {n: SceneSpan(n, a, b) for n, a, b in compiled.spans}
        origins: dict[int, LayerOrigin] = {}
        video, seconds = self._timed("build scenes", lambda: self._scenes.build_scene(scene_spec, project, spans, NumericMomentResolver(spans), cues, origins, picture_sizes=sizes), f"{len(spans)} scenes")
        sounds = self._timed("plan sounds", lambda: self._audio.plan_sounds(scene_spec, dataclasses.replace(project, voice=voice), spans, NumericMomentResolver(spans), str(file)))
        return BuiltVideo(video, sounds, voice, seconds, self._audio.plan_loudness(scene_spec), scene_spans=tuple(spans.values()),
                          subtitle_setup=self._scenes.subtitle_setup(scene_spec, project), origins=origins, scene_file=scene_spec, plan=(spec, placed, sizes))
