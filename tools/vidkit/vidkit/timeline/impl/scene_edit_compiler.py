"""Compiles a resolved timeline down to plain scene data: one scene per `video` clip, overlays inside the scene that holds them (VK-166, CR-5)."""
from __future__ import annotations

from collections.abc import Mapping

from ..contracts.edit_compiler import EditCompiler
from ..contracts.frame_fitter import FrameFitter
from ..models import CompiledEdit, EditClip, EditDefaults, EditFrame, EditTimeline, PlacedClip, TimelineError
from .edit_sound_lines import sound_lines, subtitle_lines, voice_lines

__all__ = ["SceneEditCompiler"]

EPS = 1e-6
CURVES = ("smooth", "linear")
BACKGROUND_FX = "FX-02"      # the layer that draws a camera (the key catalogue of `FX-02`); the one effect name this module knows
CAMERA = "main"


class SceneEditCompiler(EditCompiler):
    """Dict keys are the keys of `scenes.json`, plus `join` (the transition into the scene) which `project` turns into the join of a pair of scenes.

    >>> from .ratio_frame_fitter import RatioFrameFitter
    >>> from .json_edit_parser import JsonEditParser
    >>> from .graph_edit_resolver import GraphEditResolver
    >>> from ..contracts.key_catalogue import KeyCatalogue
    >>> k = type("K", (KeyCatalogue,), {"unknown": lambda self, fx, layer: ()})()
    >>> d = {"schema": "timeline/1", "pictures": {"P": {"file": "p.png"}}, "tracks": [{"name": "v", "kind": "video", "clips": [{"id": "A", "picture": "P", "duration": 2}]}]}
    >>> spec = JsonEditParser().parse(d, "t", k)
    >>> out = SceneEditCompiler(RatioFrameFitter()).compile(spec, GraphEditResolver().resolve(spec, {}), {"P": (2000, 1000)}, (1000, 1000), EditDefaults("FX-11", 0.5, (), "smooth", (12.0, 30.0), 22.0))
    >>> out.scenes[0]["name"], out.seconds
    ('SC-A', 2.0)
    """

    def __init__(self, fitter: FrameFitter) -> None:
        self._fitter = fitter

    def compile(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], picture_sizes: Mapping[str, tuple[int, int]],
                frame_size: tuple[int, int], defaults: EditDefaults) -> CompiledEdit:
        if defaults.curve not in CURVES:
            raise TimelineError(f"the camera curve is {defaults.curve!r}", code="TL-14", fix="use `smooth` or `linear` (a `curve` with ratio units does not exist yet, VK-150)")
        at = {p.clip: p for p in placed}
        videos = sorted((c for t in spec.tracks if t.kind == "video" for c in t.clips), key=lambda c: at[c.id].start)
        joins = [self._join(c, i, defaults) for i, c in enumerate(videos)]
        scenes = [self._scene(i, c, at[c.id], spec, picture_sizes, frame_size, defaults, joins) for i, c in enumerate(videos)]
        times: list[list[tuple[int, float, float]]] = [[] for _ in scenes]
        for t in spec.tracks:
            for c in (c for c in t.clips if t.kind == "overlay"):
                self._overlay(c, at[c.id], videos, at, scenes, times)
        clips = spec.clips()
        return CompiledEdit(tuple(scenes), tuple(tuple(t) for t in times), tuple((s["name"], at[c.id].start, at[c.id].end) for s, c in zip(scenes, videos)),
                            voice_lines(clips, at), sound_lines(clips, at, defaults), subtitle_lines(clips, at), at[videos[-1].id].end, placed)

    @staticmethod
    def _join(clip: EditClip, index: int, defaults: EditDefaults) -> tuple[str, float] | None:
        """The transition into the scene of `clip` as `(fx, seconds)`; none for the first clip."""
        t = clip.transition
        if index == 0:
            if t is not None:
                raise TimelineError(f"the first clip {clip.id} has a transition, there is no scene before it", code="TL-13", pointer=f"{clip.pointer}/transition", fix="remove `transition`")
            return None
        if t is None:
            return defaults.join_fx, defaults.join_seconds
        if isinstance(t, tuple):
            return t
        named = defaults.transition(t)
        if named is None:
            raise TimelineError(f"transition `{t}` is not in the niche pack ({', '.join(n for n, _ in defaults.transitions) or 'none'})", code="TL-13",
                                pointer=f"{clip.pointer}/transition", fix='use a name of the pack, or write {"fx": ..., "seconds": ...}')
        return named

    def _scene(self, i: int, clip: EditClip, p: PlacedClip, spec: EditTimeline, sizes: Mapping[str, tuple[int, int]], frame_size: tuple[int, int],
               defaults: EditDefaults, joins: list[tuple[str, float] | None]) -> dict:
        scene: dict = {"name": f"SC-{clip.id}"}
        if clip.source:
            scene["source"] = clip.source
        if joins[i] is not None:
            scene["join"] = {"fx": joins[i][0], "seconds": joins[i][1]}
        if clip.layer is not None:
            scene["layers"] = [clip.layer_dict()]
            return scene
        through = joins[i + 1][1] if i + 1 < len(joins) and joins[i + 1] else 0.0
        scene["cameras"] = {CAMERA: self._camera(clip, spec, sizes, frame_size, defaults, through)}
        scene["layers"] = [{"fx": BACKGROUND_FX, "picture": clip.picture, "camera": CAMERA}]
        return scene

    def _camera(self, clip: EditClip, spec: EditTimeline, sizes: Mapping[str, tuple[int, int]], frame_size: tuple[int, int],
                defaults: EditDefaults, through: float) -> dict:
        picture, size = spec.picture(clip.picture or ""), sizes.get(clip.picture or "")
        if picture is None or size is None:
            raise TimelineError(f"picture `{clip.picture}` is not in `pictures` or its size is not known", code="TL-07", pointer=f"{clip.pointer}/picture",
                                fix="declare the picture in `pictures` with its file")
        subjects = dict(picture.subjects)
        frame = clip.frame or EditFrame()
        start = self._fit(frame, size, frame_size, subjects, f"{clip.pointer}/frame")
        end = self._fit(clip.move.inherit(frame), size, frame_size, subjects, f"{clip.pointer}/move") if clip.move else start
        camera = {"picture": clip.picture, "units": "ratio", "ease": defaults.curve,
                  "keys": [dict(zip("xyw", start), t=0.0), dict(zip("xyw", end), t="end")]}
        if through > 0:
            camera["through"] = through
        return camera

    def _fit(self, frame: EditFrame, size: tuple[int, int], frame_size: tuple[int, int], subjects: dict, pointer: str) -> tuple[float, float, float]:
        try:
            return self._fitter.fit(frame, size, frame_size, subjects)
        except TimelineError as exc:
            raise exc.at(pointer) from exc

    @staticmethod
    def _overlay(clip: EditClip, p: PlacedClip, videos: list[EditClip], at: dict[str, PlacedClip], scenes: list[dict], times: list[list[tuple[int, float, float]]]) -> None:
        """Puts the overlay into the scene that holds it, with its offset and length in the clip's own seconds (design 4.6)."""
        for i, v in enumerate(videos):
            if at[v.id].start - EPS <= p.start and p.end <= at[v.id].end + EPS:
                layer = clip.layer_dict()
                length = p.end - p.start
                layer.setdefault("span", [0.0, length])
                if clip.source:
                    layer.setdefault("source", clip.source)
                scenes[i].setdefault("layers", []).append(layer)
                times[i].append((len(scenes[i]["layers"]) - 1, p.start - at[v.id].start, length))
                return
        raise TimelineError(f"overlay {clip.id} runs from {p.start:.2f} s to {p.end:.2f} s and is not inside one `video` clip", code="TL-06", pointer=clip.pointer,
                            fix="split the overlay at the cut, or make the `video` clip longer")
