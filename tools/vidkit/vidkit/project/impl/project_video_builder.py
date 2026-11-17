"""Builds a whole video from a project: the scene file, the script, the subtitles and the voice."""
from __future__ import annotations

import dataclasses
import json
from pathlib import Path

from vidkit.audio import BelowVoiceBedPlanner, Cue, LevelMeter, SceneAligner, SceneSpan, ScriptVoiceReader, SubtitleReader
from vidkit.core import CameraBox, CameraFactory, CameraKey, Composition, FootageSource, FrameBlender, ImageSampler, LinearEasing, Loudness, Picture, Registry, SmoothStep, SoundCue, VidkitError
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

__all__ = ["ProjectVideoBuilder", "fade_of"]


def fade_of(value) -> tuple[float, float]:
    """`fade` as written in a scene file: one number for both ends or `[in, out]` seconds.

    >>> (fade_of(1.5), fade_of([0.5, 2]))
    ((1.5, 1.5), (0.5, 2.0))
    """
    return (float(value[0]), float(value[1])) if isinstance(value, (list, tuple)) else (float(value), float(value))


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
        layers = self._entry_layers(spec, scope) + self._frame_layers(spec, scope, span, cues)
        return LayeredScene(span.name, Composition(*size, fps, max(frames, 1) / fps), tuple(layers))

    def _entry_layers(self, spec: dict, scope: SceneScope) -> list[Layer]:
        """The layers of the entries of a scene. An entry with its own `source` (the credit of that picture) shows it as the source line over its own span, instead of the scene's `source`."""
        out: list[Layer] = []
        for e in spec.get("layers", []):
            own = e.get("source")
            layer = self._layers.get(e["fx"])().make(e, dataclasses.replace(scope, source=own) if own else scope)
            out.append(layer)
            if own:
                out.append(SourceLineLayer(own, layer.span))
        return out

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
        keys = self._carry_on(keys, spec)
        late = next((i for i, (a, b) in enumerate(zip(keys, keys[1:]), 1) if b.time < a.time), None)
        if late is not None:
            raise VidkitError(f"the keys of camera {name} are not in time order: key {late + 1} ({keys[late].time:.2f} s) comes before key {late} ({keys[late - 1].time:.2f} s) once the cues of the voice are resolved "
                              "(the camera would go back and forth between them)", scene=scope.name, fix="change the `plus` of the keys so each one is later than the one before, or reorder them (VK-62)")
        word = self._ease(name, spec, scope)
        return self._cameras.build(keys, picture.image.size, scope.size, LinearEasing() if word == "linear" else None, curve=word == "curve")

    @staticmethod
    def _carry_on(keys: list, spec: dict) -> list:
        """`"through": 0.6` adds a key that many seconds after the last one, on the line of the last segment: a camera that moves on into the join with the next scene (a long pan across scenes) does not hold and freeze the picture that dissolves out."""
        extra = float(spec.get("through", 0.0))
        if extra <= 0 or len(keys) < 2 or keys[-1].time <= keys[-2].time:
            return keys
        a, b = keys[-2], keys[-1]
        f = extra / (b.time - a.time)
        box = CameraBox(b.box.cx + (b.box.cx - a.box.cx) * f, b.box.cy + (b.box.cy - a.box.cy) * f, b.box.height + (b.box.height - a.box.height) * f)
        return [*keys, CameraKey(b.time + extra, box)]

    @staticmethod
    def _ease(name: str, spec: dict, scope: SceneScope) -> str:
        """How the keys of a camera are joined: `"smooth"` (the default, a soft stop at each key), `"linear"` (one steady speed, but a corner at each key) or `"curve"` (one smooth curve through all the keys, no stop and no corner)."""
        word = spec.get("ease", "smooth")
        if word not in ("smooth", "linear", "curve"):
            raise VidkitError(f"camera {name} has `ease` {word!r}", scene=scope.name, fix='write "smooth", "linear" or "curve"')
        return word

    def _frame_layers(self, spec: dict, scope: SceneScope, span: SceneSpan, cues: list[Cue]) -> list[Layer]:
        whole = (0.0, scope.seconds + 1.0)       # a layer lasts one second past its scene, so it is still there while the next scene fades in (the join is 0.5 s)
        out: list[Layer] = [SourceLineLayer(scope.source, whole)] if scope.source else []
        if "title" in spec:
            out.append(TextLayer(spec["title"]["text"], (scope.at(spec["title"].get("at", 0.0)), scope.at(spec["title"].get("until", scope.seconds + 1.0))),
                                  base_size=int(spec["title"].get("size", 64))))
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
        return [planner.cue(project.music, voice_db, self._mean(project.music, None, file), float(data.get("music_below_db", self._pack.bed_default_db)))]

    def _sounds(self, project: VideoProject, data: dict, spans: dict[str, SceneSpan], resolver, file: str) -> tuple[SoundCue, ...]:
        """The voice cue, the music bed, the music of each scene (VK-64) and a cue for every sound effect. `sound_levels` gives, for each sound ID, `[offset_db, file_mean_db]` or only
        `offset_db` (the file is then measured), and `voice_mean_db` may be left out (the voice file is measured): the level of a sound is the voice's mean level plus its offset minus
        the file's mean."""
        levels = data.get("sound_levels", {})
        voice_db = float(data["voice_mean_db"]) if "voice_mean_db" in data else self._mean(project.voice, None, file)
        cues = [SoundCue(project.voice, 0.0, 0.0), *self._bed(project, data, voice_db, file)]
        for scene in data["scenes"]:
            cues.extend(self._scene_music(project, data, scene, spans[scene["name"]], resolver, voice_db, file, scene is data["scenes"][-1]))
            cues.extend(self._sfx_cue(project, levels, scene, sfx, spans[scene["name"]], resolver, voice_db, file) for sfx in scene.get("sfx", []))
        return tuple(cues)

    def _sfx_cue(self, project: VideoProject, levels: dict, scene: dict, sfx: dict, span: SceneSpan, resolver, voice_db: float, file: str) -> SoundCue:
        """One sound effect: from `at`, to the end of the file, or for `seconds`, or until the moment `until`; with `"loop": true` the file repeats to fill that time, and `fade`
        (seconds, or `[in, out]`) fades it in and out inside it."""
        entry = levels[sfx["id"]]
        files = sorted(Path(project.sounds).glob(f"{sfx['id']}_*.mp3"))
        if not files:
            raise VidkitError(f"sound file {sfx['id']} not found", scene=scene["name"], file=str(project.sounds), fix="point `sounds` at the folder of the SFX files")
        offset, mean = (float(entry), self._mean(files[0], scene["name"], file)) if isinstance(entry, (int, float)) else (float(entry[0]), float(entry[1]))
        at = span.start + resolver.at(scene["name"], sfx["at"])
        if at < 0:
            raise VidkitError(f"sound {sfx['id']} would start before the video", file=file, scene=scene["name"], second=at, fix="move its `at` later")
        seconds = float(sfx["seconds"]) if "seconds" in sfx else (span.start + resolver.at(scene["name"], sfx["until"]) - at) if "until" in sfx else None
        if seconds is not None and seconds <= 0:
            raise VidkitError(f"sound {sfx['id']} would play for {seconds:g} s", file=file, scene=scene["name"], fix="make `until` later than `at`, or `seconds` above 0")
        fade_in, fade_out = fade_of(sfx.get("fade", 0.0))
        try:
            return SoundCue(files[0], at, voice_db + offset - mean + self._pack.sfx_gain_db, bool(sfx.get("loop", False)), seconds=seconds, fade_in=fade_in, fade_out=fade_out)
        except ValueError as e:
            raise VidkitError(f"sound {sfx['id']}: {e}", file=file, scene=scene["name"], fix="give the sound `until` or `seconds` when it fades, and keep the fades shorter than it") from e

    def _scene_music(self, project: VideoProject, data: dict, scene: dict, span: SceneSpan, resolver, voice_db: float, file: str, last: bool = False) -> list[SoundCue]:
        """The music of a scene: `"music": {"id": "BGM-09", "below_db": 28, "fade": 1.5}` plays the file `BGM-09_*.mp3` of `music_dir` from `from` (the scene's start) to `until` (its end)
        `below_db` under the voice and looped to fill the time; it fades in at its start and out over the first seconds of the next scene, so two scenes with music cross-fade (the last scene of the video fades out inside it). `music` may also be a list of such entries (one track after another within the scene). A scene with no
        `music` (or `"music": false`) adds none: the scene is silent unless the project has a music bed."""
        spec = scene.get("music")
        if not spec:
            return []
        if isinstance(spec, list):
            cues = [cue for one in spec for cue in self._scene_music(project, data, {**scene, "music": one}, span, resolver, voice_db, file, last)]
            for a, b in zip(cues, cues[1:]):
                if b.start < a.start + a.seconds - (0.0 if last else a.fade_out) - 1e-6:
                    raise VidkitError(f"two music entries of {scene['name']} overlap: {b.path.name} starts at {b.start:.2f} s, before {a.path.name} ends", scene=scene["name"], file=file,
                                      fix="make `from` of an entry later than `until` of the one before it (the fade out may run on into the next entry)")
            return cues
        name = scene["name"]
        folder = project.music_dir
        files = sorted(Path(folder).glob(f"{spec['id']}_*.mp3")) if folder is not None else []
        if not files:
            raise VidkitError(f"music file {spec['id']} not found", scene=name, file=str(folder) if folder else file, fix="set `music_dir` in the inputs of project.json to the folder of the BGM files")
        below = float(spec.get("below_db", data.get("music_below_db", self._pack.bed_default_db)))
        cue = BelowVoiceBedPlanner(*self._pack.bed_below_db).cue(files[0], voice_db, self._mean(files[0], name, file), below)
        fade_in, fade_out = fade_of(spec.get("fade", 1.5))
        start = span.start + resolver.at(name, spec.get("from", 0.0))
        end = span.start + resolver.at(name, spec.get("until", "end"))
        if end <= start:
            raise VidkitError(f"the music of {name} would play for {end - start:g} s", file=file, scene=name, fix="make `until` later than `from`")
        try:
            return [dataclasses.replace(cue, start=start, seconds=end - start + (0.0 if last else fade_out), fade_in=fade_in, fade_out=fade_out)]
        except ValueError as e:
            raise VidkitError(f"the music of {name}: {e}", file=file, scene=name, fix="shorten `fade` or lengthen the scene") from e
