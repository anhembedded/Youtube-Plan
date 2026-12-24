#!/usr/bin/env python3
"""Validate AMN-16 production map 348T against locked script manifest + 05b target.

No third-party libraries. Run: python3 validate_production_map.py
Exit 0 = PASS, 1 = FAIL (findings printed).
"""
import csv
import hashlib
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
BASE = HERE.parent  # long/vi/ in repo: script + 05b + voice-manifest live here
SCRIPT = BASE / "SCRIPT-REVISION-2026-12-24.md"
MANIFEST = BASE / "voice-manifest" / "voice-manifest-baseline.json"
TARGET_05B = BASE / "05b_VOICE_PRODUCTION.md"
SCRIPT_SHA = "e3945394230b6d287e453f12dd9024dd8e288fff1618413f2eb14e78243ecf15"
SCENE_RANGES = {
    1: (1, 15), 2: (16, 29), 3: (30, 42), 4: (43, 68), 5: (69, 91),
    6: (92, 112), 7: (113, 132), 8: (133, 155), 9: (156, 181),
    10: (182, 211), 11: (212, 222), 12: (223, 241), 13: (242, 247),
    14: (248, 263), 15: (264, 275), 16: (276, 286), 17: (287, 297),
    18: (298, 308), 19: (309, 318), 20: (319, 331), 21: (332, 342),
    22: (343, 348),
}
ALLOWED_DECISIONS = {
    "reuse_candidate", "adapt_candidate", "regen_candidate",
    "new_gen", "needs_inventory_match",
}
REQUIRED_FIELDS = [
    "scene_no", "scene_title", "t_id", "speaker", "text_hash", "voice_hash",
    "expected_voice_file", "pause_seconds", "word_count",
    "est_voice_seconds_150wpm", "est_total_seconds", "visual_beat_id",
    "visual_job", "shot_scale", "camera_move", "focal_subject",
    "characters_present", "character_age_state", "costume_hair_makeup",
    "props_motif", "location_time_weather_light", "anchor_refs",
    "asset_decision", "old_asset_candidate", "image_gen_brief",
    "negative_constraints", "ambience_bed", "foley", "diegetic_music",
    "score_motif", "audio_asset_need", "transition_j_l_cut",
    "subtitle_note", "qc_risk", "owner_gate", "production_owner",
]
# §4 payload may differ from §3b only by declared French phonetic (glossary §2).
PHONETIC = {"Tu es devenue très femme du monde": "Tuy e đơ-vơ-nuy tre pham đuy mông-đờ"}

fails = []


def check(cond, msg):
    if not cond:
        fails.append(msg)


def main():
    # Script baseline untouched
    check(SCRIPT.exists(), f"missing locked script {SCRIPT}")
    if SCRIPT.exists():
        sha = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
        check(sha == SCRIPT_SHA, f"script SHA changed: {sha}")

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))["entries"]
    man = {e["t_id"]: e for e in manifest}
    check(len(manifest) == 348, f"manifest entries={len(manifest)} != 348")

    csv_path = HERE / "PRODUCTION-MAP-348T.csv"
    json_path = HERE / "PRODUCTION-MAP-348T.json"
    with open(csv_path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    entries = json.loads(json_path.read_text(encoding="utf-8"))["entries"]

    check(len(rows) == 348, f"CSV rows={len(rows)} != 348")
    check(len(entries) == 348, f"JSON entries={len(entries)} != 348")
    for field in REQUIRED_FIELDS:
        check(field in rows[0], f"CSV missing field {field}")

    ids = [r["t_id"] for r in rows]
    check(ids == [f"T{i:03d}" for i in range(1, 349)],
          "CSV T ids not unique/contiguous T001-T348 in order")
    check([e["t_id"] for e in entries] == ids, "JSON T order differs from CSV")

    total_words = 0
    total_pause = 0.0
    total_est = 0.0
    beats = set()
    for r, e in zip(rows, entries):
        tid = r["t_id"]
        m = man.get(tid)
        check(m is not None, f"{tid} not in manifest")
        if m is None:
            continue
        scene = int(r["scene_no"])
        num = int(tid[1:])
        lo, hi = SCENE_RANGES[scene]
        check(lo <= num <= hi, f"{tid} scene {scene} outside range {lo}-{hi}")
        check(scene == m["scene"], f"{tid} scene {scene} != manifest {m['scene']}")
        check(r["speaker"] == m["speaker"], f"{tid} speaker mismatch")
        check(r["text_hash"] == m["text_hash"], f"{tid} text_hash mismatch")
        check(r["voice_hash"] == m["voice_hash"], f"{tid} voice_hash mismatch")
        check(r["expected_voice_file"] == m["expected_filename"],
              f"{tid} expected_voice_file mismatch")
        check(abs(float(r["pause_seconds"]) - float(m["pause_seconds"])) < 1e-9,
              f"{tid} pause mismatch")
        check(e.get("text") == m["text"], f"{tid} JSON text != manifest text")
        check(bool(r["visual_beat_id"].strip()), f"{tid} empty visual_beat_id")
        beats.add(r["visual_beat_id"])
        check(r["asset_decision"] in ALLOWED_DECISIONS,
              f"{tid} bad asset_decision {r['asset_decision']}")
        for field in ("ambience_bed", "foley", "diegetic_music",
                      "score_motif", "audio_asset_need", "image_gen_brief",
                      "anchor_refs", "qc_risk", "owner_gate"):
            check(bool(r[field].strip()), f"{tid} empty {field}")
        total_words += int(r["word_count"])
        total_pause += float(r["pause_seconds"])
        total_est += float(r["est_total_seconds"])

    check(total_words == 12636, f"total words={total_words} != 12636")
    check(abs(total_pause - 237.85) < 0.01, f"total pause={total_pause:.2f} != 237.85")
    check(abs(total_est - 5292.25) < 1.0,
          f"runtime est={total_est:.2f}s, expected ~5292.25s (88:12 @150wpm)")

    # Docs exist; no duplicate voice file in production-map
    for name in ("PRODUCTION-MAP-SUMMARY.md", "SCENE-VISUAL-PACKETS.md",
                 "PRODUCTION-WORKFLOW.md"):
        check((HERE / name).exists(), f"missing {name}")
    check(not (HERE / "05b_VOICE_PRODUCTION.md").exists(),
          "duplicate 05b in production-map (must live only at repo target)")
    check(not (HERE / "VOICE-PRODUCE.md").exists(),
          "VOICE-PRODUCE.md must not exist")

    packets = (HERE / "SCENE-VISUAL-PACKETS.md").read_text(encoding="utf-8")
    check(len(re.findall(r"^## Cảnh \d{2} ", packets, re.M)) == 22,
          "SCENE-VISUAL-PACKETS must have 22 scene packets")

    # 05b at repo target: §3b clean text + §4 payloads, 348 each
    check(TARGET_05B.exists(), f"missing 05b target {TARGET_05B}")
    if TARGET_05B.exists():
        t = TARGET_05B.read_text(encoding="utf-8")
        for marker in ("## 1. Cấu hình giọng", "### 1b.", "## 2.",
                       "## 3.", "## 3b.", "## 4.", "## 5.", "## 5a.",
                       "Reuse audit", "gen mới đủ 348/348", "không A/B reuse", "D-212",
                       "e3945394230b6d287e453f12dd9024dd8e288fff1618413f2eb14e78243ecf15"):
            check(marker in t, f"05b missing marker: {marker}")
        sec3b = t.split("## 3b.", 1)[1].split("## 4.", 1)[0]
        sec4 = t.split("## 4.", 1)[1].split("## 5.", 1)[0]
        clean = {}
        for m in re.finditer(
                r"### `(T\d{3})`\n- \*\*Beat:\*\*[^\n]*\n- \*\*Người nói:\*\* ([^\n]*)\n"
                r"- \*\*Lời:\*\* ([^\n]*)\n- \*\*Tệp:\*\* `([^`]*)`", sec3b):
            clean[m.group(1)] = (m.group(2).strip(), m.group(3), m.group(4))
        check(len(clean) == 348, f"05b §3b entries={len(clean)} != 348")
        payload = {}
        for m in re.finditer(
                r"\*\*`(T\d{3})`\*\* \(([^)]*)\) -> `([^`]*)`[^\n]*\n```text\n(.*?)\n```",
                sec4, re.S):
            payload[m.group(1)] = (m.group(2).strip(), m.group(3), m.group(4))
        check(len(payload) == 348, f"05b §4 entries={len(payload)} != 348")
        for tid, m in man.items():
            if tid in clean:
                sp, text, fname = clean[tid]
                check(sp == m["speaker"], f"05b §3b {tid} speaker mismatch")
                check(text == m["text"], f"05b §3b {tid} text != manifest")
                check(fname == m["expected_filename"],
                      f"05b §3b {tid} filename mismatch")
            if tid in payload:
                sp, fname, body = payload[tid]
                check(sp == m["speaker"], f"05b §4 {tid} speaker mismatch")
                check(fname == m["expected_filename"],
                      f"05b §4 {tid} filename not basename expected file")
                body_clean = re.sub(r"^\[[a-z]+\]\s*", "", body.strip())
                expected = m["text"]
                for orig, phon in PHONETIC.items():
                    expected = expected.replace(orig, phon)
                check(body_clean == expected,
                      f"05b §4 {tid} payload drift after tag/phonetic strip")

    print(f"rows=348 beats={len(beats)} words={total_words} "
          f"pause={total_pause:.2f}s runtime_est={total_est:.2f}s "
          f"({int(total_est//60)}:{int(round(total_est%60)):02d} @150wpm)")
    if fails:
        print(f"FAIL ({len(fails)} finding(s))")
        for f in fails[:50]:
            print(" -", f)
        return 1
    print("PASS production map + 05b target consistent with locked manifest")
    return 0


if __name__ == "__main__":
    sys.exit(main())
