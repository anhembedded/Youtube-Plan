"""Seconds of every clip from numbers and references, without recursion (VK-163, CR-2, D-212)."""
from __future__ import annotations

import difflib
from collections.abc import Mapping

from ..contracts.edit_resolver import EditResolver
from ..models import EditClip, EditTime, EditTimeline, PlacedClip, TimelineError

__all__ = ["GraphEditResolver"]

VIDEO_END = ("", "video-end")
Node = tuple[str, str]


class GraphEditResolver(EditResolver):
    """Each clip has two nodes, its start and its end; a node depends on the node a reference names. Nodes are settled in passes until none is left; a pass
    that settles nothing means an unknown id or a cycle (`TL-05`).

    >>> from .json_edit_parser import JsonEditParser
    >>> from ..contracts.key_catalogue import KeyCatalogue
    >>> k = type("K", (KeyCatalogue,), {"unknown": lambda self, fx, layer: ()})()
    >>> spec = JsonEditParser().parse({"schema": "timeline/1", "tracks": [{"name": "v", "kind": "video", "clips": [{"id": "A", "duration": 2, "layer": {"fx": "FX-22"}}, {"id": "B", "duration": 1, "layer": {"fx": "FX-22"}}]}]}, "t", k)
    >>> [(p.clip, p.start, p.end) for p in GraphEditResolver().resolve(spec, {})]
    [('A', 0.0, 2.0), ('B', 2.0, 3.0)]
    """

    def resolve(self, spec: EditTimeline, lengths: Mapping[str, float]) -> tuple[PlacedClip, ...]:
        clips = {c.id: c for c in spec.clips()}
        wants = self._wants(spec, lengths)
        self._known(clips, wants)
        got: dict[Node, float] = {}
        todo = list(wants)
        while todo:
            left = [n for n in todo if not self._try(n, wants[n], got)]
            if len(left) == len(todo):
                raise self._stuck(left, wants, clips)
            todo = left
        out = []
        for c in spec.clips():
            start, end = got[(c.id, "start")], got[(c.id, "end")]
            if start < 0 or end <= start:
                raise TimelineError(f"clip {c.id} would run from {start:.3f} s to {end:.3f} s", code="TL-09", pointer=c.pointer,
                                    fix="make the start 0 or more and the end after the start (a negative `plus` is often the cause)")
            out.append(PlacedClip(c.id, start, end))
        return tuple(out)

    def _wants(self, spec: EditTimeline, lengths: Mapping[str, float]) -> dict[Node, tuple[float, tuple[Node, ...]]]:
        """For each node: the seconds added to what it depends on (`(offset, dependencies)`)."""
        wants: dict[Node, tuple[float, tuple[Node, ...]]] = {VIDEO_END: (0.0, ())}
        videos = next(t for t in spec.tracks if t.kind == "video").clips
        wants[VIDEO_END] = (0.0, ((videos[-1].id, "end"),))
        for track in spec.tracks:
            prev: EditClip | None = None
            for c in track.clips:
                wants[(c.id, "start")] = self._start(c, prev if track.kind == "video" else None)
                wants[(c.id, "end")] = self._end(c, lengths)
                prev = c
        return wants

    @staticmethod
    def _ref(t: EditTime) -> tuple[float, tuple[Node, ...]]:
        return t.plus, ((t.clip, t.edge),)

    def _start(self, c: EditClip, prev: EditClip | None) -> tuple[float, tuple[Node, ...]]:
        if c.start is not None:
            return (c.start.seconds, ()) if c.start.seconds is not None else self._ref(c.start)
        return (0.0, ((prev.id, "end"),)) if prev is not None else (0.0, ())

    def _end(self, c: EditClip, lengths: Mapping[str, float]) -> tuple[float, tuple[Node, ...]]:
        me: Node = (c.id, "start")
        if c.end is not None:
            return (c.end.seconds, ()) if c.end.seconds is not None else self._ref(c.end)
        if c.duration == "end":
            return 0.0, (VIDEO_END,)
        if c.duration is not None:
            return float(c.duration), (me,)
        if c.id not in lengths:
            raise TimelineError(f"clip {c.id} has no `end`, no `duration` and no measured length", code="TL-11", pointer=c.pointer,
                                fix="add `end` or `duration`, or measure the audio file (a clip with a file takes its length)")
        return float(lengths[c.id]), (me,)

    @staticmethod
    def _try(node: Node, want: tuple[float, tuple[Node, ...]], got: dict[Node, float]) -> bool:
        offset, deps = want
        if not deps:
            got[node] = offset
            return True
        if all(d in got for d in deps):
            got[node] = got[deps[0]] + offset
            return True
        return False

    @staticmethod
    def _known(clips: Mapping[str, EditClip], wants: Mapping[Node, tuple[float, tuple[Node, ...]]]) -> None:
        for node, (_, deps) in wants.items():
            for dep_id, _edge in deps:
                if dep_id and dep_id not in clips:
                    near = difflib.get_close_matches(dep_id, clips, n=1)
                    hint = f" (did you mean `{near[0]}`?)" if near else ""
                    pointer = clips[node[0]].pointer + f"/{node[1]}" if node[0] in clips else ""
                    raise TimelineError(f"a time refers to clip `{dep_id}`, which does not exist{hint}", code="TL-05", pointer=pointer,
                                        fix="write the id of an existing clip" + (f", e.g. `{near[0]}`" if near else ""))

    @staticmethod
    def _stuck(left: list[Node], wants: Mapping[Node, tuple[float, tuple[Node, ...]]], clips: Mapping[str, EditClip]) -> TimelineError:
        chain = [left[0]]
        while True:
            nxt = next(d for d in wants[chain[-1]][1] if d in left)
            if nxt in chain:
                chain = chain[chain.index(nxt):] + [nxt]
                break
            chain.append(nxt)
        names = " -> ".join(f"{i or 'video end'}.{e}" if i else "video end" for i, e in chain)
        first = chain[0][0]
        return TimelineError(f"the times of these clips depend on each other: {names}", code="TL-05", pointer=clips[first].pointer if first in clips else "",
                             fix="remove one reference of the cycle, or write one of the times as seconds")
