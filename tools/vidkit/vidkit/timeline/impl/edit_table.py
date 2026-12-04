"""The timeline as worked out: every clip with its seconds, in text and in plain data with the same content (VK-169, CR-1)."""
from __future__ import annotations

from collections.abc import Mapping

from ..contracts.edit_table_writer import EditTableWriter
from ..models import EditIssue, EditTimeline, PlacedClip

__all__ = ["EditTable"]


class EditTable(EditTableWriter):
    """Seconds are written with three decimals, in both forms.

    >>> from .json_edit_parser import JsonEditParser
    >>> from ..contracts.key_catalogue import KeyCatalogue
    >>> k = type("K", (KeyCatalogue,), {"unknown": lambda self, fx, layer: ()})()
    >>> spec = JsonEditParser().parse({"schema": "timeline/1", "tracks": [{"name": "v", "kind": "video", "clips": [{"id": "A", "duration": 2, "layer": {"fx": "FX-22"}}]}]}, "t", k)
    >>> EditTable().rows(spec, (PlacedClip("A", 0.0, 2.0),), {})
    (('v', 'A', 0.0, 2.0, None),)
    """

    def rows(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float]) -> tuple[tuple[str, str, float, float, float | None], ...]:
        at = {p.clip: p for p in placed}
        out = []
        for track in spec.tracks:
            rows = sorted(((track.name, c.id, at[c.id].start, at[c.id].end, lengths.get(c.id)) for c in track.clips), key=lambda r: (r[2], r[3]))
            out.extend(rows)
        return tuple(out)

    def text(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float], issues: tuple[EditIssue, ...]) -> str:
        rows = self.rows(spec, placed, lengths)
        lines = [f"{'track':<12} {'clip':<10} {'start':>9} {'end':>9} {'seconds':>9} {'file':>9}"]
        for track, cid, start, end, file_s in rows:
            lines.append(f"{track:<12} {cid:<10} {start:>9.3f} {end:>9.3f} {end - start:>9.3f} {'-' if file_s is None else format(file_s, '.3f'):>9}")
        lines.append(f"video: {max((r[3] for r in rows if r[0] == self._video_name(spec)), default=0.0):.3f} s, {len(rows)} clips, {len(issues)} issues")
        lines.extend(f"{i.code} {i.pointer or '/'}: {i.message} - fix: {i.fix}" for i in issues)
        return "\n".join(lines)

    def data(self, spec: EditTimeline, placed: tuple[PlacedClip, ...], lengths: Mapping[str, float], issues: tuple[EditIssue, ...]) -> dict:
        rows = self.rows(spec, placed, lengths)
        return {"seconds": round(max((r[3] for r in rows if r[0] == self._video_name(spec)), default=0.0), 3),
                "clips": [{"track": t, "clip": c, "start": round(s, 3), "end": round(e, 3), "seconds": round(e - s, 3), "file_seconds": None if f is None else round(f, 3)}
                          for t, c, s, e, f in rows],
                "issues": [{"code": i.code, "pointer": i.pointer, "message": i.message, "fix": i.fix} for i in issues]}

    @staticmethod
    def _video_name(spec: EditTimeline) -> str:
        return next(t.name for t in spec.tracks if t.kind == "video")
