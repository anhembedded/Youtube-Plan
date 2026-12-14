"""Reads `vidkit/project.json` of a video folder."""
from __future__ import annotations

import json
import re
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.video_projects import ProjectLoader
from ..models.video_project import VideoProject

__all__ = ["JsonProjectLoader"]

REQUIRED = ("id", "name", "niche", "lang", "composition", "inputs", "output")
INPUTS = ("script", "voice", "subtitles", "images", "sounds")
TIMELINE_INPUTS = ("timeline", "register", "images", "sounds")     # a project built from `timeline.json` has no script, long voice file or subtitle file (D-211, VK-168)


class JsonProjectLoader(ProjectLoader):
    """The file is `<project folder>/project.json`, the project folder is `<video folder>/produce/VP-nnn_<name>/` and its name starts with the `id` in the
    file. A path in the file is relative to the file, written with `/`; one that starts with `repo:` is relative to the repository root (given to the loader),
    for resources shared between videos.

    >>> JsonProjectLoader(Path("/repo")).load.__name__
    'load'
    """

    def __init__(self, repo_root: Path, produce: str = "produce", id_pattern: str = r"VP-\d{3,}") -> None:
        self._repo, self._produce, self._id = Path(repo_root), produce, re.compile(rf"^{id_pattern}$")

    def _path(self, base: Path, text: str) -> Path:
        if not text.startswith("repo:"):
            return (base / text).resolve()
        path = (self._repo / text[5:]).resolve()
        if not path.is_relative_to(self._repo.resolve()):
            raise VidkitError(f"the path {text!r} leaves the repository", fix="write a `repo:` path that stays inside the repository")
        return path

    def find(self, video_folder: Path) -> list[Path]:
        base = Path(video_folder) / self._produce
        return sorted(d for d in base.glob("*") if d.is_dir() and (d / "project.json").is_file() and re.match(r"^[A-Za-z]+-\d+", d.name)) if base.is_dir() else []

    def load(self, project_folder: Path) -> VideoProject:
        folder = Path(project_folder)
        file = folder / "project.json"
        if not file.is_file():
            raise VidkitError("there is no project file here", file=str(file), fix="create project.json in the project folder (produce/VP-nnn_<name>/)")
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise VidkitError(f"project.json is not valid JSON: {e}", file=str(file), fix="fix the JSON syntax") from e
        for key in REQUIRED:
            if key not in data:
                raise VidkitError(f"project.json has no `{key}`", file=str(file), fix=f"add `{key}`")
        if not self._id.match(str(data["id"])) or not (folder.name == data["id"] or folder.name.startswith(data["id"] + "_")):
            raise VidkitError(f"the project id {data['id']!r} must look like VP-001 and start the folder name {folder.name!r}", file=str(file),
                              fix="rename the folder to <id>_<name> or correct the id")
        timeline = bool(data["inputs"].get("timeline"))
        needed = TIMELINE_INPUTS if timeline else INPUTS
        missing = [k for k in needed if k not in data["inputs"]]
        if missing or not all(k in data["composition"] for k in ("width", "height", "fps")):
            raise VidkitError("project.json needs inputs " + ", ".join(needed) + " and a composition with width, height and fps", file=str(file),
                              fix=("write the asset register in `inputs.register`: every picture, clip and sound of a timeline needs its source and licence there (VK-168)" if missing == ["register"]
                                   else "add " + ", ".join(missing or ["the missing composition field"])))
        paths = {k: self._path(folder, data["inputs"][k]) for k in needed if k != "register"}
        if timeline:         # the build writes the joined voice and the subtitles next to the project; the timeline file stands where the script would
            script = paths.pop("timeline")
            paths = {**paths, "script": script, "voice": folder / "build" / "timeline_voice.wav", "subtitles": folder / "build" / "timeline_subtitles.srt"}
        legacy, register = data["inputs"].get("legacy_segments"), data["inputs"].get("register")
        c = data["composition"]
        return VideoProject(data["id"], data["name"], data["niche"], data["lang"], int(c["width"]), int(c["height"]), int(c["fps"]), folder, **paths,
                            legacy_segments=self._path(folder, legacy) if legacy else None, output=self._path(folder, data["output"]),
                            register=self._path(folder, register) if register else None,
                            scenes=self._path(folder, data["inputs"]["scenes"]) if data["inputs"].get("scenes") else None,
                            music=self._path(folder, data["inputs"]["music"]) if data["inputs"].get("music") else None,
                            music_dir=self._path(folder, data["inputs"]["music_dir"]) if data["inputs"].get("music_dir") else None,
                            speech=self._speech(data, file), timeline=timeline)

    @staticmethod
    def _speech(data: dict, file: Path) -> bool:
        delivery = data.get("delivery", {})
        speech = delivery.get("speech", True) if isinstance(delivery, dict) else None
        if not isinstance(speech, bool):
            raise VidkitError("`delivery.speech` must be true or false", file=str(file), fix='write "delivery": {"speech": false} only for a video with no spoken words')
        return speech
