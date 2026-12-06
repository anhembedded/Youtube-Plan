"""Validate AMN-15 character asset layout, naming conventions, RGBA sprites, and size limits."""
from __future__ import annotations

from pathlib import Path
import re
import sys

from PIL import Image

CHARS_DIR = Path(__file__).resolve().parent
CHANNEL_DIR = CHARS_DIR.parent
CAST_DIR = CHANNEL_DIR / "visual-references" / "cast"
SAMPLES_DIR = CHANNEL_DIR / "visual-references" / "samples"

CHARACTER_IDS = ("gemma", "cap", "rio", "leo", "archer", "libby")
REQUIRED_SUBDIRS = ("dossier", "outfits", "sprites", "ref_plates")
REQUIRED_JSONS = ("profile.json", "voice.json", "signature_fx.json")
MAX_BYTES = 50 * 1024 * 1024

CAST_RE = re.compile(r"^cast_\d{2}_[a-z0-9][a-z0-9.-]*\.(png|jpg)$")


def _check_character(cid: str, errors: list[str]) -> int:
    cdir = CHARS_DIR / cid
    if not cdir.is_dir():
        errors.append(f"Missing character directory: characters/{cid}")
        return 0
    for jf in REQUIRED_JSONS:
        if not (cdir / jf).is_file():
            errors.append(f"Missing required JSON: characters/{cid}/{jf}")
    patterns = {
        "dossier": re.compile(rf"^{cid}_dossier_[a-z0-9][a-z0-9-]*\.(jpg|png)$"),
        "outfits": re.compile(rf"^{cid}_outfit_[a-z0-9][a-z0-9-]*\.(jpg|png)$"),
        "ref_plates": re.compile(rf"^{cid}_plate_[a-z0-9][a-z0-9-]*\.(jpg|png)$"),
        "sprites": re.compile(rf"^(?:norm_)?{cid}_[a-z0-9_]+\.(png|jpg)$"),
    }
    if (cdir / "kits").is_dir():
        patterns["kits"] = re.compile(rf"^{cid}_[a-z0-9_]+\.png$")
    count = 0
    for sub in list(REQUIRED_SUBDIRS) + (["kits"] if (cdir / "kits").is_dir() else []):
        sdir = cdir / sub
        if not sdir.is_dir():
            errors.append(f"Missing subdir: characters/{cid}/{sub}")
            continue
        pat = patterns[sub]
        for p in sorted(sdir.iterdir()):
            if p.name == ".gitkeep":
                continue
            if not p.is_file():
                errors.append(f"Unexpected non-file entry: {p.relative_to(CHANNEL_DIR)}")
                continue
            count += 1
            if p.stat().st_size > MAX_BYTES:
                errors.append(f"File exceeds 50 MiB (D-028): {p.relative_to(CHANNEL_DIR)}")
            if not pat.match(p.name):
                errors.append(f"Invalid filename for {sub}/: {p.relative_to(CHANNEL_DIR)} (expected {pat.pattern})")
            if sub == "sprites" and p.suffix.lower() == ".png":
                with Image.open(p) as im:
                    if im.mode != "RGBA":
                        errors.append(f"Sprite PNG must be RGBA: {p.relative_to(CHANNEL_DIR)} (got {im.mode})")
    if not any(p.name != ".gitkeep" for p in (cdir / "dossier").iterdir()):
        errors.append(f"Empty dossier/: characters/{cid}/dossier needs at least <id>_dossier_main.jpg")
    return count


def main() -> int:
    errors: list[str] = []
    total = 0
    for cid in CHARACTER_IDS:
        total += _check_character(cid, errors)

    if not CAST_DIR.is_dir():
        errors.append("Missing shared cast directory: visual-references/cast/")
    else:
        for p in sorted(CAST_DIR.iterdir()):
            if p.name == ".gitkeep":
                continue
            total += 1
            if p.stat().st_size > MAX_BYTES:
                errors.append(f"File exceeds 50 MiB (D-028): {p.relative_to(CHANNEL_DIR)}")
            if not CAST_RE.match(p.name):
                errors.append(f"Invalid shared cast filename: {p.relative_to(CHANNEL_DIR)} (expected {CAST_RE.pattern})")

    if SAMPLES_DIR.is_dir():
        for p in sorted(SAMPLES_DIR.iterdir()):
            if p.name.startswith(("chr-", "char-profile-")):
                errors.append(f"Unfiled character/cast asset left in samples/: {p.name}")

    if errors:
        print(f"FAILED: {len(errors)} character asset issue(s):")
        for err in errors:
            print(f"  - {err}")
        return 1
    print(f"OK: {len(CHARACTER_IDS)} character profiles & {total} assets validated cleanly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
