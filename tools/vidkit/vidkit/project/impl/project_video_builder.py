"""Builds a whole video from a project: the scene file, the script, the subtitles and the voice."""
from __future__ import annotations

import json
from pathlib import Path

from vidkit.audio import BelowVoiceBedPlanner, Cue, LevelMeter, SceneAligner, SceneSpan, ScriptVoiceReader, SubtitleReader
from vidkit.core import CameraBox, CameraFactory, CameraKey, Composition, FootageSource, FrameBlender, ImageSampler, Loudness, Picture, Registry, SmoothStep, SoundCue, VidkitError
from vidkit.fx import SourceLineLayer, SubtitleLayer, TextLayer
from vidkit.niche import ImageSource
from vidkit.scene import Join, Layer, LayeredScene, Scene, Scheduler, SequentialScene

from ..contracts.video_builder import VideoBuilder
from ..contracts.map_checker import MapChecker
from ..models.niche_pack import NichePack
from ..models.video_build import BuiltVideo, SceneScope
from ..models.video_project import VideoProject
from .scene_file_guard import guarded, localize
from .speech_moment_resolver import SpeechMomentResolver

__all__ = ["ProjectVideoBuilder"]


class ProjectVideoBuilder(VideoBuilder):
    """The scene file (`scenes.json`, next to `project.json`) lists the scenes in order; the length of each scene comes from the voice (the subtitles aligned with
    the script), the layers from the effect registry (one factory per `FX-nn`), and a source line, a title and the subtitles are added to every scene.
    Pictures are named by VA ID in the file and loaded through the injected `ImageSource`.

    >>> ProjectVideoBuilder.build.__name__
    'build'
    """

    def __init__(self, images: ImageSource, subtitles: SubtitleReader, voices: ScriptVoiceReader, aligner: SceneAligner, layers: Registry, transitions: Registry,
                 sampler: ImageSampler, blender: FrameBlender, cameras: CameraFactory, scheduler: Scheduler, meter: LevelMeter | None = None, pack: NichePack | None = None,
                 maps: MapChecker | None = None, footage: FootageSource | None = None) -> None:
        self._images, self._subtitles, self._voices, self._aligner, self._meter = images, subtitles, voices, aligner, meter
        self._layers, self._transitions, self._sampler, self._blender, self._cameras, self._scheduler = layers, transitions, sampler, blender, cameras, scheduler
        self._pack, self._maps, self._footage = pack or NichePack("default"), maps, footage

    def build(self, project: VideoProject) -> BuiltVideo:
        file = project.scenes or project.folder / "scenes.json"
        if not file.is_file():
            raise VidkitError("the project has no scene file", file=str(file), fix="create scenes.json next to project.json, or name the file in `inputs.scenes`")
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise VidkitError(f"the scene file is not valid JSON: {e.msg} at line {e.lineno}", file=str(file), fix="fix the syntax of scenes.json") from e
        data = localize(data, project.lang, str(file))
        name = str(file)
        cues, texts = self._subtitles.read(project.subtitles), self._voices.read(project.script)
        with guarded(name):
            spans = {s.name: s for s in self._aligner.align(texts, cues, float(data.get("tail", 0.0)))}
            resolver = SpeechMomentResolver(self._aligner, cues, dict(texts), spans, data.get("phrases", {}).get(project.lang, {}), "lang" in data and project.lang != data["lang"])
            pictures = {va: self._images.load(project.images / name_) for va, name_ in data["pictures"].items()}
            clips = {va: self._clip_path(project.images / rel, va, name) for va, rel in data.get("clips", {}).items()}
            size, fps = (project.width, project.height), project.fps
            self._check_order(data["scenes"], spans, name)
            slots = self._scheduler.schedule([0.0] + [spans[s["name"]].end for s in data["scenes"]], fps)
            join = self._join(data, fps)
        scenes = []
        for k, s in enumerate(data["scenes"]):
            with guarded(name, s.get("name")):
                scenes.append(self._scene(s, spans[s["name"]], slots[k].frames + (join.frames if k < len(slots) - 1 else 0), size, fps, pictures, resolver, cues, project.lang, clips))
        total = slots[-1].start + slots[-1].frames
        video = SequentialScene(project.name, Composition(*size, fps, total / fps), scenes, slots, [join] * (len(scenes) - 1), SmoothStep())
        with guarded(name):
            return BuiltVideo(video, self._sounds(project, data, spans, resolver, name), project.voice, total / fps, self._loudness(data, self._pack))

    @staticmethod
    def _clip_path(path: Path, va: str, file: str) -> Path:
        """The video file of clip `va`; a missing file is a VidkitError that names the clip."""
        if not path.is_file():
            raise VidkitError(f"the clip {va} is not at {path.name}", file=file, fix="write the path of the video file, relative to the images folder, in `clips` of the scene file")
        return path

    @staticmethod
    def _check_order(scenes: list[dict], spans: dict[str, SceneSpan], file: str) -> None:
        """The scenes of the file must be in the order the voice says them."""
        last = None
        for s in scenes:
            if s["name"] not in spans:
                raise VidkitError(f"the scene {s['name']} is not in the script", file=file, scene=s["name"], fix="use the scene names of the script table")
            if last is not None and spans[s["name"]].start < spans[last].start:
                raise VidkitError(f"the scene {s['name']} is listed after {last} but is said before it", file=file, scene=s["name"], fix="list the scenes in the order of the script")
            last = s["name"]

    @staticmethod
    def _loudness(data: dict, pack: NichePack) -> Loudness | None:
        """The loudness of the scene file when it has one, else the niche's (None: the track is left as mixed)."""
        spec = data.get("loudness")
        if spec is None:
            return pack.loudness
        return Loudness(float(spec["lufs"]), *([float(spec["true_peak_db"])] if "true_peak_db" in spec else []))     # the true peak defaults to the one of `Loudness`   # default: the true-peak limit of CH-11 (-1.5 dBTP)

    def _join(self, data: dict, fps: int) -> Join:
        spec = data.get("join", {"fx": self._pack.join.fx, "seconds": self._pack.join.seconds})     # the niche's join unless the file says otherwise
        transition = self._transitions.get(spec["fx"])()
        return Join(round(float(spec["seconds"]) * fps), transition.make(spec, self._blender))

    def _scene(self, spec: dict, span: SceneSpan, frames: int, size, fps: int, pictures: dict[str, Picture], resolver, cues: list[Cue], lang: str | None = None, clips: dict[str, Path] | None = None) -> Scene:
        seconds = (span.end - span.start)
        scope = SceneScope(span.name, spec.get("source", ""), seconds, size, pictures, {}, self._sampler, self._blender, self._cameras, resolver, clips or {}, self._footage, fps)
        cameras = {name: self._camera(name, c, scope) for name, c in spec.get("cameras", {}).items()}
        scope = SceneScope(span.name, scope.source, seconds, size, pictures, cameras, self._sampler, self._blender, self._cameras, resolver, clips or {}, self._footage, fps)
        self._check_maps(spec, span.name, lang)
        layers = [self._layers.get(e["fx"])().make(e, scope) for e in spec.get("layers", [])] + self._frame_layers(spec, scope, span, cues)
        return LayeredScene(span.name, Composition(*size, fps, max(frames, 1) / fps), tuple(layers))

    def _check_maps(self, spec: dict, scene: str, lang: str | None = None) -> None:
        """A layer entry may describe the map it shows (`"map": {"layers": [...], "names": [...]}`); the niche's map policy refuses forbidden layers and names (VK-17)."""
        for entry in spec.get("layers", []):
            if "map" not in entry and entry.get("fx") in self._pack.map.declare_for:
                raise VidkitError(f"the {entry['fx']} entry shows a map but does not declare it (MAP-UNDECLARED)", scene=scene,
                                  fix='add `"map": {"layers": [...], "names": [...]}` listing what the map draws, so the niche policy can check it')
            problems = self._maps.check(entry["map"], scene, lang) if "map" in entry and self._maps is not None else []
            if problems:
                raise VidkitError("; ".join(f.message for f in problems), scene=scene, fix="remove the forbidden layer or name from the map (the niche pack lists them)")

    def _camera(self, name: str, spec: dict, scope: SceneScope):
        picture = scope.pictures[spec["picture"]]
        ratio = scope.size[1] / scope.size[0]
        keys = [CameraKey(scope.at(k["t"]), CameraBox(float(k["x"]), float(k["y"]), float(k["w"]) * ratio)) for k in spec["keys"]]
        late = next((i for i, (a, b) in enumerate(zip(keys, keys[1:]), 1) if b.time < a.time), None)
        if late is not None:
            raise VidkitError(f"the keys of camera {name} are not in time order: key {late + 1} ({keys[late].time:.2f} s) comes before key {late} ({keys[late - 1].time:.2f} s) once the cues of the voice are resolved "
                              "(the camera would go back and forth between them)", scene=scope.name, fix="change the `plus` of the keys so each one is later than the one before, or reorder them (VK-62)")
        return self._cameras.build(keys, picture.image.size, scope.size)

    def _frame_layers(self, spec: dict, scope: SceneScope, span: SceneSpan, cues: list[Cue]) -> list[Layer]:
        whole = (0.0, scope.seconds + 1.0)       # a layer lasts one second past its scene, so it is still there while the next scene fades in (the join is 0.5 s)
        out: list[Layer] = [SourceLineLayer(scope.source, whole)] if scope.source else []
        if "title" in spec:
            out.append(TextLayer(spec["title"]["text"], (scope.at(spec["title"].get("at", 0.0)), scope.at(spec["title"].get("until", scope.seconds + 1.0)))))
        if spec.get("subtitles", True):
            mine = [(c.start - span.start, c.end - span.start, c.text) for c in cues if c.end > span.start and c.start < span.end]
            style = self._pack.subtitles
            override = spec.get("subtitle", {})
            out.append(SubtitleLayer(mine, whole, int(override.get("size", style.size)), float(override.get("bottom", style.bottom)), float(override.get("edge", style.edge)),
                                     bool(override.get("highlight", style.highlight))))
        return out

    def _mean(self, path: Path, scene: str | None, file: str) -> float:
        """The mean level of a sound file as the injected meter reads it; a clear error when the file writes no level and no meter was given."""
        if self._meter is None:
            raise VidkitError(f"the level of {path.name} is not in the scene file and there is no meter to measure it", file=file, scene=scene,
                              fix="write `[offset, file_mean_db]` in `sound_levels` or build with the level meter")
        return self._meter.mean_db(path)

    def _bed(self, project: VideoProject, data: dict, voice_db: float, file: str) -> list[SoundCue]:
        """The music bed of the project (`inputs.music` of project.json), looped under the whole video `music_below_db` under the voice (default 28; the niche pack gives the
        allowed range, CH-11); no cue when the project has no music."""
        if project.music is None:
            return []
        planner = BelowVoiceBedPlanner(*self._pack.bed_below_db)
        return [planner.cue(project.music, voice_db, self._mean(project.music, None, file), float(data.get("music_below_db", 28.0)))]

    def _sounds(self, project: VideoProject, data: dict, spans: dict[str, SceneSpan], resolver, file: str) -> tuple[SoundCue, ...]:
        """The voice cue and a cue for every sound effect. `sound_levels` gives, for each sound ID, `[offset_db, file_mean_db]` or only `offset_db` (the file is then
        measured), and `voice_mean_db` may be left out (the voice file is measured): the level of a sound is the voice's mean level plus its offset minus the file's mean."""
        levels = data["sound_levels"]
        voice_db = float(data["voice_mean_db"]) if "voice_mean_db" in data else self._mean(project.voice, None, file)
        cues = [SoundCue(project.voice, 0.0, 0.0), *self._bed(project, data, voice_db, file)]
        for scene in data["scenes"]:
            for sfx in scene.get("sfx", []):
                entry = levels[sfx["id"]]
                files = sorted(Path(project.sounds).glob(f"{sfx['id']}_*.mp3"))
                if not files:
                    raise VidkitError(f"sound file {sfx['id']} not found", scene=scene["name"], file=str(project.sounds), fix="point `sounds` at the folder of the SFX files")
                offset, mean = (float(entry), self._mean(files[0], scene["name"], file)) if isinstance(entry, (int, float)) else (float(entry[0]), float(entry[1]))
                at = spans[scene["name"]].start + resolver.at(scene["name"], sfx["at"])
                if at < 0:
                    raise VidkitError(f"sound {sfx['id']} would start before the video", file=file, scene=scene["name"], second=at, fix="move its `at` later")
                cues.append(SoundCue(files[0], at, voice_db + offset - mean))
        return tuple(cues)
