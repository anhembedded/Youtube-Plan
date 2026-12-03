"""Disk-backed Character Bundle loader for `vidkit.assets` (VK-160)."""
from __future__ import annotations

import json
from pathlib import Path

from vidkit.comic import (
    CharacterBundle,
    CharacterBundleSource,
    CharacterProfile,
    ComicError,
    SignatureFxPreset,
)

__all__ = ["FileCharacterBundleSource"]


def _read_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ComicError(f"cannot read bundle JSON ({exc})", file=str(path), fix="verify JSON file exists and is valid UTF-8") from exc


def _parse_bundle(char_dir: Path) -> CharacterBundle:
    prof_raw = _read_json(char_dir / "profile.json")
    voice_raw = _read_json(char_dir / "voice.json")
    fx_raw = _read_json(char_dir / "signature_fx.json")
    if not isinstance(prof_raw, dict) or not isinstance(voice_raw, dict) or not isinstance(fx_raw, list):
        raise ComicError("invalid CharacterBundle JSON structure", file=str(char_dir), fix="check profile.json, voice.json, signature_fx.json types")
    try:
        palette = tuple((str(k), (int(v[0]), int(v[1]), int(v[2]))) for k, v in prof_raw.get("palette", {}).items())
        plates = tuple(char_dir / p for p in prof_raw.get("ref_plates", []))
        profile = CharacterProfile(
            char_id=str(prof_raw["char_id"]),
            display_name=str(prof_raw["display_name"]),
            height_cm=float(prof_raw["height_cm"]),
            heads_tall=float(prof_raw["heads_tall"]),
            footwear_cm=float(prof_raw.get("footwear_cm", 0.0)),
            palette=palette,
            voice_preset=str(voice_raw["voice_preset"]),
            ref_plate_paths=plates,
        )
        presets = tuple(
            SignatureFxPreset(
                name=str(item["name"]),
                kind=item["kind"],
                params=tuple((str(k), v) for k, v in item.get("params", {}).items()),
            )
            for item in fx_raw
        )
        manpu = tuple((str(k), char_dir / str(v)) for k, v in prof_raw.get("manpu_assets", {}).items())
        return CharacterBundle(schema_version=str(prof_raw.get("schema_version", "1.0")), profile=profile, signature_fx=presets, manpu_assets=manpu)
    except (KeyError, TypeError, IndexError, ValueError) as exc:
        raise ComicError(
            f"invalid CharacterBundle field ({exc})",
            file=str(char_dir),
            fix="verify required keys and types in profile.json, voice.json, and signature_fx.json",
        ) from exc


class FileCharacterBundleSource(CharacterBundleSource):
    """Reads `CharacterBundle` directories (`profile.json`, `voice.json`, `signature_fx.json`, `ref_plates/`) from disk.

    >>> from pathlib import Path
    >>> FileCharacterBundleSource(Path('.')).list_ids()
    ()
    """

    def __init__(self, root: Path) -> None:
        self._root = Path(root)

    def list_ids(self) -> tuple[str, ...]:
        if not self._root.is_dir():
            return ()
        return tuple(sorted(p.name for p in self._root.iterdir() if p.is_dir() and (p / "profile.json").is_file()))

    def load(self, character_id: str) -> CharacterBundle:
        char_dir = self._root / character_id
        if not char_dir.is_dir():
            raise ComicError(f"character bundle '{character_id}' not found", file=str(char_dir), fix="create character bundle directory or check char_id")
        return _parse_bundle(char_dir)
