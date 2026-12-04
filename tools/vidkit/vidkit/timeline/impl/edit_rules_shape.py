"""Rules of section 4.3 that read the shape of a clip: keys per track, music range, transitions, frames, the camera curve (VK-165, CR-2)."""
from __future__ import annotations

from collections.abc import Mapping

from ..contracts.frame_fitter import FrameFitter
from ..models import EditClip, EditDefaults, EditFrame, EditIssue, EditTimeline, PlacedClip, TimelineError
from .edit_rules_time import EPS, located

__all__ = ["bed_levels", "camera_curve", "frame_fits", "missing_keys", "transitions"]

CURVES = ("smooth", "linear")
NEEDS = (("overlay", ("layer", "start")), ("voice", ("audio", "start")), ("sfx", ("sound", "start")), ("bgm", ("sound", "start")))
LENGTH_KINDS = ("video", "overlay")


def missing_keys(spec: EditTimeline) -> list[EditIssue]:
    """`TL-11`: a key the track needs is missing, a `video` clip has both `picture` and `layer` or neither, or a sound clip has a `layer`."""
    out = []
    for pointer, track, clip in located(spec):
        miss = [k for k in dict(NEEDS).get(track.kind, ()) if getattr(clip, k) is None]
        if track.kind in LENGTH_KINDS and clip.end is None and clip.duration is None:
            miss.append("end or duration")
        if miss:
            out.append(EditIssue("TL-11", f"clip {clip.id} ({track.kind}) lacks {', '.join(miss)}", pointer, f"add {' and '.join('`' + m + '`' for m in miss)}"))
        if track.kind == "video" and (clip.picture is None) == (clip.layer is None):
            out.append(EditIssue("TL-11", f"video clip {clip.id} must have exactly one of `picture` and `layer`", pointer, "keep `picture` (with `frame`, `move`) or `layer`, not both"))
        if track.kind in ("voice", "sfx", "bgm") and clip.layer is not None:
            out.append(EditIssue("TL-11", f"a {track.kind} clip has no `layer` ({clip.id})", pointer + "/layer", "remove `layer`"))
    return out


def bed_levels(spec: EditTimeline, defaults: EditDefaults) -> list[EditIssue]:
    """`TL-12`: `below_voice_db` outside the pack's range, or a bed with neither `end` nor `duration`."""
    low, high = defaults.bed_below_db
    out = []
    for pointer, track, clip in located(spec):
        if track.kind != "bgm":
            continue
        if clip.below_voice_db is not None and not low <= clip.below_voice_db <= high:
            out.append(EditIssue("TL-12", f"bed {clip.id} is {clip.below_voice_db:g} dB under the voice; the pack allows {low:g} to {high:g} dB", f"{pointer}/below_voice_db",
                                 f"write a level from {low:g} to {high:g}, or leave it out for {defaults.bed_default_db:g}"))
        if clip.end is None and clip.duration is None:
            out.append(EditIssue("TL-12", f"bed {clip.id} has neither `end` nor `duration` (it can loop, so it must say how long)", pointer, 'add `end` or `"duration": "end"`'))
    return out


def _seconds_in(clip: EditClip, index: int, defaults: EditDefaults, pointer: str, out: list[EditIssue]) -> float:
    """The transition seconds into the video clip at `index`; a fault is added to `out`."""
    t = clip.transition
    if index == 0:
        if t is not None:
            out.append(EditIssue("TL-13", f"the first clip {clip.id} has a transition, there is no scene before it", f"{pointer}/transition", "remove `transition`"))
        return 0.0
    if t is None:
        return defaults.join_seconds
    if isinstance(t, tuple):
        return t[1]
    named = defaults.transition(t)
    if named is None:
        names = ", ".join(n for n, _ in defaults.transitions) or "none"
        out.append(EditIssue("TL-13", f"transition `{t}` of {clip.id} is not in the niche pack ({names})", f"{pointer}/transition", 'use a name of the pack, or write {"fx": ..., "seconds": ...}'))
        return defaults.join_seconds
    return named[1]


def transitions(spec: EditTimeline, at: Mapping[str, PlacedClip], defaults: EditDefaults) -> list[EditIssue]:
    """`TL-13`: a transition on the first clip, or the way in and the way out together longer than the clip (as `SequentialScene` refuses)."""
    rows = sorted(((p, c) for p, t, c in located(spec) if t.kind == "video"), key=lambda r: at[r[1].id].start)
    out: list[EditIssue] = []
    into = [_seconds_in(c, i, defaults, p, out) for i, (p, c) in enumerate(rows)]
    for i, (pointer, clip) in enumerate(rows):
        after = into[i + 1] if i + 1 < len(rows) else 0.0
        length = at[clip.id].end - at[clip.id].start
        if into[i] + after > length + EPS:
            out.append(EditIssue("TL-13", f"transitions around {clip.id} take {into[i] + after:.3f} s of its {length:.3f} s", pointer + ("/transition" if clip.transition else ""),
                                 "shorten a transition, or stretch the clip"))
    return out


def frame_fits(spec: EditTimeline, picture_sizes: Mapping[str, tuple[int, int]], frame_size: tuple[int, int], fitter: FrameFitter) -> list[EditIssue]:
    """`TL-07`: a picture that is not declared, a `focus` that is not a subject, or a frame that does not fit the picture once grown to the video's shape."""
    out = []
    for pointer, track, clip in located(spec):
        if track.kind != "video" or clip.picture is None:
            continue
        picture = spec.picture(clip.picture)
        if picture is None:
            out.append(EditIssue("TL-07", f"picture `{clip.picture}` of {clip.id} is not in `pictures`", f"{pointer}/picture", "declare it in `pictures` with its file"))
            continue
        size, base = picture_sizes.get(clip.picture), clip.frame or EditFrame()
        for key, frame in (("frame", base), ("move", clip.move.inherit(base) if clip.move else None)):
            if frame is None or size is None:
                continue
            try:
                fitter.fit(frame, size, frame_size, dict(picture.subjects))
            except TimelineError as exc:
                out.append(EditIssue.of(exc.at(f"{pointer}/{key}")))
    return out


def camera_curve(spec: EditTimeline, defaults: EditDefaults) -> list[EditIssue]:
    """`TL-14`: the pack's camera curve is not `smooth` or `linear` (a curve with ratio units does not exist yet, VK-150)."""
    if defaults.curve in CURVES:
        return []
    first = next((p for p, t, c in located(spec) if t.kind == "video" and c.picture is not None), None)
    return [] if first is None else [EditIssue("TL-14", f"the camera curve is {defaults.curve!r}", first, "use `smooth` or `linear` (set `curve` in the niche pack)")]
