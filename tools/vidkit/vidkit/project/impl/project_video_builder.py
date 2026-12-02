"""Orchestrates scene reading, visual scene graph construction, and audio cue planning (EPIC-016D)."""
from __future__ import annotations

import dataclasses
from pathlib import Path

from vidkit.audio import LevelMeter, SceneAligner, ScriptVoiceReader, SubtitleReader
from vidkit.core import FootageSource, FrameBlender, ImageSampler, MotionCache, Registry, VidkitError
from vidkit.niche import ImageSource
from vidkit.scene import Scheduler

from ..contracts.map_checker import MapChecker
from ..contracts.audio_planner import AudioPlanner
from ..contracts.scene_reader import SceneReader
from ..contracts.video_builder import VideoBuilder
from ..models.frame_info import LayerOrigin
from ..models.niche_pack import NichePack
from ..models.scene_model import SceneFileSpec
from ..models.video_build import BuiltVideo
from ..models.video_project import VideoProject
from .project_audio_planner import ProjectAudioPlanner
from .project_scene_builder import ProjectSceneBuilder, fade_of
from .scene_file_guard import guarded
from .scene_file_reader import SceneFileReader
from .speech_moment_resolver import SpeechMomentResolver

__all__ = ["ProjectVideoBuilder", "fade_of", "motion_texts", "relative_origins"]


def motion_texts(motions: dict) -> tuple[tuple[str, str], ...]:
    """`(VA id, text)` for every string in the `props` of the `motions`, each once; the missing-character lint reads them because a motion layer has no text of its own.

    >>> motion_texts({"VA-9": {"component": "HistoricalMap", "props": {"stops": [{"name": "Hà Nội"}], "title": "Map"}}})
    (('VA-9', 'Hà Nội'), ('VA-9', 'Map'))
    """
    out: list[tuple[str, str]] = []

    def walk(va: str, node: object) -> None:
        if isinstance(node, str):
            out.append((va, node))
        elif isinstance(node, dict):
            for value in node.values():
                walk(va, value)
        elif isinstance(node, (list, tuple)):
            for value in node:
                walk(va, value)
    for va, entry in motions.items():
        if isinstance(entry, dict):
            walk(va, entry.get("props", {}))
    return tuple(dict.fromkeys(out))


def relative_origins(spec: SceneFileSpec, folder: Path) -> SceneFileSpec:
    """The scene file with each scene's file written from the project folder with `/`; a file outside the folder keeps its absolute path (written with `/`).

    >>> relative_origins(SceneFileSpec(), Path(".")).scenes
    ()
    """
    base = Path(folder).resolve()

    def rel(origin):
        if origin is None:
            return None
        file = Path(origin[0])
        return (file.relative_to(base).as_posix() if file.is_relative_to(base) else file.as_posix(), origin[1], origin[2])
    return dataclasses.replace(spec, scenes=tuple(dataclasses.replace(s, origin=rel(s.origin)) for s in spec.scenes))


class ProjectVideoBuilder(VideoBuilder):
    """Builds a whole video from a project by orchestrating reader, visual builder, and audio planner.

    >>> ProjectVideoBuilder.__name__
    'ProjectVideoBuilder'
    """

    def __init__(self, images_or_reader: ImageSource | SceneReader, subtitles: SubtitleReader,
                 voices: ScriptVoiceReader, aligner: SceneAligner,
                 layers_or_scene_builder: Registry | ProjectSceneBuilder | None = None,
                 transitions_or_audio_planner: Registry | ProjectAudioPlanner | None = None,
                 sampler: ImageSampler | None = None, blender: FrameBlender | None = None,
                 cameras=None, scheduler: Scheduler | None = None,
                 meter: LevelMeter | None = None, pack: NichePack | None = None,
                 maps: MapChecker | None = None, footage: FootageSource | None = None,
                 motion_cache: MotionCache | None = None,
                 audio_planner: AudioPlanner | None = None) -> None:
        self._subtitles, self._voices, self._aligner = subtitles, voices, aligner
        pack_val = pack or NichePack("default")

        if isinstance(images_or_reader, SceneReader):
            self._reader = images_or_reader
            assert isinstance(layers_or_scene_builder, ProjectSceneBuilder)
            assert isinstance(transitions_or_audio_planner, ProjectAudioPlanner)
            self._scene_builder = layers_or_scene_builder
            self._audio_planner = transitions_or_audio_planner
        else:
            self._reader = SceneFileReader()
            self._scene_builder = ProjectSceneBuilder(images_or_reader, layers_or_scene_builder, transitions_or_audio_planner,
                                                      sampler, blender, cameras, scheduler, pack_val, maps, footage, motion_cache)
            self._audio_planner = ProjectAudioPlanner(meter, pack_val)
        if audio_planner is not None:
            self._audio_planner = audio_planner

    @property
    def _pack(self) -> NichePack:
        return self._scene_builder._pack

    @_pack.setter
    def _pack(self, value: NichePack) -> None:
        self._scene_builder._pack = value
        self._audio_planner._pack = value

    @property
    def _meter(self) -> LevelMeter | None:
        return self._audio_planner._meter

    @_meter.setter
    def _meter(self, value: LevelMeter | None) -> None:
        self._audio_planner._meter = value

    @property
    def _maps(self) -> MapChecker | None:
        return self._scene_builder._maps

    @_maps.setter
    def _maps(self, value: MapChecker | None) -> None:
        self._scene_builder._maps = value

    def _camera(self, name: str, spec, scope):
        return self._scene_builder._camera(name, spec, scope)

    def build(self, project: VideoProject) -> BuiltVideo:
        file = project.scenes or project.folder / "scenes.json"
        with guarded(str(file)):
            spec = self._reader.read(file, project.lang)

        name = str(file)
        cues, texts = self._subtitles.read(project.subtitles), self._voices.read(project.script)
        spans = {s.name: s for s in self._aligner.align(texts, cues, spec.tail)}
        phrases = spec.phrases.get(project.lang, {})
        cross_lang = spec.lang is not None and project.lang != spec.lang
        resolver = SpeechMomentResolver(self._aligner, cues, dict(texts), spans, phrases, cross_lang)

        origins: dict[int, LayerOrigin] = {}
        video, total_seconds = self._scene_builder.build_scene(relative_origins(spec, project.folder), project, spans, resolver, cues, origins)
        sound_cues = self._audio_planner.plan_sounds(spec, project, spans, resolver, name)
        loudness = self._audio_planner.plan_loudness(spec)
        return BuiltVideo(video, sound_cues, project.voice, total_seconds, loudness, scene_spans=tuple(spans.values()),
                          subtitle_setup=self._scene_builder.subtitle_setup(spec, project), origins=origins, motion_texts=motion_texts(spec.motions),
                          intent_reports=tuple((s.name, s.intent_report) for s in spec.scenes if s.intent_report))
