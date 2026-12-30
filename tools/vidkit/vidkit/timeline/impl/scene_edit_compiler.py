"""Compiles a resolved timeline down to plain scene data: one scene per `video` clip, overlays inside the scene that holds them (VK-166, CR-5)."""
from __future__ import annotations

import json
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
# Timeline words for joins, beside the catalogue codes: a dissolve is the
# crossfade (FX-11); a fade-black is the soft-open (FX-12) falling to black.
JOIN_ALIASES = (("dissolve", ("FX-11", None)), ("crossfade", ("FX-11", None)),
                ("fade-black", ("FX-12", (0, 0, 0))), ("soft-open", ("FX-12", None)))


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
        self._link_continuous_shots(scenes, videos, at, joins)
        times: list[list[tuple[int, float, float]]] = [[] for _ in scenes]
        for t in spec.tracks:
            for c in (c for c in t.clips if t.kind == "overlay"):
                self._overlay(c, at[c.id], videos, at, scenes, times)
        clips = spec.clips()
        return CompiledEdit(tuple(scenes), tuple(tuple(t) for t in times), tuple((s["name"], at[c.id].start, at[c.id].end) for s, c in zip(scenes, videos)),
                            voice_lines(clips, at), sound_lines(clips, at, defaults), subtitle_lines(clips, at), at[videos[-1].id].end, placed)

    @staticmethod
    def _join(clip: EditClip, index: int, defaults: EditDefaults) -> dict | None:
        """The transition into the scene of `clip` as a join dict; none for the first clip.

        A clip may write a catalogue code (`FX-11`), a timeline word
        (`dissolve`, `fade-black`) or a pack name. `fade-black` carries a
        black `floor` so the soft-open falls to black, not to its default.
        """
        t = clip.transition
        if index == 0:
            if t is not None:
                raise TimelineError(f"the first clip {clip.id} has a transition, there is no scene before it", code="TL-13", pointer=f"{clip.pointer}/transition", fix="remove `transition`")
            return None
        if t is None:
            return None  # D-251 (OPT-B): omitted transition is an explicit hard cut, never a hidden pack dissolve.
        if isinstance(t, tuple):
            fx, seconds = t
            aliases = dict(JOIN_ALIASES)
            if fx in aliases:
                code, floor = aliases[fx]
                join = {"fx": code, "seconds": seconds}
                if floor is not None:
                    join["floor"] = list(floor)
                return join
            return {"fx": fx, "seconds": seconds}
        named = defaults.transition(t)
        if named is None:
            raise TimelineError(f"transition `{t}` is not in the niche pack ({', '.join(n for n, _ in defaults.transitions) or 'none'})", code="TL-13",
                                pointer=f"{clip.pointer}/transition", fix='use a name of the pack, or write {"fx": ..., "seconds": ...}')
        return {"fx": named[0], "seconds": named[1]}

    @staticmethod
    def _link_continuous_shots(scenes: list[dict], videos: list[EditClip], at: dict[str, PlacedClip], joins: list[dict | None]) -> None:
        """Assign ``span_offset``/``total_seconds`` across adjacent hard-cut clips sharing a canonical shot key (D-251 OPT-B)."""
        def _canonical_key(scene: dict) -> str | None:
            layers = scene.get("layers") or []
            if len(layers) != 1 or "span_offset" in layers[0]:
                return None
            layer = layers[0]
            fx = layer.get("fx")
            if fx == "cinematic-fullbleed":
                payload = {"fx": fx, "picture": layer.get("picture"), "depth_stack": layer.get("depth_stack"), "camera": layer.get("camera")}
            elif fx == "comic-motion":
                payload = {"fx": fx, "picture": layer.get("picture"), "motion_kind": layer.get("motion_kind"),
                           "amplitude_ratio": layer.get("amplitude_ratio"), "period_seconds": layer.get("period_seconds")}
            else:
                return None
            return json.dumps(payload, sort_keys=True, separators=(",", ":"))
        run_start = 0
        while run_start < len(scenes):
            k = _canonical_key(scenes[run_start])
            run_end = run_start + 1
            while (k is not None and run_end < len(scenes)
                   and joins[run_end] is None
                   and abs(at[videos[run_end].id].start - at[videos[run_end - 1].id].end) <= EPS
                   and _canonical_key(scenes[run_end]) == k):
                run_end += 1
            if k is not None and run_end - run_start > 1:
                t0 = at[videos[run_start].id].start
                total = at[videos[run_end - 1].id].end - t0
                for idx in range(run_start, run_end):
                    scenes[idx]["layers"][0]["span_offset"] = at[videos[idx].id].start - t0
                    scenes[idx]["layers"][0]["total_seconds"] = total
            run_start = run_end

    def _scene(self, i: int, clip: EditClip, p: PlacedClip, spec: EditTimeline, sizes: Mapping[str, tuple[int, int]], frame_size: tuple[int, int],
               defaults: EditDefaults, joins: list[dict | None]) -> dict:
        scene: dict = {"name": f"SC-{clip.id}"}
        if clip.source:
            scene["source"] = clip.source
        if joins[i] is not None:
            scene["join"] = dict(joins[i])
        if clip.layer is not None:
            scene["layers"] = [clip.layer_dict()]
            return scene
        through = joins[i + 1]["seconds"] if i + 1 < len(joins) and joins[i + 1] else 0.0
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
        """Puts the overlay into every scene it overlaps, cut at each cut.

        A title or chapter card runs across several video beats: each scene
        gets the part of the overlay inside it, with `span` on the clip clock
        of that part and `span_offset`/`total_seconds` naming where the part
        sits in the whole overlay, so a fade follows the overlay's own clock
        and never restarts at a cut. An overlay inside one clip is the
        one-part case and keeps its written span.
        """
        total = p.end - p.start
        parts = 0
        for i, v in enumerate(videos):
            start, end = max(p.start, at[v.id].start), min(p.end, at[v.id].end)
            if end - start <= EPS:
                continue
            layer = clip.layer_dict()
            length = end - start
            if parts or end < p.end - EPS or start > p.start + EPS:
                layer["span"] = [0.0, length]
                layer["span_offset"] = start - p.start
                layer["total_seconds"] = total
            else:
                layer.setdefault("span", [0.0, length])
            if clip.source:
                layer.setdefault("source", clip.source)
            scenes[i].setdefault("layers", []).append(layer)
            times[i].append((len(scenes[i]["layers"]) - 1, start - at[v.id].start, length))
            parts += 1
        if not parts:
            raise TimelineError(f"overlay {clip.id} runs from {p.start:.2f} s to {p.end:.2f} s and overlaps no `video` clip", code="TL-06", pointer=clip.pointer,
                                fix="move the overlay onto a `video` clip")
