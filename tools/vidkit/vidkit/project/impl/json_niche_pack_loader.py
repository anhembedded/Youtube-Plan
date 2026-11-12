"""Reads a niche pack from a JSON file in the niche's folder."""
from __future__ import annotations

import json
from dataclasses import fields, is_dataclass
from pathlib import Path

from vidkit.audio import PausePlan
from vidkit.core import Loudness, Theme, VidkitError
from vidkit.qa import ReviewProfile

from ..contracts.niche_packs import NichePackLoader
from ..models.niche_pack import AssetSettings, JoinSettings, LintSettings, MapPolicy, NichePack, ScriptTemplate, SubtitleStyle, VoiceSettings

__all__ = ["JsonNichePackLoader"]


def _plain(value):
    """Lists from JSON become tuples (the values of a pack are immutable)."""
    return tuple(_plain(v) for v in value) if isinstance(value, list) else value


class JsonNichePackLoader(NichePackLoader):
    """`Docs/Niches/<folder>/pack.json`, where the folder is named `<niche>` or starts with `<niche>_`. Schema 1; a section left out takes the defaults of its class,
    so a pack lists only what its niche decides; a key that no class reads is an error naming the file (a typo would otherwise leave a rule off).

    >>> JsonNichePackLoader(Path("/repo")).load.__name__
    'load'
    """
    SCHEMA = 1
    SECTIONS = {"lint": LintSettings, "review": ReviewProfile, "subtitles": SubtitleStyle, "script": ScriptTemplate, "join": JoinSettings, "assets": AssetSettings,
                "map": MapPolicy, "theme": Theme}

    def __init__(self, repo_root: Path, niches: str = "Docs/Niches") -> None:
        self._repo, self._niches = Path(repo_root), niches

    def _file(self, niche: str) -> Path:
        base = self._repo / self._niches
        found = sorted(d / "pack.json" for d in base.glob("*") if d.is_dir() and (d.name == niche or d.name.startswith(niche + "_")) and (d / "pack.json").is_file())
        if not found:
            raise VidkitError(f"the niche {niche} has no pack", file=str(base), fix=f"create {self._niches}/{niche}_<name>/pack.json")
        if len(found) > 1:
            raise VidkitError(f"the niche {niche} has more than one pack: {', '.join(p.parent.name for p in found)}", file=str(found[0]), fix="keep one folder for the niche")
        return found[0]

    @staticmethod
    def _make(cls, data, where: str, file: Path):
        if not isinstance(data, dict):
            raise VidkitError(f"`{where}` must be an object", file=str(file), fix=f"write `{where}` as {{...}}")
        names = {f.name for f in fields(cls)}
        for key in data:
            if key not in names:
                raise VidkitError(f"`{where}` has a key nobody reads: `{key}`", file=str(file), fix=f"use one of: {', '.join(sorted(names))}")
        try:
            return cls(**{k: _plain(v) for k, v in data.items()})
        except (TypeError, ValueError) as e:
            raise VidkitError(f"`{where}` is not usable: {e}", file=str(file), fix=f"check the values of `{where}`") from e

    def _voice(self, data, file: Path) -> VoiceSettings:
        """The `voice` section: the pause plan inside it is read as a `PausePlan` (its `drop` list becomes a set)."""
        if not isinstance(data, dict):
            raise VidkitError("`voice` must be an object", file=str(file), fix="write `voice` as {...}")
        voice, plan = dict(data), data.get("plan")
        voice.pop("plan", None)
        if plan is not None:
            if not isinstance(plan, dict):
                raise VidkitError("`voice.plan` must be an object", file=str(file), fix="write `plan` as {...}")
            plan = self._make(PausePlan, {**plan, "drop": frozenset(plan.get("drop", ()))}, "voice.plan", file)
            voice["plan"] = plan
        return self._make(VoiceSettings, voice, "voice", file)

    def load(self, niche: str) -> NichePack:
        file = self._file(niche)
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
        except ValueError as e:
            raise VidkitError(f"the pack is not valid JSON: {e}", file=str(file), fix="fix the syntax of pack.json") from e
        if not isinstance(data, dict) or data.get("schema") != self.SCHEMA:
            raise VidkitError(f"the pack needs `schema`: {self.SCHEMA}", file=str(file), fix="write the schema number")
        names = {f.name for f in fields(NichePack)} | {"schema", "comment"}
        for key in data:
            if key not in names:
                raise VidkitError(f"the pack has a key nobody reads: `{key}`", file=str(file), fix=f"use one of: {', '.join(sorted(names))}")
        args = {"name": data.get("name", niche)}
        for key, cls in self.SECTIONS.items():
            if key in data:
                args[key] = self._make(cls, data[key], key, file)
        if "voice" in data:
            args["voice"] = self._voice(data["voice"], file)
        if "loudness" in data:
            args["loudness"] = self._make(Loudness, data["loudness"], "loudness", file)
        for key in ("font_family", "sheet_step", "bed_below_db", "focus_height"):
            if key in data:
                args[key] = _plain(data[key])
        return NichePack(**args)
