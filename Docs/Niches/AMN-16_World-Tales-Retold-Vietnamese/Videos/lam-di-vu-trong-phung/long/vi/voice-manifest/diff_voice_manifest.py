#!/usr/bin/env python3
"""Parse the Làm Đĩ script revision and diff VOICE lines against a baseline manifest.

No third-party dependencies. A line is regenerated when its speaker/delivery label
or normalized text changes. Pause-only and image/sound-direction changes do not
require voice regeneration.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

BASELINE_DATE = "2026-12-24"
SOURCE_SCRIPT = "SCRIPT-REVISION-2026-12-24.md"
SCENE_RE = re.compile(r"^##\s+Cảnh\s+(\d+)\b")
VOICE_RE = re.compile(
    r"^- \*\*(T\d{3}) · (.+?) · nghỉ ([0-9]+(?:[.,][0-9]+)?) s\*\*\s*\n\s*> (.*)$",
    re.MULTILINE,
)
FIELDS = [
    "scene", "t_id", "speaker", "text", "pause_seconds", "text_hash",
    "voice_hash", "expected_filename", "status", "voice_cast", "model",
    "settings", "manual_regen", "source_script", "baseline_date",
]


def normalize_text(text: str) -> str:
    """Unicode NFC + collapsed whitespace; punctuation and case are preserved."""
    return " ".join(unicodedata.normalize("NFC", text).split())


def normalize_speaker(speaker: str) -> str:
    return " ".join(unicodedata.normalize("NFC", speaker).split())


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def speaker_slug(speaker: str) -> str:
    text = normalize_speaker(speaker).replace("Đ", "D").replace("đ", "d")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_").upper()
    return text or "UNKNOWN"


def make_entry(scene: int, t_id: str, speaker: str, pause: float, text: str) -> dict:
    speaker = normalize_speaker(speaker)
    normalized = normalize_text(text)
    text_hash = sha256_text(normalized)
    # Speaker includes delivery labels such as "HUYỀN · ĐỌC NHẬT KÝ".
    # Pause is deliberately excluded: changing pause only changes the timeline.
    voice_hash = sha256_text(f"{speaker}\n{normalized}")
    return {
        "scene": scene,
        "t_id": t_id,
        "speaker": speaker,
        "text": text,
        "pause_seconds": pause,
        "text_hash": text_hash,
        "voice_hash": voice_hash,
        "expected_filename": f"{t_id}_{speaker_slug(speaker)}_{voice_hash[:12]}.wav",
        "status": "pending_gen",
        "voice_cast": "unassigned",
        "model": "unassigned",
        "settings": "unassigned",
        "manual_regen": False,
        "source_script": SOURCE_SCRIPT,
        "baseline_date": BASELINE_DATE,
    }


def parse_script(path: Path) -> list[dict]:
    content = path.read_text(encoding="utf-8")
    scene_by_offset: list[tuple[int, int]] = []
    for match in re.finditer(r"^##\s+Cảnh\s+(\d+)\b.*$", content, re.MULTILINE):
        scene_by_offset.append((match.start(), int(match.group(1))))

    entries: list[dict] = []
    for match in VOICE_RE.finditer(content):
        scene = 0
        for offset, scene_number in scene_by_offset:
            if offset > match.start():
                break
            scene = scene_number
        t_id, speaker, pause, text = match.groups()
        entries.append(
            make_entry(scene, t_id, speaker, float(pause.replace(",", ".")), text.strip())
        )
    return entries


def load_baseline(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return data.get("entries", [])
    if isinstance(data, list):
        return data
    raise ValueError(f"Unsupported baseline format: {path}")


def write_manifest(entries: list[dict], directory: Path) -> tuple[Path, Path]:
    directory.mkdir(parents=True, exist_ok=True)
    json_path = directory / "voice-manifest-baseline.json"
    csv_path = directory / "voice-manifest-baseline.csv"
    payload = {
        "source_script": SOURCE_SCRIPT,
        "baseline_date": BASELINE_DATE,
        "hash_rules": {
            "text_hash": "SHA-256 of Unicode-NFC text with whitespace collapsed; punctuation and case preserved",
            "voice_hash": "SHA-256 of normalized speaker/delivery label + newline + normalized text; pause_seconds excluded",
        },
        "entries": entries,
    }
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows({field: entry.get(field, "") for field in FIELDS} for entry in entries)
    return json_path, csv_path


def diff_entries(baseline: list[dict], current: list[dict]) -> tuple[list[dict], dict]:
    old = {entry["t_id"]: entry for entry in baseline}
    new = {entry["t_id"]: entry for entry in current}
    rows: list[dict] = []
    counts = {
        "unchanged": 0,
        "text_changed": 0,
        "speaker_changed": 0,
        "added": 0,
        "removed": 0,
        "pause_only_changed": 0,
        "needs_regen": 0,
    }

    for t_id in sorted(set(old) | set(new), key=lambda value: int(value[1:])):
        before = old.get(t_id)
        after = new.get(t_id)
        if before is None:
            change = "added"
            needs_regen = True
            counts["added"] += 1
        elif after is None:
            change = "removed"
            needs_regen = False
            counts["removed"] += 1
        else:
            changes = []
            if normalize_speaker(str(before.get("speaker", ""))) != after["speaker"]:
                changes.append("speaker_changed")
                counts["speaker_changed"] += 1
            if before.get("text_hash") != after["text_hash"]:
                changes.append("text_changed")
                counts["text_changed"] += 1
            pause_changed = float(before.get("pause_seconds", 0)) != float(after["pause_seconds"])
            manual = bool(before.get("manual_regen")) or bool(after.get("manual_regen"))
            if manual:
                changes.append("manual_regen")
            if not changes and pause_changed:
                change = "pause_only_changed"
                counts["pause_only_changed"] += 1
                needs_regen = False
            elif not changes:
                change = "unchanged"
                counts["unchanged"] += 1
                needs_regen = False
            else:
                change = "+".join(changes)
                needs_regen = True
        if needs_regen:
            counts["needs_regen"] += 1
        rows.append(
            {
                "t_id": t_id,
                "scene": (after or before).get("scene", ""),
                "change": change,
                "needs_regen": needs_regen,
                "old_speaker": before.get("speaker", "") if before else "",
                "new_speaker": after.get("speaker", "") if after else "",
                "old_pause_seconds": before.get("pause_seconds", "") if before else "",
                "new_pause_seconds": after.get("pause_seconds", "") if after else "",
                "old_text_hash": before.get("text_hash", "") if before else "",
                "new_text_hash": after.get("text_hash", "") if after else "",
                "expected_filename": after.get("expected_filename", "") if after else "",
                "text": after.get("text", "") if after else before.get("text", ""),
            }
        )
    return rows, counts


def print_table(rows: list[dict], counts: dict, show_unchanged: bool) -> None:
    print("Summary: " + ", ".join(f"{key}={value}" for key, value in counts.items()))
    visible = rows if show_unchanged else [row for row in rows if row["change"] != "unchanged"]
    if not visible:
        print("No changed lines.")
        return
    print(f"{'T':<6} {'Scene':<6} {'Change':<32} {'Regen':<6} Expected filename")
    for row in visible:
        print(
            f"{row['t_id']:<6} {str(row['scene']):<6} {row['change']:<32} "
            f"{'YES' if row['needs_regen'] else 'no':<6} {row['expected_filename']}"
        )


def main(argv: list[str] | None = None) -> int:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(
        description="Diff Làm Đĩ VOICE lines against the baseline manifest and list lines needing regeneration."
    )
    parser.add_argument(
        "--script",
        type=Path,
        default=here.parent / SOURCE_SCRIPT,
        help=f"Script revision to parse (default: ../{SOURCE_SCRIPT})",
    )
    parser.add_argument(
        "--baseline",
        type=Path,
        default=here / "voice-manifest-baseline.json",
        help="Baseline JSON manifest (default: voice-manifest-baseline.json beside this script)",
    )
    parser.add_argument("--format", choices=("table", "json", "csv"), default="table")
    parser.add_argument("--output", type=Path, help="Write JSON/CSV diff to this path instead of stdout")
    parser.add_argument("--show-unchanged", action="store_true", help="Include unchanged rows in table output")
    parser.add_argument(
        "--write-baseline-dir",
        type=Path,
        help="Generate voice-manifest-baseline.json/.csv in this directory from --script, then exit",
    )
    args = parser.parse_args(argv)

    current = parse_script(args.script)
    if args.write_baseline_dir:
        json_path, csv_path = write_manifest(current, args.write_baseline_dir)
        print(f"Wrote {len(current)} entries: {json_path} and {csv_path}")
        return 0

    baseline = load_baseline(args.baseline)
    rows, counts = diff_entries(baseline, current)
    if args.format == "table":
        print_table(rows, counts, args.show_unchanged)
        return 0

    if args.format == "json":
        rendered = json.dumps({"summary": counts, "rows": rows}, ensure_ascii=False, indent=2) + "\n"
    else:
        from io import StringIO

        buffer = StringIO()
        writer = csv.DictWriter(buffer, fieldnames=list(rows[0].keys()) if rows else ["t_id"])
        writer.writeheader()
        writer.writerows(rows)
        rendered = buffer.getvalue()

    if args.output:
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Wrote diff to {args.output}: " + ", ".join(f"{k}={v}" for k, v in counts.items()))
    else:
        sys.stdout.write(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
