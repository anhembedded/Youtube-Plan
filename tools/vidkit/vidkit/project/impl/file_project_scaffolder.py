"""Makes a new video project on disk."""
from __future__ import annotations

import json
import re
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.scaffolder import ProjectScaffolder
from ..models.scaffold import ScaffoldRequest

__all__ = ["FileProjectScaffolder"]


class FileProjectScaffolder(ProjectScaffolder):
    """The number is one above the highest `VP-nnn` under the repository's `Docs/Niches` (numbers from `sample_from` up are the samples' own and are left out); the name is
    the video folder's name, with `-<lang>` after it for a language other than English. Paths in `project.json` are from the project folder and written with `/`.

    >>> FileProjectScaffolder(Path("/repo")).next_number()
    1
    """

    def __init__(self, repo_root: Path, sample_from: int = 900, niches: str = "Docs/Niches") -> None:
        self._repo, self._sample, self._niches = Path(repo_root), sample_from, niches

    def next_number(self) -> int:
        found = [int(m.group(1)) for p in (self._repo / self._niches).glob("**/produce/VP-*") if (m := re.match(r"VP-(\d+)", p.name))]
        return max([n for n in found if n < self._sample], default=0) + 1

    def _niche(self, video: Path) -> str | None:
        parts = video.resolve().relative_to(self._repo.resolve()).parts if video.resolve().is_relative_to(self._repo.resolve()) else ()
        return parts[2].split("_")[0] if len(parts) > 2 and parts[:2] == tuple(self._niches.split("/")) else None

    @staticmethod
    def _first(video: Path, patterns: list[str]) -> str | None:
        for pattern in patterns:
            hit = sorted(video.glob(pattern))
            if hit:
                return hit[0].relative_to(video).as_posix()
        return None

    def _inputs(self, r: ScaffoldRequest) -> dict[str, str]:
        en = r.lang == "en"
        script = r.script or self._first(r.video, ["S2_*.md", "script.md"] if en else [f"{r.lang}/S2_*.md", f"{r.lang}/script.md"]) or ("script.md" if en else f"{r.lang}/script.md")
        voice = r.voice or ("clips/voice.mp3" if en else f"{r.lang}/clips/voice_{r.lang}.mp3")
        subtitles = r.subtitles or ("clips/subtitles.srt" if en else f"{r.lang}/clips/subtitles_{r.lang}.srt")
        up = lambda p: p if p.startswith("repo:") else "../../" + p
        inputs = {"script": up(script), "voice": up(voice), "subtitles": up(subtitles), "images": up(r.images), "sounds": up(r.sounds)}
        if r.scenes_from is not None:
            inputs["scenes"] = "../" + r.scenes_from.name + "/scenes.json"
        return inputs

    def create(self, r: ScaffoldRequest) -> list[Path]:
        if not r.video.is_dir():
            raise VidkitError("the video folder does not exist", file=str(r.video), fix="create Docs/Niches/<niche>/Videos/<topic>-<year>/ first")
        if r.scenes_from is not None and not (r.scenes_from / "scenes.json").is_file():
            raise VidkitError("the project to share scenes with has no scenes.json", file=str(r.scenes_from), fix="point --like at a project folder that holds scenes.json")
        niche = r.niche or self._niche(r.video)
        if not niche:
            raise VidkitError("the niche cannot be told from the folder", file=str(r.video), fix="pass --niche, or keep the video under Docs/Niches/<niche>_<name>/Videos/")
        vp = f"VP-{self.next_number():03d}"
        folder = r.video / "produce" / f"{vp}_{r.lang}"
        name = r.video.name if r.lang == "en" else f"{r.video.name}-{r.lang}"
        folder.mkdir(parents=True)          # the number is new, so the folder cannot exist; a race with another run raises FileExistsError, an OSError the command reports
        doc = {"schema": 1, "id": vp, "name": name, "niche": niche, "lang": r.lang, "composition": {"width": r.width, "height": r.height, "fps": r.fps},
               "inputs": self._inputs(r), "output": "build"}
        made = [folder / "project.json"]
        made[0].write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        if r.scenes_from is None:
            scenes = {"lang": r.lang, "tail": 4.0, "pictures": {}, "sound_levels": {}, "scenes": []}
            made.append(folder / "scenes.json")
            made[-1].write_text(json.dumps(scenes, indent=2) + "\n", encoding="utf-8", newline="\n")
        made.append(folder / "README.md")
        made[-1].write_text(self._readme(vp, r, name), encoding="utf-8", newline="\n")
        self._index(r.video.parent / "README.md", vp, r, folder)
        return made

    @staticmethod
    def _readme(vp: str, r: ScaffoldRequest, name: str) -> str:
        return (f"# {vp} — video project `{r.video.name}`, language {r.lang}\n\nMade by `video-new`. Check: `python3 -m vidkit video-check <this folder>`; build: "
                f"`python3 -m vidkit video-make <this folder>` (from `tools/vidkit`). Guide: `tools/vidkit/docs/TUTORIAL.md`.\n\nTODO: write `scenes.json` (or share the scenes of "
                f"another project with `inputs.scenes`), make the voice and the subtitles, then build.\n")

    @staticmethod
    def _index(readme: Path, vp: str, r: ScaffoldRequest, folder: Path) -> None:
        """Adds the row of the project after the last project row of the niche's `Videos/README.md`, when there is a table."""
        if not readme.is_file():
            return
        lines = readme.read_text(encoding="utf-8").split("\n")
        rows = [k for k, line in enumerate(lines) if line.startswith("| VP-")]
        if not rows:
            return
        rel = folder.relative_to(readme.parent).as_posix()
        row = f"| {vp} | `{r.video.name}` | {r.lang} | [`{rel}/`]({rel}/README.md) | just made by `video-new`, not built |"
        lines.insert(rows[-1] + 1, row)
        readme.write_text("\n".join(lines), encoding="utf-8", newline="\n")
