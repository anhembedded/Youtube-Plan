"""Reads the data of a `timeline.json` into `EditTimeline` values with a JSON pointer on every fault (VK-162, CR-1)."""
from __future__ import annotations

from collections.abc import Mapping

from ..contracts.edit_parser import EditParser
from ..contracts.key_catalogue import KeyCatalogue
from ..models import (clip_keys, EditClip, EditPicture, EditTimeline, EditTrack, FILE_KEYS, PICTURE_KEYS, TRACK_KEYS, TRACK_KINDS,
                      TRANSITION_KEYS, TimelineError)
from .edit_readers import number, only_keys, read_box, read_frame, read_time, string, truth

__all__ = ["JsonEditParser"]

SCHEMA = "timeline/1"
NEEDS = (("overlay", ("layer", "start")), ("voice", ("audio", "start")), ("sfx", ("sound", "start")), ("bgm", ("sound", "start")))
NEEDS_LENGTH = ("video", "overlay", "bgm")


class JsonEditParser(EditParser):
    """The one reader of the file. Keys come from `models.edit_keys`, which the schema repeats.

    >>> JsonEditParser().parse({"schema": "timeline/1", "tracks": [{"name": "v", "kind": "video", "clips": [{"id": "V1", "duration": 2, "layer": {"fx": "FX-22"}}]}]},
    ...                        "t.json", type("K", (KeyCatalogue,), {"unknown": lambda self, fx, layer: ()})()).tracks[0].clips[0].id
    'V1'
    """

    def parse(self, data: Mapping, file: str, keys: KeyCatalogue) -> EditTimeline:
        try:
            return self._file(only_keys(data, FILE_KEYS, "", "the file"), keys)
        except TimelineError as exc:
            raise exc.at("", file) from exc

    def _file(self, d: Mapping, keys: KeyCatalogue) -> EditTimeline:
        if d.get("schema") != SCHEMA:
            raise TimelineError(f"`schema` is {d.get('schema')!r}", pointer="/schema", fix=f'write "schema": "{SCHEMA}"')
        pics = d.get("pictures", {})
        only_keys(pics, pics if isinstance(pics, Mapping) else (), "/pictures", "pictures")
        pictures = tuple(self._picture(k, v, f"/pictures/{k}") for k, v in pics.items())
        raw = d.get("tracks")
        if not isinstance(raw, list) or not raw:
            raise TimelineError("`tracks` must be a list with at least one track", pointer="/tracks", fix="add the `video` track")
        tracks = tuple(self._track(t, f"/tracks/{i}", keys) for i, t in enumerate(raw))
        self._unique_ids(tracks)
        return EditTimeline(SCHEMA, pictures, self._table(d.get("clips", {}), "/clips"), tuple((d.get("motions") or {}).items()), self._loudness(d.get("loudness")), tracks)

    @staticmethod
    def _table(value: object, pointer: str) -> tuple[tuple[str, str], ...]:
        table = only_keys(value, value if isinstance(value, Mapping) else (), pointer, "the clips table")
        return tuple((k, string(v, f"{pointer}/{k}", "a source video file")) for k, v in table.items())

    @staticmethod
    def _loudness(value: object) -> tuple[tuple[str, float], ...] | None:
        if value is None:
            return None
        data = only_keys(value, ("lufs", "true_peak_db"), "/loudness", "loudness")
        if "lufs" not in data:
            raise TimelineError("`loudness` needs `lufs`", pointer="/loudness", fix='write {"lufs": -14}')
        return tuple((k, number(v, f"/loudness/{k}", k)) for k, v in data.items())

    @staticmethod
    def _picture(pid: str, value: object, pointer: str) -> EditPicture:
        d = only_keys(value, PICTURE_KEYS, pointer, f"picture {pid}")
        if "file" not in d:
            raise TimelineError(f"picture {pid} has no `file`", pointer=pointer, fix="write the path of the picture, relative to this file")
        subs = only_keys(d.get("subjects", {}), (d.get("subjects") or {}), f"{pointer}/subjects", "subjects")
        subjects = tuple((n, read_box(b, f"{pointer}/subjects/{n}")) for n, b in subs.items())
        tone = d.get("tone")
        if tone is not None and not isinstance(tone, Mapping):
            raise TimelineError("`tone` must be an object", pointer=f"{pointer}/tone", fix="write it as in `picture_tones` of scenes.json")
        return EditPicture(pid, string(d["file"], f"{pointer}/file", "file"), subjects, tuple(tone.items()) if tone else None)

    def _track(self, value: object, pointer: str, keys: KeyCatalogue) -> EditTrack:
        d = only_keys(value, TRACK_KEYS, pointer, "a track")
        kind = d.get("kind")
        if kind not in TRACK_KINDS:
            raise TimelineError(f"track kind is {kind!r}", pointer=f"{pointer}/kind", fix=f"use one of {', '.join(TRACK_KINDS)}")
        clips = d.get("clips")
        if "name" not in d or not isinstance(clips, list):
            raise TimelineError("a track needs `name` and a list of `clips`", pointer=pointer, fix='write {"name": ..., "kind": ..., "clips": [...]}')
        return EditTrack(string(d["name"], f"{pointer}/name", "name"), kind, tuple(self._clip(kind, c, f"{pointer}/clips/{i}", keys) for i, c in enumerate(clips)))

    @staticmethod
    def _unique_ids(tracks: tuple[EditTrack, ...]) -> None:
        seen: dict[str, str] = {}
        for track in tracks:
            for clip in track.clips:
                if clip.id in seen:
                    raise TimelineError(f"clip id `{clip.id}` is used twice (also at {seen[clip.id]})", code="TL-05", pointer=clip.pointer + "/id", fix="give every clip its own id")
                seen[clip.id] = clip.pointer

    def _clip(self, kind: str, value: object, pointer: str, keys: KeyCatalogue) -> EditClip:
        d = only_keys(value, clip_keys(kind), pointer, f"a `{kind}` clip")
        cid = string(d.get("id"), f"{pointer}/id", "a clip id")
        self._required(kind, d, pointer, cid)
        args: dict = {"id": cid, "kind": kind, "pointer": pointer}
        for key in ("start", "end"):
            if key in d:
                args[key] = read_time(d[key], f"{pointer}/{key}")
        args.update({**self._duration(d, pointer), **self._media(d, pointer), **self._levels(d, pointer)})
        if "layer" in d:
            args["layer"] = self._layer(kind, d["layer"], f"{pointer}/layer", keys)
        if "frame" in d:
            args["frame"] = read_frame(d["frame"], f"{pointer}/frame")
        if "move" in d:
            args["move"] = read_frame(d["move"], f"{pointer}/move")
        if "transition" in d:
            args["transition"] = self._transition(d["transition"], f"{pointer}/transition")
        try:
            return EditClip(**args)
        except TimelineError as exc:
            raise exc.at(pointer) from exc

    @staticmethod
    def _required(kind: str, d: Mapping, pointer: str, cid: str) -> None:
        for need in dict(NEEDS).get(kind, ()):
            if need not in d:
                raise TimelineError(f"clip {cid} ({kind}) has no `{need}`", code="TL-11", pointer=pointer, fix=f"add `{need}`")
        if kind in NEEDS_LENGTH and "end" not in d and "duration" not in d:
            raise TimelineError(f"clip {cid} ({kind}) has neither `end` nor `duration`", code="TL-12" if kind == "bgm" else "TL-11", pointer=pointer,
                                fix='add `end` or `duration` (`"duration": "end"` runs to the end of the video)')
        if kind == "video" and ("picture" in d) == ("layer" in d):
            raise TimelineError(f"clip {cid} must have exactly one of `picture` and `layer`", code="TL-11", pointer=pointer, fix="keep `picture` (with `frame`, `move`) or `layer`, not both")
        if kind in ("voice", "sfx", "bgm") and "layer" in d:
            raise TimelineError(f"a `{kind}` clip has no `layer`", code="TL-11", pointer=f"{pointer}/layer", fix="remove `layer`")

    @staticmethod
    def _duration(d: Mapping, pointer: str) -> dict:
        if "duration" not in d:
            return {}
        v = d["duration"]
        if v == "end":
            return {"duration": "end"}
        value = number(v, f"{pointer}/duration", "duration")
        if value <= 0:
            raise TimelineError(f"duration is {value}", code="TL-09", pointer=f"{pointer}/duration", fix='write a duration above 0, or "end"')
        return {"duration": value}

    @staticmethod
    def _media(d: Mapping, pointer: str) -> dict:
        out: dict = {}
        for key in ("picture", "audio", "sound", "text", "source"):
            if key in d:
                out[key] = string(d[key], f"{pointer}/{key}", key)
        if "subtitle" in d:
            out["subtitle"] = truth(d["subtitle"], f"{pointer}/subtitle", "subtitle")
        if "loop" in d:
            out["loop"] = truth(d["loop"], f"{pointer}/loop", "loop")
        return out

    @staticmethod
    def _levels(d: Mapping, pointer: str) -> dict:
        out: dict = {}
        for key in ("gain_db", "below_voice_db", "fade_in", "fade_out"):
            if key in d:
                out[key] = number(d[key], f"{pointer}/{key}", key)
                if key.startswith("fade") and out[key] < 0:
                    raise TimelineError(f"{key} is negative", code="TL-09", pointer=f"{pointer}/{key}", fix="write 0 or more seconds")
        return out

    @staticmethod
    def _transition(value: object, pointer: str) -> str | tuple[str, float]:
        if isinstance(value, str):
            return string(value, pointer, "transition")
        d = only_keys(value, TRANSITION_KEYS, pointer, "a transition")
        if set(d) != set(TRANSITION_KEYS):
            raise TimelineError("a transition object needs `fx` and `seconds`", pointer=pointer, fix='write {"fx": "FX-11", "seconds": 0.5}')
        seconds = number(d["seconds"], f"{pointer}/seconds", "seconds")
        if seconds <= 0:
            raise TimelineError("a transition lasts more than 0 seconds", code="TL-13", pointer=f"{pointer}/seconds", fix="write seconds above 0, or leave out `transition`")
        return string(d["fx"], f"{pointer}/fx", "fx"), seconds

    @staticmethod
    def _layer(kind: str, value: object, pointer: str, keys: KeyCatalogue) -> tuple[tuple[str, object], ...]:
        if not isinstance(value, Mapping) or not isinstance(value.get("fx"), str):
            raise TimelineError("`layer` must be an object with an `fx`", pointer=pointer, fix='write the layer as in scenes.json, e.g. {"fx": "FX-22", ...}')
        bad = keys.unknown(value["fx"], value)
        if bad:
            raise TimelineError(f"the effect {value['fx']} has no key `{bad[0]}`", pointer=f"{pointer}/{bad[0]}", fix="remove it or check the key catalogue (`video-describe`)")
        return tuple(value.items())
