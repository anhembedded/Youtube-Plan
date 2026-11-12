"""Reads `vidkit/project.json` of a video folder."""
from __future__ import annotations

import json
from pathlib import Path

from vidkit.core import VidkitError

from ..contracts.video_projects import ProjectLoader
from ..models.video_project import VideoProject

__all__ = ["JsonProjectLoader"]

REQUIRED = ("name", "niche", "lang", "composition", "inputs", "output")
INPUTS = ("script", "voice", "subtitles", "images", "sounds")


class JsonProjectLoader(ProjectLoader):
    """The file is `<video folder>/<subfolder>/project.json`. A path in it is relative to the file, written with `/`; one that starts with `repo:` is
    relative to the repository root (given to the loader), for resources shared between videos.

    >>> JsonProjectLoader(Path("/repo")).load.__name__
    'load'
    """

    def __init__(self, repo_root: Path, subfolder: str = "vidkit") -> None:
        self._repo, self._sub = Path(repo_root), subfolder

    def _path(self, base: Path, text: str) -> Path:
        return self._repo / text[5:] if text.startswith("repo:") else (base / text).resolve()

    def load(self, video_folder: Path) -> VideoProject:
        folder = Path(video_folder) / self._sub
        file = folder / "project.json"
        if not file.is_file():
            raise VidkitError("this video has no vidkit project", file=str(file), fix=f"create {self._sub}/project.json in the video folder")
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            raise VidkitError(f"project.json is not valid JSON: {e}", file=str(file), fix="fix the JSON syntax") from e
        for key in REQUIRED:
            if key not in data:
                raise VidkitError(f"project.json has no `{key}`", file=str(file), fix=f"add `{key}`")
        missing = [k for k in INPUTS if k not in data["inputs"]]
        if missing or not all(k in data["composition"] for k in ("width", "height", "fps")):
            raise VidkitError("project.json needs inputs " + ", ".join(INPUTS) + " and a composition with width, height and fps", file=str(file),
                              fix="add " + ", ".join(missing or ["the missing composition field"]))
        paths = {k: self._path(folder, data["inputs"][k]) for k in INPUTS}
        legacy, register = data["inputs"].get("legacy_segments"), data["inputs"].get("register")
        c = data["composition"]
        return VideoProject(data["name"], data["niche"], data["lang"], int(c["width"]), int(c["height"]), int(c["fps"]), folder, **paths,
                            legacy_segments=self._path(folder, legacy) if legacy else None, output=self._path(folder, data["output"]),
                            register=self._path(folder, register) if register else None)
