"""Builds the visual scene graph and camera timings from a parsed scene file (EPIC-016D, CR-5)."""
from __future__ import annotations

import dataclasses
import math
from pathlib import Path

from vidkit.audio import Cue, EnvelopeAnalyst, SceneSpan, WaveEnvelopeAnalyst
from vidkit.core import (
    CameraBox, CameraFactory, CameraKey, Composition, FootageSource, FrameBlender,
    ImageSampler, LinearEasing, MotionCache, Picture, PictureReference, Registry, SmoothStep, VidkitError,
)
from vidkit.fx import ArtilleryFlash, ChartTone, NightGrade, SourceLineLayer, SubtitleLayer, TextLayer
from vidkit.niche import ImageSource
from vidkit.runtime import HostResourceBroker, ResourceBroker, WorkloadSpec
from vidkit.scene import Join, Layer, LayeredScene, Scene, Scheduler, SequentialScene, StandardParentRegistry

from ..contracts.delivery import DeliveryPolicy
from ..contracts.map_checker import MapChecker
from ..contracts.scene_builder import SceneGraphBuilder
from ..contracts.video_builder import MomentResolver
from ..models.frame_info import LayerOrigin
from ..models.niche_pack import NichePack
from ..models.scene_model import CameraSpec, JoinSpec, SceneFileSpec, SceneSpec
from ..models.video_build import SceneScope
from ..models.video_project import VideoProject

from .cinematic_continuity import check_cinematic_continuity
from .clip_moment_resolver import ClipMomentResolver
from .composition_delivery_policy import CompositionDeliveryPolicy
from .envelope_motion import LazyEnvelope
from .entry_source_lines import entry_source, entry_source_lines
from .motion_bridge import MAP_MOTION_COMPONENTS, resolve_project_motions
from .file_picture import BoundedPictureCache, FilePicture
from .picture_tones import picture_tone, toned_picture
from .scene_file_guard import guarded

__all__ = ["ProjectSceneBuilder", "fade_of"]


def fade_of(value) -> tuple[float, float]:
    """`fade` as written in a scene file: one number for both ends or `[in, out]` seconds."""
    return (float(value[0]), float(value[1])) if isinstance(value, (list, tuple)) else (float(value), float(value))


class ProjectSceneBuilder(SceneGraphBuilder):
    """Builds the visual composition (SequentialScene) from a SceneFileSpec."""

    def __init__(self, images: ImageSource, layers: Registry, transitions: Registry,
                 sampler: ImageSampler, blender: FrameBlender, cameras: CameraFactory,
                 scheduler: Scheduler, pack: NichePack | None = None,
                 maps: MapChecker | None = None, footage: FootageSource | None = None,
                 motion_cache: MotionCache | None = None, delivery_policy: DeliveryPolicy | None = None,
                 envelope_analyst: EnvelopeAnalyst | None = None, broker: ResourceBroker | None = None) -> None:
        self._analyst = envelope_analyst or WaveEnvelopeAnalyst()
        self._delivery = delivery_policy or CompositionDeliveryPolicy()
        self._images, self._layers, self._transitions = images, layers, transitions
        self._sampler, self._blender, self._cameras, self._scheduler = sampler, blender, cameras, scheduler
        self._pack, self._maps, self._footage, self._motion_cache = pack or NichePack("default"), maps, footage, motion_cache
        self._broker = broker or HostResourceBroker()

    def _envelopes(self, project: VideoProject) -> dict[str, LazyEnvelope]:
        """The sounds a layer may react to (`react.to`, VK-139): the voice, and the music bed when it is a WAV file; each is read only when a layer asks."""
        out = {"voice": LazyEnvelope(self._analyst, project.voice)}
        if project.music is not None and project.music.suffix.lower() == ".wav":
            out["music"] = LazyEnvelope(self._analyst, project.music)
        return out

    @staticmethod
    def _toned(va: str, picture: Picture, tones: dict, file: str) -> Picture:
        return toned_picture(va, picture, tones, file)

    def _pictures(self, files: dict[str, str], tones: dict, project: VideoProject, name: str,
                  sizes: dict[str, tuple[int, int]] | None) -> dict[str, Picture | PictureReference]:
        """The pictures of a video by VA id, each loaded from the images folder and toned as `tones` says."""
        for va in tones:
            if va not in files:
                raise VidkitError(f"picture_tones names {va!r}, which is not in `pictures`", file=name, fix="use a VA id of the `pictures` table")
        if sizes is not None:
            # Per process budget decided by ResourceBroker (EPIC-061).
            cache_bytes = self._broker.allocate(WorkloadSpec("picture_cache", 0, 10 * 2**20)).cache_bytes
            cache = BoundedPictureCache(self._images, cache_bytes)
            return {va: FilePicture((project.images / n).resolve(), sizes[va], cache, picture_tone(va, tones, name)) for va, n in files.items()}
        pictures = {va: self._images.load(project.images / n) for va, n in files.items()}
        return {va: self._toned(va, pic, tones, name) for va, pic in pictures.items()}

    def build_scene(self, spec: SceneFileSpec, project: VideoProject, spans: dict[str, SceneSpan],
                    resolver: MomentResolver, cues: list[Cue], origins: dict[int, LayerOrigin] | None = None,
                    picture_sizes: dict[str, tuple[int, int]] | None = None) -> tuple[SequentialScene, float]:
        name = str(project.scenes or project.folder / "scenes.json")
        if not self._delivery.plan(project).burned:             # a long video, or one without speech: no words are drawn into the picture (VK-104)
            spec = dataclasses.replace(spec, scenes=tuple(dataclasses.replace(s, subtitles=False) for s in spec.scenes))
        pictures = self._pictures(spec.pictures, spec.picture_tones, project, name, picture_sizes)
        clips = {va: self._clip_path(project.images / rel, va, name) for va, rel in spec.clips.items()}
        size, fps = (project.width, project.height), project.fps

        self._check_order(spec.scenes, spans, name)
        for s in spec.scenes:
            with guarded(name, s.name):
                self._check_maps(s, s.name, project.lang, spec.motions)
        motions = resolve_project_motions(spec, project, spans, resolver, self._pack, self._motion_cache, name)
        slots = self._scheduler.schedule([0.0] + [spans[s.name].end for s in spec.scenes], fps)
        joins = [self._join(s.join or spec.join, fps) for s in spec.scenes[1:]]      # the transition into scene k + 1 (VK-166): its own, else the file's, else the pack's

        scenes: list[Scene] = []
        envelopes = self._envelopes(project)                      # one per build, so each WAV is read once
        for k, s in enumerate(spec.scenes):
            f_count = slots[k].frames + (joins[k].frames if k < len(slots) - 1 else 0)
            with guarded(name, s.name):
                scenes.append(self._scene(s, spans[s.name], f_count, size, fps, pictures, resolver, cues, project.lang, clips, spec.source_size or 30, motions, origins, spec.subjects, envelopes, project.folder, slots[k].frames / fps))

        total = slots[-1].start + slots[-1].frames
        video = SequentialScene(project.name, Composition(*size, fps, total / fps), scenes, slots, joins, SmoothStep())
        check_cinematic_continuity(video)
        return video, total / fps

    def subtitle_setup(self, spec: SceneFileSpec, project: VideoProject) -> tuple:
        """`(scene, burned, size, bottom, edge, highlight)` of every scene: all that decides how the words look in the picture."""
        burned = self._delivery.plan(project).burned
        frame_size = (project.width, project.height)
        return tuple((s.name, burned and s.subtitles, *self._subtitle_style(s, frame_size)) for s in spec.scenes)

    def _subtitle_style(self, spec: SceneSpec, size: tuple[int, int]) -> tuple:
        st = self._pack.subtitles_portrait if (size[1] > size[0] and self._pack.subtitles_portrait is not None) else self._pack.subtitles
        ovr = spec.subtitle_override
        return tuple(getattr(ovr, key) if ovr is not None and getattr(ovr, key) is not None else getattr(st, key) for key in ("size", "bottom", "edge", "highlight"))

    @staticmethod
    def _clip_path(path: Path, va: str, file: str) -> Path:
        if not path.is_file() and not (path.is_dir() and (path / "bridge-manifest.json").is_file()):
            raise VidkitError(f"the clip {va} is not at {path.name}", file=file,
                              fix="write the path of the video file (or PNG sequence folder), relative to the images folder, in `clips` of the scene file")
        return path

    @staticmethod
    def _check_order(scenes: tuple[SceneSpec, ...], spans: dict[str, SceneSpan], file: str) -> None:
        last = None
        for s in scenes:
            if s.name not in spans:
                raise VidkitError(f"the scene {s.name} is not in the script", file=file, scene=s.name, fix="use the scene names of the script table")
            if last is not None and spans[s.name].start < spans[last].start:
                raise VidkitError(f"the scene {s.name} is listed after {last} but is said before it", file=file, scene=s.name, fix="list the scenes in the order of the script")
            last = s.name

    def _join(self, spec: JoinSpec | None, fps: int) -> Join:
        fx = spec.fx if spec else self._pack.join.fx
        sec = spec.seconds if spec else self._pack.join.seconds
        if sec == 0:
            return Join(0)
        transition = self._transitions.get(fx)()
        extra = {"floor": list(spec.floor)} if spec is not None and spec.floor else {}
        return Join(round(sec * fps), transition.make({"fx": fx, "seconds": sec, **extra}, self._blender))

    def _scene(self, spec: SceneSpec, span: SceneSpan, frames: int, size: tuple[int, int], fps: int,
               pictures: dict[str, Picture | PictureReference], resolver: MomentResolver, cues: list[Cue],
               lang: str | None = None, clips: dict[str, Path] | None = None, source_size: int = 30,
               motions: dict[str, dict] | None = None, origins: dict[int, LayerOrigin] | None = None, subjects: dict | None = None, envelopes: dict | None = None, folder: Path | None = None, slot_seconds: float | None = None) -> Scene:
        seconds = span.end - span.start
        scope = SceneScope(span.name, spec.source, seconds, size, pictures, {}, self._sampler, self._blender, self._cameras, resolver, clips or {}, self._footage, fps, source_size, motions or {}, self._motion_cache, subjects=subjects or {}, envelopes=envelopes or {}, sound_start=span.start, folder=folder)
        cameras = {n: self._camera(n, c, scope) for n, c in spec.cameras.items()}
        scope = SceneScope(span.name, scope.source, seconds, size, pictures, cameras, self._sampler, self._blender, self._cameras, resolver, clips or {}, self._footage, fps, source_size, motions or {}, self._motion_cache, subjects=subjects or {}, envelopes=envelopes or {}, sound_start=span.start, folder=folder)
        self._check_maps(spec, span.name, lang)
        scope = dataclasses.replace(scope, render_seconds=frames / fps,
                                    slot_seconds=slot_seconds)
        layers = self._entry_layers(spec, scope, origins) + self._frame_layers(spec, scope, span, cues, origins)
        return LayeredScene(span.name, Composition(*size, fps, max(frames, 1) / fps), tuple(layers))

    @staticmethod
    def _note(origins: dict[int, LayerOrigin] | None, spec: SceneSpec, layer: Layer, tail: str) -> None:
        """Record where `layer` was written: the scene's pointer plus `tail` (`/layers/2`, `/title`), or the scene's pointer alone when `$lang` picked the scene or its layers (VK-107)."""
        if origins is not None and spec.origin is not None:
            file, pointer, reachable = spec.origin
            origins[id(layer)] = LayerOrigin(file, pointer + tail if reachable else pointer, spec.name)

    def _entry_layers(self, spec: SceneSpec, scope: SceneScope, origins: dict[int, LayerOrigin] | None = None) -> list[Layer]:
        out: list[Layer] = []
        parents = StandardParentRegistry()
        clock = {j: (offset, length) for j, offset, length in spec.times}                      # layers of a timeline clip run on the clock of their clip (VK-166)
        base = scope
        for j, e in enumerate(spec.layers):
            origin = spec.error_origin or spec.origin
            scope = dataclasses.replace(base, moment=ClipMomentResolver(base.moment, *clock[j])) if j in clock else base
            if isinstance(scope, SceneScope) and origin:
                scope = dataclasses.replace(scope, origin=(origin[0], origin[1] + f"/layers/{j}" if origin[2] else origin[1], origin[2]))
            own = entry_source(e, scope)
            layer = self._layers.get(e.fx)().make(e, dataclasses.replace(scope, source=own) if own else scope)
            if isinstance(layer, NightGrade):
                self._place_night_grade(out, layer, scope)
                self._note(origins, spec, layer, f"/layers/{j}")
            else:
                from .intent_wiring import wrap_layer_ai_first
                wrapped = wrap_layer_ai_first(layer, e, scope, parents, f"{spec.name}/layers/{j}")
                out.append(wrapped)
                self._note(origins, spec, wrapped, f"/layers/{j}")
            for line in entry_source_lines(e, layer, scope):
                self._note(origins, spec, line, f"/layers/{j}")
                out.append(line)
        return out

    @staticmethod
    def _place_night_grade(out: list[Layer], grade: NightGrade, scope: SceneScope) -> None:
        """Place a grade after the preceding picture but below its trailing automatic credits."""
        for previous in out:
            if (isinstance(previous, ArtilleryFlash) and previous.has_disclaimer
                    and previous.span.start < grade.span.end and grade.span.start < previous.span.end):
                raise VidkitError("FX-26 would grade the FX-25 illustration disclaimer", scene=scope.name,
                                  fix="put the night grade before horizon flashes")
        index = len(out)
        while index and isinstance(out[index - 1], SourceLineLayer):
            index -= 1
        if index == len(out) and any(
            isinstance(previous, SourceLineLayer) and previous.span.start < grade.span.end and grade.span.start < previous.span.end
            for previous in out
        ):
            raise VidkitError("FX-26 would grade a source line drawn before another effect", scene=scope.name,
                              fix="put FX-26 immediately after the picture it grades, before other effects")
        out.insert(index, grade)

    def _check_maps(self, spec: SceneSpec, scene: str, lang: str | None = None, motions: dict | None = None) -> None:
        for entry in spec.layers:
            map_decl = getattr(entry, "map_declaration", None) or getattr(entry, "extra", {}).get("map")
            is_motion_map = (entry.fx == "FX-17" and isinstance(motions, dict)
                             and dict(motions.get(getattr(entry, "clip", ""), {})).get("component") in MAP_MOTION_COMPONENTS
                             and "FX-08" in self._pack.map.declare_for)
            if map_decl is None and (entry.fx in self._pack.map.declare_for or is_motion_map):
                raise VidkitError(f"the {entry.fx} entry shows a map but does not declare it (MAP-UNDECLARED)", scene=scene,
                                  fix='add `"map": {"layers": [...], "names": [...]}` listing what the map draws, so the niche policy can check it')
            if map_decl is not None and self._maps is not None:
                decl_dict = {"layers": list(map_decl.layers), "names": list(map_decl.names)} if hasattr(map_decl, "layers") else map_decl
                problems = self._maps.check(decl_dict, scene, lang)
                if problems:
                    raise VidkitError("; ".join(f.message for f in problems), scene=scene, fix="remove the forbidden layer or name from the map (the niche pack lists them)")

    def _camera(self, name: str, spec, scope: SceneScope):
        pic_id = spec.picture if not isinstance(spec, dict) else spec["picture"]
        picture = scope.pictures[pic_id]
        ratio = scope.size[1] / scope.size[0]
        units = spec.units if not isinstance(spec, dict) else spec.get("units", "px")
        iw, ih = picture.size if isinstance(picture, PictureReference) else picture.image.size
        raw_keys = spec.keys if not isinstance(spec, dict) else spec["keys"]
        keys = []
        for k in raw_keys:
            t = k.time if not isinstance(k, dict) else k["t"]
            x = k.x if not isinstance(k, dict) else float(k["x"])
            y = k.y if not isinstance(k, dict) else float(k["y"])
            w = k.w if not isinstance(k, dict) else float(k["w"])
            if units == "ratio":
                if not 0 < w <= 4:
                    raise VidkitError(f"camera {name} has an invalid ratio width", scene=scope.name, fix="set w above 0 and at most 4 times the picture width")
                x, y, w = x * iw, y * ih, w * iw
                if not all(math.isfinite(v) for v in (x, y, w, w * ratio)) or w <= 0 or w * ratio <= 0:
                    raise VidkitError(f"camera {name} has invalid ratio coordinates", scene=scope.name, fix="use finite x and y and a positive finite width relative to the picture")
            keys.append(CameraKey(scope.at(t), CameraBox(x, y, w * ratio)))
        through = spec.through if not isinstance(spec, dict) else float(spec.get("through", 0.0))
        keys = self._carry_on(keys, through)
        if units == "ratio" and any(not all(math.isfinite(v) for v in (key.box.cx, key.box.cy, key.box.height)) or key.box.height > 4 * iw * ratio for key in keys):
            raise VidkitError(f"camera {name} through exceeds the ratio width limit", scene=scope.name, fix="reduce through or adjust the last camera keys")
        late = next((i for i, (a, b) in enumerate(zip(keys, keys[1:]), 1) if b.time < a.time), None)
        if late is not None:
            raise VidkitError(f"the keys of camera {name} are not in time order: key {late + 1} ({keys[late].time:.2f} s) comes before key {late} ({keys[late - 1].time:.2f} s) once the cues of the voice are resolved "
                              "(the camera would go back and forth between them)", scene=scope.name, fix="change the `plus` of the keys so each one is later than the one before, or reorder them (VK-62)")
        ease_val = spec.ease if not isinstance(spec, dict) else spec.get("ease", "smooth")
        word = self._ease(name, ease_val, scope)
        if units == "ratio" and word == "curve":
            raise VidkitError(f"camera {name} cannot use curve with ratio units yet", scene=scope.name, fix="use smooth or linear, or keep pixel units")
        return self._cameras.build(keys, (iw, ih), scope.size, LinearEasing() if word == "linear" else None, curve=word == "curve")

    @staticmethod
    def _carry_on(keys: list, extra: float) -> list:
        if extra <= 0 or len(keys) < 2 or keys[-1].time <= keys[-2].time:
            return keys
        a, b = keys[-2], keys[-1]
        f = extra / (b.time - a.time)
        height = b.box.height + (b.box.height - a.box.height) * f
        if height <= 0:
            raise VidkitError("camera through extends its width to zero or below", fix="reduce through or adjust the last camera keys")
        box = CameraBox(b.box.cx + (b.box.cx - a.box.cx) * f, b.box.cy + (b.box.cy - a.box.cy) * f, height)
        return [*keys, CameraKey(b.time + extra, box)]

    @staticmethod
    def _ease(name: str, word: str, scope: SceneScope) -> str:
        if word not in ("smooth", "linear", "curve"):
            raise VidkitError(f"camera {name} has `ease` {word!r}", scene=scope.name, fix='write "smooth", "linear" or "curve"')
        return word

    def _frame_layers(self, spec: SceneSpec, scope: SceneScope, span: SceneSpan, cues: list[Cue], origins: dict[int, LayerOrigin] | None = None) -> list[Layer]:
        whole = (0.0, scope.seconds + 1.0)
        has_source = bool(scope.source and scope.source.strip().lower() not in ("backdrop", "none", "background", "natural earth"))
        out: list[Layer] = [SourceLineLayer(scope.source, whole, scope.source_size, spec.source_y, spec.source_column)] if has_source else []
        for line in out:
            self._note(origins, spec, line, "/source")
        if spec.title is not None:
            t = spec.title
            out.append(TextLayer(t.text, (scope.at(t.at), scope.at(t.until or (scope.seconds + 1.0))), base_size=t.size))
            self._note(origins, spec, out[-1], "/title")
        if spec.subtitles:
            mine = [(c.start - span.start, c.end - span.start, c.text) for c in cues if c.end > span.start and c.start < span.end]
            out.append(SubtitleLayer(mine, whole, *self._subtitle_style(spec, scope.size)))
        return out
