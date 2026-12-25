"""The sound of each scene as numbers: which cue is voice, music or effect, what each scene measures, and what is wrong (D-191 3.5, VK-110)."""
from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from vidkit.core import SoundCue, VidkitError
from vidkit.qa import MediaMeter

from ..models.scene_model import SceneFileSpec
from ..models.scene_sound import SceneSound
from ..models.video_project import VideoProject
from .sound_ids import names_cue

__all__ = ["DEFAULT_UNDER_MARGIN_DB", "classify", "cue_row", "measure_scenes", "sound_findings", "table_lines"]

DEFAULT_UNDER_MARGIN_DB = 6.0    # dB of slack under the pack's bed limit before SOUND-UNDER: set from the spread measured between scenes of VP-021_en (see USAGE)


def classify(cue: SoundCue, project: VideoProject, spec: SceneFileSpec) -> str:
    """`voice`, `music` or `sfx`, from the file of the cue as `ProjectAudioPlanner` chose it, never from its folder (a project may keep music and effects in one folder): the voice file is the voice; the music
    bed file, or a file named `<id>_...` of a `music` entry of a scene, is music; a file named `<id>_...` of an `sfx` entry is an effect. Anything else is an error.

    >>> classify.__name__
    'classify'
    """
    if cue.kind == "voice" or cue.path == project.voice:
        return "voice"
    if cue.kind == "bgm" or (project.music is not None and cue.path == project.music):
        return "music"
    if cue.kind == "sfx":
        return "sfx"
    name = cue.path.name
    if any(names_cue(m.id, cue.path) for s in spec.scenes for m in s.music):
        return "music"
    if any(names_cue(e.id, cue.path) for s in spec.scenes for e in s.sfx):
        return "sfx"
    raise VidkitError(f"the sound {name} is not the voice, the music bed, a `music` entry or an `sfx` entry of the scene file", file=str(cue.path),
                      fix="check `music`, `sfx` and the inputs of project.json: every sound in the plan must come from one of them")


def cue_end(cue: SoundCue, total: float, length: float | None = None) -> float:
    """When a cue stops: after `seconds` when it has them; at the end of the video when it loops; else when its file ends (`length`, the seconds of the file; `None` when unknown, then the end of the video). The
    mixer cuts a cue only when it has `seconds` or loops, so a short effect without `seconds` ends with its file.

    >>> (cue_end(SoundCue(Path("a.mp3"), 1.0, seconds=2.0), 10.0), cue_end(SoundCue(Path("a.mp3"), 1.0), 10.0, 1.5), cue_end(SoundCue(Path("a.mp3"), 1.0, loop=True), 10.0, 1.5))
    (3.0, 2.5, 10.0)
    """
    if cue.seconds is not None:
        return min(total, cue.start + cue.seconds)
    if cue.loop or length is None:
        return total
    played = (cue.clip[1] - cue.clip[0] if cue.clip else length) / cue.speed
    return min(total, cue.start + played)


def cue_row(cue: SoundCue, kind: str, total: float, length: float | None = None) -> dict[str, object]:
    """The JSON row of a cue (see `cue_end` for where it stops).

    >>> cue_row(SoundCue(Path("a.mp3"), 1.0, -6.0, seconds=2.0), "sfx", 10.0)["end"]
    3.0
    """
    return {"file": cue.path.name, "kind": kind, "start": round(cue.start, 3), "end": round(cue_end(cue, total, length), 3), "gain_db": round(cue.gain_db, 2)}


def _clip(silences: Sequence[tuple[float, float | None]], start: float, end: float, total: float, shortest: float) -> tuple[tuple[float, float], ...]:
    """The part of each silence inside `[start, end]` that is still at least `shortest` seconds long (a silence with no end runs to the end of the video)."""
    out = []
    for s, e in silences:
        a, b = max(s, start), min(total if e is None else e, end)
        if b - a >= shortest:
            out.append((round(a, 3), round(b, 3)))
    return tuple(out)


def measure_scenes(meter: MediaMeter, mixes: dict[str, Path | None], spans: Sequence, rows: Sequence[tuple[SoundCue, str, dict]], total: float, silence_seconds: float, silence_noise_db: float) -> list[SceneSound]:
    """One `SceneSound` per scene: loudness and peak from the full mix, the mean volume of the voice file and of the music file over the scene (the music only when a music cue is heard in it), and the
    silences of the full mix inside the scene. `mixes` has `full`, `voice` and `music` (`None` when there is no music cue).

    >>> measure_scenes.__name__
    'measure_scenes'
    """
    silences = meter.silence(mixes["full"], silence_seconds, silence_noise_db)
    out = []
    for span in spans:
        heard = tuple(row for _, kind, row in rows if row["start"] < span.end and row["end"] > span.start)
        levels = meter.levels_between(mixes["full"], span.start, span.end)
        voice = meter.mean_between(mixes["voice"], span.start, span.end)
        music = meter.mean_between(mixes["music"], span.start, span.end) if mixes["music"] is not None and any(r["kind"] == "music" for r in heard) else None
        out.append(SceneSound(span.name, round(span.start, 3), round(span.end, 3), levels.integrated, levels.peak, voice, music, None if voice is None or music is None else round(voice - music, 2),
                              _clip(silences, span.start, span.end, total, silence_seconds), heard))
    return out


def has_voice(scene: SceneSound, noise_db: float) -> bool:
    """A scene has a voice when the voice file is louder than the silence level of the review profile in it; a silent scene is not counted as having one.

    >>> has_voice(SceneSound("S", 0, 1, None, None, -91.0, None, None, (), ()), -45.0)
    False
    """
    return scene.voice_mean_db is not None and scene.voice_mean_db > noise_db


def sound_findings(scenes: Sequence[SceneSound], silence_noise_db: float, bed_floor: float, bed_ceiling: float, margin: float) -> list[tuple[str, str, str, float, str]]:
    """`(code, message, scene, second, fix)`: `SOUND-UNDER` when voice-over-music is below the lower bed limit minus `margin` (music too loud); `SOUND-QUIET` when it exceeds `bed_ceiling` (music too faint);
    `SOUND-SILENCE` for each silence of the mix inside a scene that has a voice.

    >>> sound_findings([], -45.0, 26.0, 30.0, 6.0)
    []
    """
    found = []
    for s in scenes:
        if not has_voice(s, silence_noise_db):
            continue
        if s.voice_over_music_db is not None and s.voice_over_music_db < bed_floor - margin:
            found.append(("SOUND-UNDER", f"the music is {s.voice_over_music_db:.1f} dB under the voice; the niche pack plans the bed {bed_floor:g} to {bed_ceiling:g} dB under it ({margin:g} dB of margin for the spread between scenes)",
                          s.scene, s.start, "lower `music_below_db` (or `below_db` of the music entry of this scene) so the bed sits further under the voice"))
        elif s.voice_over_music_db is not None and s.voice_over_music_db > bed_ceiling:
            found.append(("SOUND-QUIET", f"the music is {s.voice_over_music_db:.1f} dB under the voice, quieter than the niche pack ceiling {bed_ceiling:g} dB",
                          s.scene, s.start, "raise the bed by setting a smaller `below_db` / `below_voice_db` (or `music_below_db`) on this scene's music track"))
        for a, b in s.silences:
            found.append(("SOUND-SILENCE", f"silence from {a:.1f} s to {b:.1f} s inside speech", s.scene, a, "close the gap in the voice (`video-retime`, a shorter pause) or fill it with a sound"))
    return found


def table_lines(scenes: Sequence[SceneSound], whole: tuple[float | None, float | None]) -> list[str]:
    """The text table: one line for each scene, then the whole video.

    >>> table_lines([], (None, None))[-1]
    'whole video: LUFS -, peak -'
    """
    def num(v: float | None, fmt: str = ".1f") -> str:
        return "-" if v is None else format(v, fmt)
    lines = [f"{'scene':8} {'start':>7} {'end':>7} {'LUFS':>6} {'peak':>6} {'voice':>7} {'music':>7} {'v-m':>6}  silences / cues"]
    for s in scenes:
        silent = ", ".join(f"{a:.1f}-{b:.1f}" for a, b in s.silences) or "none"
        lines.append(f"{s.scene:8} {s.start:7.1f} {s.end:7.1f} {num(s.lufs):>6} {num(s.peak_dbfs):>6} {num(s.voice_mean_db):>7} {num(s.music_mean_db):>7} {num(s.voice_over_music_db):>6}  silence: {silent}; "
                     + ", ".join(f"{c['kind']}:{c['file']}" for c in s.cues))
    lines.append(f"whole video: LUFS {num(whole[0])}, peak {num(whole[1])}")
    return lines
