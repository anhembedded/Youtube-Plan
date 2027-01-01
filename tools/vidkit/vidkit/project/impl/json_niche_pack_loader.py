"""Reads a niche pack from a JSON file in the niche's folder."""
from __future__ import annotations

import json
import re
import types
import typing
from dataclasses import fields
from pathlib import Path

from vidkit.audio import PacingRules, PausePlan
from vidkit.core import FONT_ROLES, Loudness, Theme, VidkitError
from vidkit.qa import ReviewProfile

from ..contracts.niche_packs import NichePackLoader
from ..models.niche_pack import AssetSettings, JoinSettings, LintSettings, MapPolicy, NichePack, ScriptTemplate, SubtitleStyle, VoiceSettings

__all__ = ["JsonNichePackLoader"]


def _zone_ok(zone: dict) -> bool:
    """Whether `lint.safe_zone` is one set of strips or a set for each orientation, with numbers of 0 or more (VK-182).

    >>> (_zone_ok({"top": 5}), _zone_ok({"portrait": {"top": 5}}), _zone_ok({"top": 5, "portrait": {}}), _zone_ok({"top": -1}))
    (True, True, False, False)
    """
    sides = {"top", "bottom", "left", "right"}

    def strips(v) -> bool:
        return isinstance(v, dict) and set(v) <= sides and all(isinstance(n, (int, float)) and not isinstance(n, bool) and n >= 0 for n in v.values())

    if zone and set(zone) <= {"portrait", "landscape"}:
        return all(strips(v) for v in zone.values())
    return strips(zone)


def _valid(value, hint) -> bool:
    """Whether a JSON value has the type a field is declared with: a bool is never a number, a list is a tuple of the declared items, `None` only where it is allowed.

    >>> (_valid(3, float), _valid(True, float), _valid([1, 2], tuple[int, int]), _valid("3", float | None))
    (True, False, True, False)
    """
    origin, args = typing.get_origin(hint), typing.get_args(hint)
    if origin in (typing.Union, types.UnionType):
        return any(_valid(value, a) for a in args)
    if hint is type(None):
        return value is None
    if hint is bool:
        return isinstance(value, bool)
    if hint is int:
        return isinstance(value, int) and not isinstance(value, bool)
    if hint is float:
        return isinstance(value, (int, float)) and not isinstance(value, bool)
    if hint is str:
        return isinstance(value, str)
    if origin is dict or hint is dict:
        if not isinstance(value, dict):
            return False
        if args:
            return all(isinstance(k, args[0]) and _valid(v, args[1]) for k, v in value.items())
        return True
    if origin is tuple:
        if not isinstance(value, (list, tuple)):
            return False
        if len(args) == 2 and args[1] is Ellipsis:
            return all(_valid(v, args[0]) for v in value)
        return len(value) == len(args) and all(_valid(v, a) for v, a in zip(value, args))
    return True


NESTED_REPEAT = r"[(][^)]*[+*][^)]*[)][+*{]"      # a repeated group that contains a repeat, such as (a+)+ : a pattern that can take for ever


def _plain(value):
    """Lists from JSON become tuples (the values of a pack are immutable)."""
    if isinstance(value, dict):
        return {k: _plain(v) for k, v in value.items()}
    return tuple(_plain(v) for v in value) if isinstance(value, list) else value


class JsonNichePackLoader(NichePackLoader):
    """`Docs/Niches/<folder>/pack.json`, where the folder is named `<niche>` or starts with `<niche>_`. Schema 1; a section left out takes the defaults of its class,
    so a pack lists only what its niche decides; a key that no class reads is an error naming the file (a typo would otherwise leave a rule off).

    >>> JsonNichePackLoader(Path("/repo")).load.__name__
    'load'
    """
    SCHEMA = 1
    SECTIONS = {"lint": LintSettings, "review": ReviewProfile, "subtitles": SubtitleStyle, "subtitles_portrait": SubtitleStyle, "script": ScriptTemplate, "join": JoinSettings, "assets": AssetSettings,
                "map": MapPolicy, "theme": Theme, "pacing": PacingRules}

    def __init__(self, repo_root: Path, niches: str = "Docs/Niches") -> None:
        self._repo, self._niches = Path(repo_root), niches

    def _file(self, niche: str) -> Path:
        if not niche or "/" in niche or chr(92) in niche or niche.startswith("."):
            raise VidkitError(f"`{niche}` is not a niche name", file=str(self._repo), fix="use the name in `niche` of project.json, such as AMN-8")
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
        hints = typing.get_type_hints(cls)
        for key, value in data.items():
            if not _valid(value, hints[key]):
                raise VidkitError(f"`{where}.{key}` has the wrong kind of value: {value!r}", file=str(file), fix=f"write `{key}` as {hints[key]}".replace("typing.", ""))
        try:
            return cls(**{k: _plain(v) for k, v in data.items()})
        except VidkitError as e:
            if not e.file:
                raise VidkitError(f"`{where}` is not usable: {e}", file=str(file), fix=e.fix or f"check the values of `{where}`") from e
            raise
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
        hints = typing.get_type_hints(NichePack)
        for key in ("font_family", "fonts", "sheet_step", "bed_below_db", "bed_default_db", "sfx_gain_db", "sfx_max_gain_db", "focus_height", "particle_presets", "looks", "easings", "defaults"):
            if key in data:
                if not _valid(data[key], hints[key]):
                    raise VidkitError(f"`{key}` has the wrong kind of value: {data[key]!r}", file=str(file), fix=f"write `{key}` as {hints[key]}".replace("typing.", ""))
                args[key] = _plain(data[key])
        pack = NichePack(**args, niche_dir=file.parent)
        self._ranges(pack, file)
        self._lint_ranges(pack.lint, file)
        return pack

    @staticmethod
    def _lint_ranges(lint: LintSettings, file: Path) -> None:
        """The limits of the BP-08 rules (VK-178): each must be a number that can work, and a pair must run from the lower to the higher."""
        bed, crop = lint.bed_db_range, (lint.crop_zoom_warn, lint.crop_zoom_error)
        checks = ((lint.dwell_seconds is None or lint.dwell_seconds > 0, "lint.dwell_seconds", "above 0"),
                  (0 <= lint.crop_loss_min < 1, "lint.crop_loss_min", "from 0 up to, not including, 1"),
                  ((crop[0] is None) == (crop[1] is None), "lint.crop_zoom_warn and lint.crop_zoom_error", "both written or both left out"),
                  (crop[0] is None or crop[1] is None or 1 <= crop[0] <= crop[1], "lint.crop_zoom_warn and lint.crop_zoom_error", "1 or more, warn not above error"),
                  (lint.zoom_in_share is None or 0 <= lint.zoom_in_share < 1, "lint.zoom_in_share", "from 0 up to, not including, 1"),
                  (bed is None or 0 <= bed[0] <= bed[1], "lint.bed_db_range", "two numbers of 0 or more, lowest first"),
                  (lint.bp08_level in ("warning", "error"), "lint.bp08_level", "'warning' or 'error'"),
                  (lint.safe_zone is None or _zone_ok(lint.safe_zone), "lint.safe_zone", 'top, bottom, left, right (numbers of 0 or more), or "portrait" and "landscape" each with them'))
        for ok, key, wanted in checks:
            if not ok:
                raise VidkitError(f"`{key}` must be {wanted}", file=str(file), fix=f"change `{key}` in the pack")

    @staticmethod
    def _ranges(pack: NichePack, file: Path) -> None:
        """Values that have the right kind but cannot work: a limit at or below zero, a fraction outside the frame, a pattern that does not compile or can take for ever."""
        for role, font_file in pack.fonts.items():
            if role not in FONT_ROLES:
                raise VidkitError(f"`fonts` has unknown role `{role}`", file=str(file), fix=f"use one of: {', '.join(sorted(FONT_ROLES))}")
            if not font_file or not isinstance(font_file, str):
                raise VidkitError(f"`fonts.{role}` must name a font file", file=str(file), fix=f"set `fonts.{role}` to a font file name")
        checks = ((pack.sheet_step > 0, "sheet_step", "above 0"), (0 < pack.focus_height <= 1, "focus_height", "between 0 (not included) and 1"),
                  (0 < pack.subtitles.bottom <= 1, "subtitles.bottom", "between 0 (not included) and 1"),
                  (pack.subtitles_portrait is None or 0 < pack.subtitles_portrait.bottom <= 1, "subtitles_portrait.bottom", "between 0 (not included) and 1"),
                  (pack.lint.still_seconds is None or pack.lint.still_seconds > 0, "lint.still_seconds", "above 0"),
                  (pack.lint.footage_fit in (None, "cover", "contain"), "lint.footage_fit", "'cover' or 'contain'"),
                  (pack.lint.luma_floor is None or 0 <= pack.lint.luma_floor <= 255, "lint.luma_floor", "from 0 to 255"),
                  (pack.lint.safe_area is None or (set(pack.lint.safe_area) <= {"top", "bottom", "left", "right"} and all(v >= 0 for v in pack.lint.safe_area.values())), "lint.safe_area", "top, bottom, left, right: numbers of 0 or more"),
                  (pack.lint.contrast is None or (set(pack.lint.contrast) == {"min"} and pack.lint.contrast["min"] > 0), "lint.contrast", '{"min": a number above 0}'),
                  (pack.lint.banding is None or (type(pack.lint.banding) is int and pack.lint.banding >= 2), "lint.banding", "a whole number of pixels, 2 or more"),
                  (pack.assets.max_image_bytes is None or pack.assets.max_image_bytes > 0, "assets.max_image_bytes", "above 0"),
                  (pack.join.seconds >= 0, "join.seconds", "0 or more"), (pack.bed_below_db[0] <= pack.bed_below_db[1], "bed_below_db", "two numbers from lowest to highest"),
                  (pack.bed_below_db[0] <= pack.bed_default_db <= pack.bed_below_db[1], "bed_default_db", f"between {pack.bed_below_db[0]:g} and {pack.bed_below_db[1]:g} dB"),
                  (pack.script.column >= 0, "script.column", "0 or more"),
                  (pack.pacing.longest_speech > 0 and pack.pacing.run_break > 0, "pacing.longest_speech and pacing.run_break", "above 0"),
                  (pack.pacing.syllables_per_second > 0 and pack.pacing.lead >= 0 and pack.pacing.scene_gap >= 0, "pacing.syllables_per_second, pacing.lead and pacing.scene_gap", "above 0 (rate) and 0 or more"),
                  (pack.voice.min_pause > 0, "voice.min_pause", "above 0"))
        for ok, key, wanted in checks:
            if not ok:
                raise VidkitError(f"`{key}` must be {wanted}", file=str(file), fix=f"change `{key}` in the pack")
        for key, pattern in (("script.heading", pack.script.heading), ("script.name_pattern", pack.script.name_pattern)):
            try:
                re.compile(pattern)
            except re.error as e:
                raise VidkitError(f"`{key}` is not a valid pattern: {e}", file=str(file), fix=f"fix the pattern in `{key}`") from e
            if re.search(NESTED_REPEAT, pattern):
                raise VidkitError(f"`{key}` repeats a group that already repeats, which can take for ever to match", file=str(file), fix=f"write `{key}` without a repeat inside a repeated group")
