"""What a timeline names: where its sound files are and whether each file it uses is in the asset register (VK-168, VK-20, D-113)."""
from __future__ import annotations

import json
from pathlib import Path

from vidkit.assets import AssetRecord
from vidkit.timeline import EditClip, EditTimeline, EditTrack

from ..models.video_project import VideoProject
from .sound_ids import is_sound_path

__all__ = ["registered_files", "sound_file", "timeline_files", "unregistered"]


def registered_files(records: list[AssetRecord], base: Path) -> tuple[set[Path], set[str]]:
    """The files (as absolute paths, written from `base`, the folder of the register) and the ids of the rows that are not dropped.

    >>> registered_files([AssetRecord("VA-01", ("a.png",), "s", "CC0")], Path("/r"))[1]
    {'VA-01'}
    """
    live = [r for r in records if not r.dropped]
    return {(base / f).resolve() for r in live for f in r.files}, {r.id for r in live}


def sound_file(sound: str, project: VideoProject, base: Path | None = None) -> Path | None:
    """The file of a sound: a `.mp3` path written from `base` (the folder of the timeline), or an id (`SFX-12` in the sound folder, `BGM-01` in the music folder); `None` if absent.

    >>> sound_file("SFX-01", VideoProject("VP-001", "v", "n", "en", 1, 1, 30, Path("/x"), Path("/x/t"), Path("/x/v"), Path("/x/s"), Path("/x/i"), Path("/nowhere"), None, Path("/x/o"))) is None
    True
    """
    if is_sound_path(sound):
        path = (base or Path(".")) / sound
        return path.resolve() if path.is_file() else None
    folder = project.sounds if sound.startswith("SFX-") else project.music_dir
    files = sorted(Path(folder).glob(f"{sound}_*.mp3")) if folder is not None else []
    return files[0] if files else None


def unregistered(spec: EditTimeline, timeline_dir: Path, known: set[Path], ids: set[str]) -> list[str]:
    """The pictures, source clips, voice files and beds of the timeline that have no row in the register; a shared `SFX-nn` effect (by id or by a file named `SFX-nn_...`) needs none.

    >>> unregistered(EditTimeline("timeline/1", (), (), (), None, (EditTrack("v", "video", (EditClip("A", "video", duration=1.0),)),)), Path("/r"), set(), set())
    []
    """
    files = [p.file for p in spec.pictures] + [f for _, f in spec.clips_table] + [c.audio for c in spec.clips() if c.audio]
    beds = [c.sound for c in spec.clips() if c.sound and not Path(c.sound).name.startswith("SFX-")]
    return sorted({f for f in files if (timeline_dir / f).resolve() not in known} | {b for b in beds if b not in ids and (timeline_dir / b).resolve() not in known})


def timeline_files(project: VideoProject) -> dict[str, Path]:
    """Every file `timeline.json` points to (pictures, source clips, voice lines, effects and beds), by a name made of its path from the timeline file, for the build manifest (VK-168); a file that is not named, or a timeline that cannot be read, gives none.

    >>> timeline_files.__name__
    'timeline_files'
    """
    try:
        data = json.loads(project.script.read_text(encoding="utf-8"))
        names = [p.get("file") for p in (data.get("pictures") or {}).values() if isinstance(p, dict)]
        names += [f for f in (data.get("clips") or {}).values() if isinstance(f, str)]
        names += [c.get("audio") for t in data.get("tracks", []) for c in t.get("clips", []) if isinstance(c, dict)]
        sounds = [c.get("sound") for t in data.get("tracks", []) for c in t.get("clips", []) if isinstance(c, dict)]
    except (OSError, ValueError, AttributeError, TypeError):
        return {}
    files = {f"asset:{n}": (project.script.parent / n).resolve() for n in names if isinstance(n, str)}
    for s in (x for x in sounds if isinstance(x, str)):
        found = sound_file(s, project, project.script.parent)
        if found is not None:
            files[f"asset:{s}"] = found
    return files
