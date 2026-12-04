"""The build manifest as a JSON file."""
from __future__ import annotations

import hashlib
import json
from collections.abc import Sequence
from pathlib import Path

from vidkit.core import DeliveryPlan, MediaFacts, VidkitError
from vidkit.qa import CheckRow, Finding, Levels

from ..contracts.clock import Clock
from ..contracts.manifest import BuildManifest
from ..models.video_project import VideoProject
from .timeline_assets import timeline_files
from .scene_includes import include_files

__all__ = ["JsonBuildManifest"]

TEXT_SUFFIXES = (".md", ".srt", ".json", ".txt")


class JsonBuildManifest(BuildManifest):
    """Schema 1. An input is named by its path from the repository root, written with `/` on every system (a manifest made on Windows reads on Linux: a path with
    a backslash is read as `/`), and by the first 12 characters of the SHA-256 of its bytes; a text file is hashed with its Windows line ends turned to Unix ones so a checkout with
    other line ends does not look changed. The check compares hashes, not times, so it holds on any machine.

    >>> JsonBuildManifest(Path("/repo"), None).SCHEMA
    1
    """
    SCHEMA = 1
    NAME = "build-manifest.json"

    def __init__(self, repo_root: Path, clock: Clock) -> None:
        self._repo, self._clock = Path(repo_root).resolve(), clock

    def _inputs(self, project: VideoProject) -> dict[str, Path]:
        if project.timeline:               # the voice and the subtitles are made by the build under `build/`, so they are not inputs (VK-168)
            found = {"script": project.script, "project": project.folder / "project.json", **timeline_files(project)}
            if project.register is not None:
                found["register"] = project.register       # a changed source or licence makes the build stale
            return {name: path for name, path in found.items() if Path(path).is_file()}
        found = {"script": project.script, "voice": project.voice, "subtitles": project.subtitles, "scenes": project.scenes or project.folder / "scenes.json", "project": project.folder / "project.json"}
        if project.music is not None:
            found["music"] = project.music
        return {name: path for name, path in found.items() if Path(path).is_file()}

    def _required(self, project: VideoProject) -> dict[str, Path]:
        """The inputs, every one of which must exist when the manifest is written."""
        inputs = self._inputs(project)
        for name in (("script", "project") if project.timeline else ("script", "voice", "subtitles", "scenes", "project")):
            if name not in inputs:
                raise VidkitError(f"the {name} the video is built from does not exist", file=str(project.folder), fix="check the inputs of the project before writing the manifest")
        return inputs

    def _hash(self, path: Path) -> str:
        if Path(path).suffix.lower() in TEXT_SUFFIXES:
            return hashlib.sha256(Path(path).read_bytes().replace(b"\r\n", b"\n")).hexdigest()[:12]
        with open(path, "rb") as f:
            return hashlib.file_digest(f, "sha256").hexdigest()[:12]

    def scenes_digest(self, main: Path) -> str:
        """Hash `scenes.json` plus any included child files (D-178 §3.4); equals `_hash(main)` when there are no includes."""
        children = include_files(main)
        if not children:
            return self._hash(main)
        h = hashlib.sha256(Path(main).read_bytes().replace(b"\r\n", b"\n"))
        for rel, child in children:
            h.update(b"\0" + rel.encode("utf-8") + b"\0")
            try:
                h.update(child.read_bytes().replace(b"\r\n", b"\n"))
            except OSError:
                h.update(b"MISSING")
        return h.hexdigest()[:12]

    def _input_hash(self, name: str, path: Path) -> str:
        return self.scenes_digest(path) if name == "scenes" else self._hash(path)

    @staticmethod
    def _posix(text: object) -> str:
        """A path written on Windows with backslashes, read as the same path with `/`."""
        return str(text).replace(chr(92), "/")

    def _relative(self, path: Path) -> str:
        resolved = Path(path).resolve()
        if not resolved.is_relative_to(self._repo):
            raise VidkitError("an input of the video is outside the repository, so the manifest could not name it on another machine", file=str(path),
                              fix="keep the inputs of a video inside the repository")
        return resolved.relative_to(self._repo).as_posix()

    def write(self, project: VideoProject, video: Path, facts: MediaFacts, levels: Levels, rows: Sequence[CheckRow], sampler: str | None = None,
              delivery: DeliveryPlan | None = None, srt: Path | None = None) -> Path:
        if not Path(video).is_file():
            raise VidkitError("the video to describe does not exist", file=str(video), fix="build the video before writing its manifest")
        data = Path(video).read_bytes()
        doc = {"schema": self.SCHEMA, "project": project.id, "name": project.name, "lang": project.lang, "built_at": self._clock.now_iso(),
               "inputs": {name: {"file": self._relative(path), "sha256_12": self._input_hash(name, path)} for name, path in self._required(project).items()},
               "output": {"file_name": Path(video).name, "kept_in_repo": False, "size_bytes": len(data), "duration_s": round(facts.duration, 3),
                          "integrated_lufs": levels.integrated, "true_peak_db": levels.peak, "sha256_12": hashlib.sha256(data).hexdigest()[:12]},
               "checks": {"flag": [r.id for r in rows if r.verdict == "FLAG"], "review": [r.id for r in rows if r.verdict == "REVIEW"]}}
        doc["output"]["container"] = facts.container
        if delivery is not None:
            doc["output"]["subtitle"] = self._subtitle(delivery, srt)
        if sampler is not None:
            doc["sampler"] = sampler
        path = project.folder / self.NAME
        path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        return path

    def _subtitle(self, plan: DeliveryPlan, srt: Path | None) -> dict:
        found = srt is not None and Path(srt).is_file()
        return {"speech": plan.speech, "burned": plan.burned, "default": plan.track_default, "language": plan.language,
                "srt_file": Path(srt).name if found else None, "srt_sha256_12": self._hash(srt) if found else None}

    def check(self, project: VideoProject) -> list[Finding]:
        path = project.folder / self.NAME
        if not path.is_file():
            return []
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
            schema, inputs = doc["schema"], doc["inputs"]
            if not isinstance(inputs, dict) or not all(isinstance(v, dict) for v in inputs.values()):
                raise TypeError("`inputs` must map each input to its file and hash")
        except (ValueError, KeyError, TypeError) as e:
            return [Finding("MANIFEST-INVALID", f"the manifest cannot be read: {e}", project.name, None, file=str(path))]
        if not isinstance(schema, int) or schema > self.SCHEMA:
            return [Finding("MANIFEST-SCHEMA", f"the manifest has schema {schema!r}, this tool reads up to {self.SCHEMA}", project.name, None, file=str(path))]
        found = []
        now = {name: p for name, p in self._inputs(project).items()}
        for name, entry in inputs.items():
            current = now.get(name)
            if current is None:
                found.append(Finding("MANIFEST-STALE", f"the {name} the video was built from ({self._posix(entry.get('file', ''))}) is missing now", project.name, None, file=str(path)))
            elif self._input_hash(name, current) != entry.get("sha256_12"):
                found.append(Finding("MANIFEST-STALE", f"the {name} changed after the build ({self._relative(current)}): build and review the video again (video-make)", project.name, None, file=str(current)))
        flags = doc.get("checks", {}).get("flag", []) if isinstance(doc.get("checks"), dict) else []
        if flags:
            found.append(Finding("MANIFEST-FLAG", f"the build was recorded with failing checks: {', '.join(map(str, flags))}", project.name, None, severity="warning", file=str(path)))
        return found
