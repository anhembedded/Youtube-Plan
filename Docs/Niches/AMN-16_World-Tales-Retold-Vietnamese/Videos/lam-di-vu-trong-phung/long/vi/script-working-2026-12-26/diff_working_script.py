#!/usr/bin/env python3
"""Diff Làm Đĩ working script against pre-external and locked-voice baselines.

Outputs:
- SCRIPT-WORKING-CHANGE-LEDGER.csv  (one row per T)
- SCRIPT-WORKING-CHANGE-SUMMARY.md  (counts + T lists)

Voice reuse rule: exact speaker + exact VOICE text vs locked script whose
348 WAVs already exist. Pause-only changes do not require voice regen.
Image rule is deliberately conservative: changed T = REVIEW, not auto-gen.
"""
import csv
import hashlib
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent
FILES = {
    "pre": BASE / "SCRIPT-REVISION-PRE-EXTERNAL-AUDIT-2026-12-24.md",
    "working": BASE / "SCRIPT-WORKING-FROM-PRE-EXTERNAL-2026-12-25.md",
    "locked": BASE / "SCRIPT-REVISION-2026-12-24.md",
}
SCENE_RE = re.compile(r"^## Cảnh (\d+) — (.+)$")
HEAD_RE = re.compile(r"^- \*\*(T\d+(?:\.\d+)?) · (.+?) · (?:\[[^\]]+\] · )?nghỉ ([0-9]+,[0-9]+) s\*\*$")
DIR_RE = re.compile(r"^\[HÌNH/ÂM — KHÔNG ĐỌC:.*\]$")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def parse(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    scene_no, scene_title = "", ""
    items, directions = {}, {}
    i = 0
    while i < len(lines):
        line = lines[i]
        m = SCENE_RE.match(line)
        if m:
            scene_no, scene_title = m.group(1), m.group(2)
            directions.setdefault(scene_no, [])
        elif DIR_RE.match(line.strip()):
            directions.setdefault(scene_no, []).append(line.strip())
        else:
            h = HEAD_RE.match(line)
            if h:
                tid, speaker, pause = h.group(1), h.group(2).strip(), h.group(3)
                quote = []
                i += 1
                while i < len(lines) and lines[i].lstrip().startswith(">"):
                    quote.append(re.sub(r"^\s*>\s?", "", lines[i]).strip())
                    i += 1
                text = " ".join(x for x in quote if x).strip()
                items[tid] = {
                    "scene": scene_no,
                    "scene_title": scene_title,
                    "speaker": speaker,
                    "pause": pause,
                    "text": text,
                    "words": len(text.split()),
                    "voice_hash": sha(speaker + "\n" + text),
                    "text_hash": sha(text),
                }
                continue
        i += 1
    dir_hash = {s: sha("\n".join(v)) for s, v in directions.items()}
    return items, dir_hash


def main():
    parsed = {k: parse(p) for k, p in FILES.items()}
    pre, pre_dir = parsed["pre"]
    work, work_dir = parsed["working"]
    locked, locked_dir = parsed["locked"]
    all_t = sorted(set(pre) | set(work) | set(locked), key=lambda x: tuple(int(v) for v in x[1:].split('.')))
    rows = []
    for tid in all_t:
        p, w, l = pre.get(tid), work.get(tid), locked.get(tid)
        if w is None:
            owner_status = "DELETED_FROM_WORKING"
        elif p is None:
            owner_status = "ADDED_IN_WORKING"
        elif w["voice_hash"] == p["voice_hash"] and w["pause"] == p["pause"]:
            owner_status = "UNCHANGED_FROM_PRE"
        elif w["voice_hash"] == p["voice_hash"]:
            owner_status = "OWNER_PAUSE_ONLY"
        else:
            owner_status = "OWNER_EDITED"

        if w is None:
            voice_action = "DELETE_OR_UNUSED"
            image_action = "REVIEW_DELETED_T"
        elif l is None:
            voice_action = "GEN_NEW_T"
            image_action = "REVIEW_NEW_T"
        elif w["voice_hash"] == l["voice_hash"]:
            voice_action = "REUSE_LOCKED_WAV" if w["pause"] == l["pause"] else "REUSE_WAV_RETIME_PAUSE"
            image_action = "KEEP"
        else:
            voice_action = "REGEN_VOICE"
            if w["speaker"] != l["speaker"]:
                image_action = "REVIEW_SPEAKER_CHANGED"
            elif l["words"] and abs(w["words"] - l["words"]) / l["words"] > 0.25:
                image_action = "REVIEW_DURATION_CHANGED"
            else:
                image_action = "REVIEW_TEXT_CHANGED"

        rows.append({
            "t": tid,
            "scene": (w or p or l)["scene"],
            "scene_title": (w or p or l)["scene_title"],
            "speaker_pre": p["speaker"] if p else "",
            "speaker_working": w["speaker"] if w else "",
            "speaker_locked_voice": l["speaker"] if l else "",
            "pause_pre": p["pause"] if p else "",
            "pause_working": w["pause"] if w else "",
            "pause_locked": l["pause"] if l else "",
            "words_pre": p["words"] if p else "",
            "words_working": w["words"] if w else "",
            "words_locked": l["words"] if l else "",
            "owner_status_vs_pre": owner_status,
            "voice_action_vs_locked_wav": voice_action,
            "image_action_vs_locked_storyboard": image_action,
            "hash_pre": p["voice_hash"][:12] if p else "",
            "hash_working": w["voice_hash"][:12] if w else "",
            "hash_locked": l["voice_hash"][:12] if l else "",
            "text_working": w["text"] if w else "",
            "text_locked_voice": l["text"] if l else "",
            "owner_note": "",
        })

    ledger = BASE / "SCRIPT-WORKING-CHANGE-LEDGER.csv"
    with ledger.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    def ts(pred):
        return [r["t"] for r in rows if pred(r)]

    owner_edited = ts(lambda r: r["owner_status_vs_pre"] in ("OWNER_EDITED", "ADDED_IN_WORKING", "DELETED_FROM_WORKING"))
    owner_pause = ts(lambda r: r["owner_status_vs_pre"] == "OWNER_PAUSE_ONLY")
    reuse = ts(lambda r: r["voice_action_vs_locked_wav"].startswith("REUSE"))
    regen = ts(lambda r: r["voice_action_vs_locked_wav"] in ("REGEN_VOICE", "GEN_NEW_T"))
    image_review = ts(lambda r: r["image_action_vs_locked_storyboard"].startswith("REVIEW"))
    dir_changed_pre = sorted(s for s in set(pre_dir) | set(work_dir) if pre_dir.get(s) != work_dir.get(s))
    dir_changed_locked = sorted(s for s in set(locked_dir) | set(work_dir) if locked_dir.get(s) != work_dir.get(s))

    def fmt(lst):
        return ", ".join(lst) if lst else "—"

    summary = BASE / "SCRIPT-WORKING-CHANGE-SUMMARY.md"
    summary.write_text(f"""# Làm Đĩ — Working script change summary

- **Pre-external baseline:** `SCRIPT-REVISION-PRE-EXTERNAL-AUDIT-2026-12-24.md`
- **Working:** `SCRIPT-WORKING-FROM-PRE-EXTERNAL-2026-12-25.md`
- **Locked voice baseline:** `SCRIPT-REVISION-2026-12-24.md` (348 WAV đã gen theo bản này)
- **Ledger chi tiết:** `SCRIPT-WORKING-CHANGE-LEDGER.csv`

## Số đếm hiện tại

- Tổng T trong ledger: **{len(rows)}**
- Owner đã sửa text/speaker so với pre-external: **{len(owner_edited)} T**
- Owner chỉ sửa pause so với pre-external: **{len(owner_pause)} T**
- Voice dùng lại WAV locked được: **{len(reuse)} T**
- Voice phải gen mới/gen lại so với WAV locked: **{len(regen)} T**
- Hình/storyboard cần review vì T khác bản locked: **{len(image_review)} T** (review không đồng nghĩa gen lại)
- Cảnh có block hình/âm khác pre-external: **{fmt(dir_changed_pre)}**
- Cảnh có block hình/âm khác locked storyboard baseline: **{fmt(dir_changed_locked)}**

## Danh sách T

### Owner đã sửa so với pre-external
{fmt(owner_edited)}

### Owner chỉ sửa pause
{fmt(owner_pause)}

### Voice gen mới/gen lại
{fmt(regen)}

### Voice dùng lại
{fmt(reuse)}

### Hình cần review
{fmt(image_review)}
""", encoding="utf-8")
    print(f"rows={len(rows)} owner_edited={len(owner_edited)} owner_pause={len(owner_pause)} reuse={len(reuse)} regen={len(regen)} image_review={len(image_review)}")
    print(ledger)
    print(summary)


if __name__ == "__main__":
    main()
