#!/usr/bin/env python3
"""Validate script <-> CLEAN <-> EXPRESSIVE_TAGGED parity in 05b_VOICE_PRODUCTION.md.

Checks what strip_voice_tags.py alone does not:
1. Unique, ordered T-IDs and audio filenames in §3b (CLEAN baseline table).
2. 1:1 ID, filename, and spoken-text parity between §3b and §4 ```text``` blocks
   (0 tags and 0 SSML/<break> in §4 when dual-profile §4b exists or --clean-sec4).
3. When §4b ```tsv``` blocks (EXPRESSIVE_TAGGED) exist (or --require-expressive):
   - 1:1 ID parity and order match against §3b and §4.
   - Zero BANNED_TAGS (imported from strip_voice_tags) anywhere in §3b, §4, or §4b.
   - Zero forbidden SSML (<break ...>) or fake pause tags ([pause ...]) in TTS payloads.
   - Optional strict Audio Tag allowlist (--allow="tag1,tag2,...").
   - Exact wording parity: stripping [...] tags from §4b yields the exact normalized §3b/§4 text.
   - Tag-saturation check (--max-tag-ratio, e.g., 0.85 prevents mechanical tagging of every line).
4. Optional --script 05_SCRIPT.md comparison verifying narration lines align with 05b CLEAN copy.

Usage:
    python3 .github/scripts/check_voice_sync.py <05b_VOICE_PRODUCTION.md> [options]
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import unicodedata
from collections import Counter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from strip_voice_tags import BANNED_TAGS, parse_allow_arg, strip_all_tags, strip_tags, tags_outside  # noqa: E402
from voice_line_ids import VOICE_LINE_ID  # noqa: E402

FORBIDDEN_SSML = re.compile(r"<\s*break\b|\[(?:pause|nghỉ)[^\]]*\]", re.IGNORECASE)
TAG_RE = re.compile(r"\[\s*([^\]\n]+?)\s*\]")

# §3b table rows: | `T01` ... | beat | speaker | clean text | `file.wav` | cue |
SEC3B_ROW_RE = re.compile(
    rf"^\|\s*`({VOICE_LINE_ID})`(?:\s*\([^)]+\))?\s*\|[^|]*\|[^|]*\|([^|]+)\|\s*`([^`]+)`\s*\|",
    re.MULTILINE,
)

# §3b as sections (tables_to_sections.py): "#### `T01`" then bullets "- **Lời:** text" and "- **Tệp:** `file.wav`"
SEC3B_HEAD_RE = re.compile(rf"^#{{3,6}}\s+`({VOICE_LINE_ID})`(?:\s*\([^)]+\))?\s*$", re.MULTILINE)
SEC3B_TEXT_RE = re.compile(r"^-\s+\*\*L\u1eddi:\*\*[ \t]*(.*)$", re.MULTILINE)
SEC3B_FILE_RE = re.compile(r"^-\s+\*\*T\u1ec7p:\*\*[ \t]*`([^`]+)`", re.MULTILINE)

# §4 clean ```text blocks
SEC4_BLOCK_RE = re.compile(
    rf"\*\*`({VOICE_LINE_ID})`\*\*[^\n]*?->\s*`([^`]+)`[^\n]*\n```text\n(.*?)\n```",
    re.DOTALL,
)

NARRATION_QUOTE_RE = re.compile(
    r"^[ \t]*-[ \t]*\*\*(?:Lời dẫn|Narration)[^\n]*\n((?:[ \t]*>[^\n]*(?:\n|$))+)",
    re.MULTILINE,
)

EVIDENCE_TAG_RE = re.compile(r"\[(?:F|I|H|U|E)-\d+(?:[a-z])?(?:\s*,\s*(?:F|I|H|U|E)-\d+(?:[a-z])?)*\]")


def _norm_spaces(text: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", text)).strip()


def _extract_section(text: str, heading_pattern: str) -> str:
    m = re.search(heading_pattern, text, re.MULTILINE)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^##\s+\d+", rest, re.MULTILINE)
    return rest[:nxt.start()] if nxt else rest


def parse_05b_sections(text: str) -> dict:
    """Parse §3b, §4, and §4b (tsv) from a 05b_VOICE_PRODUCTION.md document."""
    sec3b_txt = _extract_section(text, r"^##\s+3b\.")
    sec4_txt = _extract_section(text, r"^##\s+4\.")
    sec4b_txt = _extract_section(text, r"^##\s+4b\.")

    sec3b = []
    for m in SEC3B_ROW_RE.finditer(sec3b_txt):
        sec3b.append({
            "tid": m.group(1),
            "text": _norm_spaces(m.group(2)),
            "file": m.group(3).strip(),
        })
    if not sec3b:   # section form: one sub-section per sentence
        heads = list(SEC3B_HEAD_RE.finditer(sec3b_txt))
        for k, h in enumerate(heads):
            end = heads[k + 1].start() if k + 1 < len(heads) else len(sec3b_txt)
            nxt = re.search(r"^#{1,6}\s", sec3b_txt[h.end():end], re.MULTILINE)
            block = sec3b_txt[h.end():h.end() + nxt.start()] if nxt else sec3b_txt[h.end():end]
            mt, mf = SEC3B_TEXT_RE.search(block), SEC3B_FILE_RE.search(block)
            if mt and mf:
                sec3b.append({"tid": h.group(1), "text": _norm_spaces(mt.group(1)), "file": mf.group(1).strip()})

    sec4 = []
    for m in SEC4_BLOCK_RE.finditer(sec4_txt):
        sec4.append({
            "tid": m.group(1),
            "file": m.group(2).strip(),
            "text": _norm_spaces(m.group(3)),
        })

    sec4b = []
    for blk in re.findall(r"```tsv\n(.*?)\n```", sec4b_txt, re.DOTALL):
        for raw in blk.splitlines():
            line = raw.strip()
            if not line or line.lower().startswith("id\t"):
                continue
            if "\t" in line:
                tid, payload = line.split("\t", 1)
                tid = tid.strip()
                if re.fullmatch(VOICE_LINE_ID, tid):
                    sec4b.append({
                        "tid": tid,
                        "text": _norm_spaces(payload),
                    })

    return {"sec3b": sec3b, "sec4": sec4, "sec4b": sec4b}


def _strip_all_square_tags(text: str) -> str:
    cleaned, _ = strip_all_tags(text)
    return _norm_spaces(cleaned)


def _norm_for_script_compare(text: str) -> str:
    t = unicodedata.normalize("NFC", text)
    t = EVIDENCE_TAG_RE.sub(" ", t)
    t = TAG_RE.sub(" ", t)
    t = t.replace("«", " ").replace("»", " ").replace("“", " ").replace("”", " ")
    t = re.sub(r"[*_`\"'’—–\-.,:;!?…()/\[\]]", " ", t)
    # Collapse digits so spelled-out numbers (e.g. 1709 -> một nghìn bảy trăm...) can be compared softly
    return _norm_spaces(t).lower()


def _extract_script_narration(script_text: str) -> str:
    quotes = NARRATION_QUOTE_RE.findall(script_text)
    if not quotes:
        return ""
    lines = []
    for blk in quotes:
        for raw in blk.splitlines():
            line = re.sub(r"^[ \t]*>[ \t]?", "", raw).strip()
            if line:
                lines.append(line)
    return " ".join(lines)


def _check_unique(rows: list[dict], label: str, errors: list[str], check_files: bool = False) -> list[str]:
    ids = [r["tid"] for r in rows]
    dup_ids = [k for k, v in Counter(ids).items() if v > 1]
    if dup_ids:
        errors.append(f"{label}: duplicate T-ID(s): {', '.join(dup_ids)}")
    if check_files:
        files = [r["file"] for r in rows]
        dup_f = [k for k, v in Counter(files).items() if v > 1]
        if dup_f:
            errors.append(f"{label}: duplicate audio filename(s): {', '.join(dup_f)}")
    return ids


def _check_tagged_rows(
    rows: list[dict],
    label: str,
    allow: list[str] | None,
    errors: list[str],
    require_clean: bool = False,
) -> int:
    """Validate SSML, banned tags, allowlist, and return count of tagged rows."""
    tagged_count = 0
    for r in rows:
        tid = r["tid"]
        payload = r["text"]
        if FORBIDDEN_SSML.search(payload):
            errors.append(f"{label} {tid}: forbidden SSML/<break>/[pause] found")
        _, banned_found = strip_tags(payload, BANNED_TAGS)
        if banned_found:
            errors.append(f"{label} {tid}: banned tag(s) {dict(banned_found)}")
        has_tag = bool(TAG_RE.search(payload))
        if has_tag:
            tagged_count += 1
        if require_clean and has_tag:
            errors.append(f"{label} {tid}: bracket tag found inside CLEAN {label} block")
        elif (not require_clean) and allow is not None:
            extra = tags_outside(payload, allow)
            if extra:
                errors.append(f"{label} {tid}: tag(s) outside allowlist: {dict(extra)}")
    return tagged_count


def _check_script_parity(script_text: str, clean_texts: list[str], baseline_label: str, errors: list[str]) -> int:
    """Verify non-digit spoken wording parity between 05_SCRIPT.md and 05b clean text."""
    narr = _extract_script_narration(script_text)
    if not narr:
        errors.append("--script: 0 `Lời dẫn` / `Narration` quoted blocks found in 05_SCRIPT.md")
        return 0

    def non_digit_words(s: str) -> list[str]:
        return [w for w in _norm_for_script_compare(s).split() if not w.isdigit()]

    w_script = non_digit_words(narr)
    w_clean = non_digit_words(" ".join(clean_texts))
    if w_script == w_clean:
        return 0

    digits_in_script = len(re.findall(r"\b\d+\b", EVIDENCE_TAG_RE.sub(" ", narr)))
    if digits_in_script == 0:
        pos = next((i for i, (a, b) in enumerate(zip(w_script, w_clean)) if a != b), min(len(w_script), len(w_clean)))
        ctx_s = " ".join(w_script[max(0, pos - 3):pos + 5])
        ctx_c = " ".join(w_clean[max(0, pos - 3):pos + 5])
        errors.append(f"05_SCRIPT vs {baseline_label} wording mismatch near token {pos}: script='{ctx_s}' vs 05b='{ctx_c}'")
        return 1

    it = iter(w_clean)
    missing = [w for w in w_script if w not in it]
    if missing:
        errors.append(
            f"05_SCRIPT vs {baseline_label}: script word(s) missing/out-of-order in 05b clean text: {' '.join(missing[:8])}"
        )
        return len(missing)
    return 0


def _check_sec4_beat_cues(doc_05b: str, errors: list[str]) -> int:
    """Require each spoken Beat heading in §4 to carry voice & background-sound cues."""
    sec4_txt = _extract_section(doc_05b, r"^##\s+4\.")
    beat_heads = list(re.finditer(r"^###\s+`(B\d+)`[^\n]*$", sec4_txt, re.MULTILINE))
    if not beat_heads:
        errors.append("§4 has 0 `### `Bnn`` Beat headings (`--require-beat-cues`)")
        return 0
    checked = 0
    for idx, bh in enumerate(beat_heads):
        bid = bh.group(1)
        end = beat_heads[idx + 1].start() if idx + 1 < len(beat_heads) else len(sec4_txt)
        body = sec4_txt[bh.end():end]
        if not SEC4_BLOCK_RE.search(body):
            continue  # visual-only / VO=N/A beat
        checked += 1
        has_voice = bool(re.search(r"^-\s+\*\*Ch\u1ec9 d\u1eabn gi\u1ecdng AI", body, re.MULTILINE))
        has_audio = bool(re.search(r"^-\s+\*\*\u00c2m thanh n\u1ec1n", body, re.MULTILINE))
        if not has_voice:
            errors.append(f"§4 {bid}: missing `- **Chỉ dẫn giọng AI / Diễn xuất:**` cue (`--require-beat-cues`)")
        if not has_audio:
            errors.append(f"§4 {bid}: missing `- **Âm thanh nền đi kèm (`Mix / Bàn đọc 1x`):**` cue (`--require-beat-cues`)")
    return checked


def validate_voice_sync(
    doc_05b: str,
    allow: list[str] | None = None,
    require_expressive: bool = False,
    clean_sec4: bool | None = None,
    max_tag_ratio: float | None = None,
    script_text: str | None = None,
    require_beat_cues: bool = False,
) -> tuple[list[str], dict]:
    """Run sync, tag, filename, and payload validation on 05b content."""
    errors: list[str] = []
    parsed = parse_05b_sections(doc_05b)
    s3b, s4, s4b = parsed["sec3b"], parsed["sec4"], parsed["sec4b"]

    single_stream = bool(s4) and not s3b and not s4b
    if not s4:
        errors.append("§4 has 0 parsed `Tnn` ```text``` blocks")
    if (not single_stream) and (not s3b):
        errors.append("§3b table has 0 parsed `Tnn` rows")

    is_dual = bool(s4b) or (require_expressive and not single_stream)
    if clean_sec4 is None:
        clean_sec4 = bool(s4b)

    if require_expressive and not s4b and not single_stream:
        errors.append("§4b `EXPRESSIVE_TAGGED` ```tsv``` section missing (`--require-expressive`)")

    ids_4 = _check_unique(s4, "§4", errors, check_files=True)

    if single_stream:
        tagged_count = _check_tagged_rows(s4, "§4", allow, errors, require_clean=bool(clean_sec4))
        total_lines = len(s4)
        baseline_texts = [_strip_all_square_tags(r["text"]) for r in s4]
        baseline_label = "05b §4"
        mode = "SINGLE_STREAM"
    else:
        ids_3b = _check_unique(s3b, "§3b", errors, check_files=True)
        ids_4b = _check_unique(s4b, "§4b", errors, check_files=False) if s4b else []

        if s3b and s4:
            if ids_3b != ids_4:
                only_3b = [x for x in ids_3b if x not in set(ids_4)]
                only_4 = [x for x in ids_4 if x not in set(ids_3b)]
                errors.append(
                    f"§3b vs §4 T-ID mismatch/order drift (only §3b={only_3b[:5]}, only §4={only_4[:5]})"
                )
            map_3b = {r["tid"]: r for r in s3b}
            for r4 in s4:
                tid = r4["tid"]
                if tid in map_3b:
                    if r4["file"] != map_3b[tid]["file"]:
                        errors.append(f"{tid}: filename mismatch §3b='{map_3b[tid]['file']}' vs §4='{r4['file']}'")
                    txt4_cmp = r4["text"] if clean_sec4 else _strip_all_square_tags(r4["text"])
                    if txt4_cmp != map_3b[tid]["text"]:
                        errors.append(f"{tid}: text drift between §3b and §4")

        for r in s3b:
            if TAG_RE.search(r["text"]):
                errors.append(f"§3b {r['tid']}: bracket tag found in CLEAN baseline table")
            if FORBIDDEN_SSML.search(r["text"]):
                errors.append(f"§3b {r['tid']}: forbidden SSML/<break>/[pause] found")

        sec4_tagged = _check_tagged_rows(s4, "§4", allow, errors, require_clean=bool(clean_sec4))
        if s4b:
            if ids_3b and ids_4b != ids_3b:
                only_3b = [x for x in ids_3b if x not in set(ids_4b)]
                only_4b = [x for x in ids_4b if x not in set(ids_3b)]
                errors.append(
                    f"§3b vs §4b T-ID mismatch/order drift (only §3b={only_3b[:5]}, only §4b={only_4b[:5]})"
                )
            tagged_count = _check_tagged_rows(s4b, "§4b", allow, errors, require_clean=False)
            map_3b = {r["tid"]: r for r in s3b}
            for r4b in s4b:
                tid = r4b["tid"]
                if tid in map_3b:
                    stripped = _strip_all_square_tags(r4b["text"])
                    if stripped != map_3b[tid]["text"]:
                        errors.append(
                            f"§4b {tid}: stripped payload text differs from §3b CLEAN "
                            f"('{stripped}' != '{map_3b[tid]['text']}')"
                        )
        else:
            tagged_count = sec4_tagged
        total_lines = len(s4b) if s4b else len(s4)
        baseline_texts = [r["text"] for r in s3b]
        baseline_label = "05b §3b"
        mode = "DUAL_PROFILE" if is_dual else "CLEAN_ONLY"

    tag_ratio = (tagged_count / total_lines) if total_lines else 0.0
    if max_tag_ratio is not None and total_lines > 0 and tag_ratio > max_tag_ratio:
        errors.append(
            f"Over-tagging warning: {tagged_count}/{total_lines} lines ({tag_ratio:.1%}) "
            f"exceeds --max-tag-ratio={max_tag_ratio:.0%}"
        )

    script_diff_count = 0
    if script_text is not None and baseline_texts:
        script_diff_count = _check_script_parity(script_text, baseline_texts, baseline_label, errors)

    beat_cues_checked = 0
    if require_beat_cues:
        beat_cues_checked = _check_sec4_beat_cues(doc_05b, errors)

    stats = {
        "sec3b_count": len(s3b),
        "sec4_count": len(s4),
        "sec4b_count": len(s4b),
        "mode": mode,
        "tagged_lines": tagged_count,
        "tag_ratio": tag_ratio,
        "script_checked": script_text is not None,
        "script_diff_count": script_diff_count,
        "beat_cues_checked": beat_cues_checked,
    }
    return errors, stats


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Verify 05_SCRIPT <-> 05b CLEAN <-> EXPRESSIVE_TAGGED sync and tags.")
    ap.add_argument("file_05b", help="Path to 05b_VOICE_PRODUCTION.md")
    ap.add_argument("--script", dest="file_05", help="Optional path to 05_SCRIPT.md for spoken wording parity")
    ap.add_argument("--allow", help="Comma-separated allowlist of Audio Tags (e.g. 'chuckles,curious,sarcastic')")
    ap.add_argument("--require-expressive", action="store_true", help="Fail if expressive stream (§4b in dual-profile, or §4 in single-stream) is missing")
    ap.add_argument("--clean-sec4", action="store_true", help="Require §4 ```text``` blocks to have 0 tags (for dual-profile/CLEAN-only files)")
    ap.add_argument("--max-tag-ratio", type=float, default=None, help="Fail if tagged_lines/total_lines > threshold (e.g. 0.85)")
    ap.add_argument("--require-beat-cues", action="store_true", help="Fail if any spoken Beat in §4 lacks AI voice or background-sound cue lines")
    args = ap.parse_args(argv[1:])

    doc_05b = open(args.file_05b, encoding="utf-8").read()
    script_text = open(args.file_05, encoding="utf-8").read() if args.file_05 else None
    allow = parse_allow_arg(args.allow) if args.allow is not None else None

    errors, stats = validate_voice_sync(
        doc_05b,
        allow=allow,
        require_expressive=args.require_expressive,
        clean_sec4=True if args.clean_sec4 else None,
        max_tag_ratio=args.max_tag_ratio,
        script_text=script_text,
        require_beat_cues=args.require_beat_cues,
    )

    summary = (
        f"[{stats['mode']}] §3b={stats['sec3b_count']}, §4={stats['sec4_count']}, "
        f"§4b={stats['sec4b_count']}, tagged={stats['tagged_lines']} ({stats['tag_ratio']:.1%})"
    )
    if errors:
        print(f"FAILED ({len(errors)} finding(s)) · {summary}", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"OK · {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
