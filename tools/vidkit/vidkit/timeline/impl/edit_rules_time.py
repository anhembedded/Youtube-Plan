"""Rules of section 4.3 that read seconds: overlaps, gaps, clips past the end, audio longer than its file, the first video clip (VK-165, CR-2, CR-4)."""
from __future__ import annotations

from collections.abc import Iterator, Mapping

from ..models import EditClip, EditIssue, EditTimeline, EditTrack, PlacedClip

__all__ = ["audio_too_long", "clip_past_end", "first_not_at_zero", "located", "overlay_across_cut", "video_gaps_and_overlaps", "voice_overlap"]

EPS = 1e-6
Located = tuple[str, EditTrack, EditClip]


def located(spec: EditTimeline) -> Iterator[Located]:
    """Every clip with its JSON pointer `/tracks/<i>/clips/<j>`.

    >>> from .json_edit_parser import JsonEditParser
    >>> from ..contracts.key_catalogue import KeyCatalogue
    >>> k = type("K", (KeyCatalogue,), {"unknown": lambda self, fx, layer: ()})()
    >>> t = JsonEditParser().parse({"schema": "timeline/1", "tracks": [{"name": "v", "kind": "video", "clips": [{"id": "A", "duration": 1, "layer": {"fx": "FX-22"}}]}]}, "t", k)
    >>> [p for p, _, _ in located(t)]
    ['/tracks/0/clips/0']
    """
    for i, track in enumerate(spec.tracks):
        for j, clip in enumerate(track.clips):
            yield f"/tracks/{i}/clips/{j}", track, clip


def _sorted(spec: EditTimeline, at: Mapping[str, PlacedClip], kind: str) -> list[tuple[str, EditClip, PlacedClip]]:
    return sorted(((p, c, at[c.id]) for p, t, c in located(spec) if t.kind == kind), key=lambda r: (r[2].start, r[2].end))


def voice_overlap(spec: EditTimeline, at: Mapping[str, PlacedClip]) -> list[EditIssue]:
    """`TL-01`: a voice clip starts before the one before it ends."""
    rows, out = _sorted(spec, at, "voice"), []
    for (_, a, pa), (pointer, b, pb) in zip(rows, rows[1:]):
        if pb.start < pa.end - EPS:
            out.append(EditIssue("TL-01", f"voice clip {b.id} starts at {pb.start:.3f} s, while {a.id} speaks until {pa.end:.3f} s", f"{pointer}/start",
                                 f'move the start of {b.id} to {pa.end:.3f} s or later, or write {{"after": "{a.id}"}}'))
    return out


def video_gaps_and_overlaps(spec: EditTimeline, at: Mapping[str, PlacedClip]) -> list[EditIssue]:
    """`TL-02` a gap and `TL-08` an overlap between neighbouring video clips."""
    rows, out = _sorted(spec, at, "video"), []
    for (_, a, pa), (pointer, b, pb) in zip(rows, rows[1:]):
        if pb.start > pa.end + EPS:
            out.append(EditIssue("TL-02", f"there is a gap of {pb.start - pa.end:.3f} s between {a.id} and {b.id}: no picture is shown", f"{pointer}/start",
                                 f"stretch {a.id} to {pb.start:.3f} s, or leave out `start` of {b.id} so it follows {a.id}"))
        elif pb.start < pa.end - EPS:
            out.append(EditIssue("TL-08", f"video clips {a.id} and {b.id} overlap by {pa.end - pb.start:.3f} s", f"{pointer}/start",
                                 f"leave out `start` of {b.id} so it follows {a.id}, or move it to {pa.end:.3f} s"))
    return out


def first_not_at_zero(spec: EditTimeline, at: Mapping[str, PlacedClip]) -> list[EditIssue]:
    """`TL-10`: the first clip of the `video` track does not start at 0."""
    rows = _sorted(spec, at, "video")
    if rows and rows[0][2].start > EPS:
        pointer, clip, p = rows[0]
        return [EditIssue("TL-10", f"the first video clip {clip.id} starts at {p.start:.3f} s, so the video begins with no picture", f"{pointer}/start", "leave out `start` or write 0")]
    return []


def clip_past_end(spec: EditTimeline, at: Mapping[str, PlacedClip]) -> list[EditIssue]:
    """`TL-03`: a clip of another track runs past the end of the video."""
    ends = [p.end for _, _, p in _sorted(spec, at, "video")]
    out = []
    for pointer, track, clip in located(spec):
        if track.kind != "video" and ends and at[clip.id].end > max(ends) + EPS:
            out.append(EditIssue("TL-03", f"clip {clip.id} ends at {at[clip.id].end:.3f} s, after the video ends at {max(ends):.3f} s", pointer,
                                 'shorten it with `duration`, or write `"duration": "end"` to run to the end of the video'))
    return out


def audio_too_long(spec: EditTimeline, at: Mapping[str, PlacedClip], lengths: Mapping[str, float]) -> list[EditIssue]:
    """`TL-04`: an audio clip is longer than its file, unless it loops."""
    out = []
    for pointer, track, clip in located(spec):
        file_s = lengths.get(clip.id)
        seconds = at[clip.id].end - at[clip.id].start
        if track.kind in ("voice", "sfx", "bgm") and file_s is not None and not clip.loop and seconds > file_s + EPS:
            out.append(EditIssue("TL-04", f"clip {clip.id} lasts {seconds:.3f} s but its file lasts {file_s:.3f} s", pointer + ("/duration" if clip.duration is not None else "/end"),
                                 "leave out `duration` and `end` to play the whole file" + (", or set `loop`" if track.kind == "bgm" else "")))
    return out


def overlay_across_cut(spec: EditTimeline, at: Mapping[str, PlacedClip]) -> list[EditIssue]:
    """`TL-06`: an overlay not fully covered by `video` clips.

    An overlay may run across a cut (a title or chapter card over several
    beats): the compiler cuts it at each cut and the fade follows the
    overlay's own clock. What stays a fault is an overlay hanging over a
    gap with no picture under part of it.
    """
    videos = [p for _, _, p in _sorted(spec, at, "video")]
    end = max((p.end for p in videos), default=0.0)
    out = []
    for pointer, track, clip in located(spec):
        p = at[clip.id]
        if track.kind != "overlay" or p.end > end + EPS:
            continue
        covered, cursor = True, p.start
        for v in videos:
            if v.end <= cursor + EPS:
                continue
            if v.start > cursor + EPS:
                covered = False
                break
            cursor = max(cursor, v.end)
            if cursor >= p.end - EPS:
                break
        if not covered or cursor < p.end - EPS:
            out.append(EditIssue("TL-06", f"overlay {clip.id} runs from {p.start:.3f} s to {p.end:.3f} s over a gap with no `video` clip under part of it", pointer,
                                 "move the overlay onto picture, or fill the gap with a `video` clip"))
    return out
