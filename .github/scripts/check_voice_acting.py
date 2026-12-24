#!/usr/bin/env python3
"""Audit voice-acting directives and Audio Tag usage in 05b_VOICE_PRODUCTION.md.

Spec: Docs/Documentary-System/common/guides/GUIDE_VOICE_ACTING_QA.md
Complements check_voice_sync.py (which checks ID/text/filename parity).

Common checks (--profile common, default — zero guessed quotas):
  VA-C01 (FAIL): Multi-voice table (| Vai | ...) maps 1:1 to speakers in §4/§4b (no merged roles).
  VA-C02 (FAIL): Zero BANNED_TAGS (strip_voice_tags.py), zero SSML <break>, zero [pause]/[nghỉ].
  VA-C03 (FAIL): Zero SFX/ambience tags inside TTS payload (word-boundary matched).
  VA-C04 (WARN): Declared header tag list matches actual tags used (when declared).
  VA-C05 (INFO): Reports counts, raw tag ratio (no hard quota), unique tags, and 5-factor cue coverage.
  VA-C06 (FAIL): Zero humor tags inside explicitly declared [NO-HUMOR ZONE] scenes/beats.
  VA-C07 (INFO/FAIL): Stratified Scratch A/B coverage across every active tag family
                      (fails when --audition-ids omits any active family).

AMN-16 niche profile (--profile amn16):
  VA-N16-01 (WARN): Tags outside the 15 STT-tested eleven_v4 Vietnamese tags (D-237).
  VA-N16-02 (WARN): Advisory density band calibrated on AMN-16 corpus (Long: 25-50%, Short: 50-85%).
  VA-N16-03 (WARN): Advisory check for abrupt humor -> [sad] shift within 2 lines without a buffer tag.

Usage:
    python .github/scripts/check_voice_acting.py <05b_VOICE_PRODUCTION.md> [--script <05_SCRIPT.md>] [--profile common|amn16] [--strict]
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

from strip_voice_tags import BANNED_TAGS  # noqa: E402
from voice_line_ids import VOICE_LINE_ID  # noqa: E402

HUMOR_TAGS = {
    "chuckles",
    "sarcastic",
    "mischievously",
    "excited",
    "laughing",
    "laughs",
    "giggles",
    "amused",
    "playfully",
}
BUFFER_TAGS = {"sober", "measured", "thoughtful", "dryly"}
TAG_FAMILIES: list[tuple[str, set[str]]] = [
    ("laugh/reaction", {"chuckles", "laughs", "laughing", "giggles", "light chuckle"}),
    ("humor/wit", {"sarcastic", "mischievously", "lightly amused", "amused", "playfully", "deadpan", "dryly"}),
    ("warm/reflective", {"warmly", "thoughtful", "thoughtfully", "reflective", "conversational"}),
    ("somber/measured", {"sober", "sad", "measured", "calm, measured", "solemnly", "somber"}),
    ("curiosity/energy", {"curious", "surprised", "excited", "confident", "confused", "intrigued"}),
]
AMN16_TESTED_TAGS = {
    "chuckles",
    "confident",
    "confused",
    "conversational",
    "curious",
    "dryly",
    "excited",
    "measured",
    "mischievously",
    "sad",
    "sarcastic",
    "sober",
    "surprised",
    "thoughtful",
    "warmly",
}
SFX_PAT = re.compile(
    r"\b(?:rain|wind|thunder|door\s*slam|slam|footsteps?|explosion|boom|"
    r"music|applause|laugh\s*track|sfx|crash|gunshot|siren|bell\s*rings?|"
    r"phone\s*buzz(?:ing)?)\b",
    re.IGNORECASE,
)
SSML_OR_PAUSE_PAT = re.compile(r"<\s*break\b|\[(?:pause|long\s+pause|short\s+pause|nghỉ)[^\]]*\]", re.IGNORECASE)
TAG_RE = re.compile(r"\[([^\[\]\n]+)\]")

SEC_HEAD_RE = re.compile(r"^###\s+(?:Beat\s+)?`?((?:SC|B)-?\d+)`?(?:[^\n]*)$", re.MULTILINE | re.IGNORECASE)
SEC3B_TABLE_MAP_RE = re.compile(rf"^\|\s*`({VOICE_LINE_ID})`\s*\|\s*`?((?:SC|B)-?\d+)`?\s*\|", re.MULTILINE | re.IGNORECASE)
SEC3B_HEAD_MAP_RE = re.compile(rf"^#{{3,6}}\s+`({VOICE_LINE_ID})`\s*$", re.MULTILINE)
SEC3B_BEAT_BULLET_RE = re.compile(r"^-\s+\*\*Beat:\*\*\s*`?((?:SC|B)-?\d+)`?", re.MULTILINE | re.IGNORECASE)
SEC4_LINE_RE = re.compile(
    rf"^\*\*`({VOICE_LINE_ID})`\*\*(?:\s*\(`([^`]+)`\))?[^\n]*?->\s*`([^`]+)`[^\n]*\n```text\s*\n(.*?)\n```",
    re.MULTILINE | re.DOTALL,
)
TSV_BLOCK_RE = re.compile(r"```tsv\s*\n(.*?)\n```", re.DOTALL)


def _norm(s: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", s)).strip()


def _extract_section(text: str, heading_pat: str) -> str:
    m = re.search(heading_pat, text, re.MULTILINE)
    if not m:
        return ""
    rest = text[m.end():]
    nxt = re.search(r"^##\s+\d+", rest, re.MULTILINE)
    return rest[:nxt.start()] if nxt else rest


def _unit_key(label: str) -> str:
    m = re.match(r"^(SC|B)-?(\d+)$", label.strip(), re.IGNORECASE)
    if not m:
        return label.strip().upper()
    return f"{m.group(1).upper()}-{int(m.group(2)):02d}"


def _extract_no_humor_units(text: str) -> set[str]:
    out: set[str] = set()
    # Pattern 1: "Cảnh 20, 21, 42, 45, 56 là vùng không đùa"
    for m in re.finditer(r"Cảnh\s+([\d,\s]+)\s+là\s+vùng\s+không\s+đùa", text, re.IGNORECASE):
        for n in re.findall(r"\d+", m.group(1)):
            out.add(f"SC-{int(n):02d}")
    # Pattern 2: "NO-HUMOR ZONE`**: `B09`, `B11`, `B19`" or "NO-HUMOR ZONE: B09, B11, B19"
    for m in re.finditer(r"NO-HUMOR\s+ZONE`?\*?\*?\s*:\s*([^\n]+)", text, re.IGNORECASE):
        for tok in re.findall(r"\b(?:SC|B)-?\d+\b", m.group(1), re.IGNORECASE):
            out.add(_unit_key(tok))
    # Pattern 3: headings containing [NO-HUMOR]
    cur = None
    for line in text.splitlines():
        mh = re.match(r"^#{2,3}\s+(?:`?((?:SC|B)-?\d+)`?|(?:Cảnh|Scene)\s+(\d+))", line, re.IGNORECASE)
        if mh:
            if mh.group(1):
                cur = _unit_key(mh.group(1))
            else:
                cur = f"SC-{int(mh.group(2)):02d}"
        elif cur and re.search(r"\[NO-HUMOR(?:\s+ZONE)?\]", line, re.IGNORECASE):
            out.add(cur)
    return out


def _extract_role_table(text: str) -> list[str]:
    # Only read a "| Vai |" table in §1 (before ### § or ## 2.)
    sec1 = _extract_section(text, r"^##\s+1\.")
    if not sec1:
        sec1 = text.split("## 2.")[0]
    roles: list[str] = []
    in_table = False
    for line in sec1.splitlines():
        if re.match(r"^\|\s*Vai\s*\|", line, re.IGNORECASE):
            in_table = True
            continue
        if in_table:
            if not line.strip().startswith("|"):
                break
            if re.match(r"^\|\s*:?-", line):
                continue
            cell = line.split("|")[1].strip()
            roles.append(_norm(cell).upper())
    return roles


def _extract_declared_tags(text: str) -> set[str]:
    m = re.search(r"(?:Audio Tags dùng|Tập Audio Tags đã duyệt[^:]*):\*\*\s*([^\n|]+)", text)
    if not m:
        return set()
    raw = m.group(1).strip().rstrip(".")
    found = re.findall(r"`?\[?([a-zA-Z][a-zA-Z\s-]*?)\]?`?(?:,|$)", raw)
    return {t.strip().lower() for t in found if t.strip()}


def _build_tid_unit_map(text: str) -> dict[str, str]:
    """Map T-ID -> unit key (e.g. 'B-09') from §3b or §4 for flat DUAL §4b TSV layouts."""
    mapping: dict[str, str] = {}
    sec3b = _extract_section(text, r"^##\s+3b\.")
    if sec3b:
        for m in SEC3B_TABLE_MAP_RE.finditer(sec3b):
            mapping[m.group(1)] = _unit_key(m.group(2))
        if not mapping:
            heads = list(SEC3B_HEAD_MAP_RE.finditer(sec3b))
            for i, hm in enumerate(heads):
                end = heads[i + 1].start() if i + 1 < len(heads) else len(sec3b)
                mb = SEC3B_BEAT_BULLET_RE.search(sec3b[hm.end():end])
                if mb:
                    mapping[hm.group(1)] = _unit_key(mb.group(1))
    if not mapping:
        sec4 = _extract_section(text, r"^##\s+4\.")
        heads = list(SEC_HEAD_RE.finditer(sec4))
        for i, hm in enumerate(heads):
            end = heads[i + 1].start() if i + 1 < len(heads) else len(sec4)
            ukey = _unit_key(hm.group(1))
            for lm in SEC4_LINE_RE.finditer(sec4[hm.end():end]):
                mapping[lm.group(1)] = ukey
    return mapping


def parse_05b(text: str) -> tuple[str, list[dict], list[str], set[str], set[str]]:
    sec4_txt = _extract_section(text, r"^##\s+4\.")
    sec4b_txt = _extract_section(text, r"^##\s+4b\.")

    layout = "DUAL" if sec4b_txt.strip() else ("3b+4" if _extract_section(text, r"^##\s+3b\.") else "SINGLE_STREAM")
    payload_section = sec4b_txt if layout == "DUAL" else sec4_txt

    units: list[dict] = []
    heads = list(SEC_HEAD_RE.finditer(payload_section))
    if heads:
        for i, hm in enumerate(heads):
            end = heads[i + 1].start() if i + 1 < len(heads) else len(payload_section)
            body = payload_section[hm.end():end]
            ukey = _unit_key(hm.group(1))
            lines = _parse_lines_in_body(ukey, body, layout == "DUAL")
            if lines:
                units.append({"unit": ukey, "body": body, "lines": lines})
    else:
        lines = _parse_lines_in_body("ALL", payload_section, layout == "DUAL")
        if layout == "DUAL" and lines:
            tid_map = _build_tid_unit_map(text)
            sec4_bodies: dict[str, str] = {}
            sec4_heads = list(SEC_HEAD_RE.finditer(sec4_txt))
            for i, hm in enumerate(sec4_heads):
                end = sec4_heads[i + 1].start() if i + 1 < len(sec4_heads) else len(sec4_txt)
                sec4_bodies[_unit_key(hm.group(1))] = sec4_txt[hm.end():end]
            grouped: dict[str, list[dict]] = {}
            for ln in lines:
                ukey = tid_map.get(ln["tid"], "ALL")
                ln["unit"] = ukey
                grouped.setdefault(ukey, []).append(ln)
            for ukey, u_lines in grouped.items():
                units.append({"unit": ukey, "body": sec4_bodies.get(ukey, ""), "lines": u_lines})
        elif lines:
            units.append({"unit": "ALL", "body": payload_section, "lines": lines})

    roles = _extract_role_table(text)
    declared = _extract_declared_tags(text)
    no_humor = _extract_no_humor_units(text)
    return layout, units, roles, declared, no_humor


def _parse_lines_in_body(ukey: str, body: str, is_tsv: bool) -> list[dict]:
    lines: list[dict] = []
    if is_tsv:
        for blk in TSV_BLOCK_RE.findall(body):
            for raw in blk.splitlines():
                ln = raw.strip()
                if not ln or ln.lower().startswith("id\t") or "\t" not in ln:
                    continue
                tid, payload = ln.split("\t", 1)
                tid = tid.strip()
                if re.fullmatch(VOICE_LINE_ID, tid):
                    tags = [t.strip().lower() for t in TAG_RE.findall(payload)]
                    lines.append({"unit": ukey, "tid": tid, "spk": "", "tags": tags, "raw": payload})
    else:
        for m in SEC4_LINE_RE.finditer(body):
            raw = m.group(4).strip()
            tags = [t.strip().lower() for t in TAG_RE.findall(raw)]
            spk = _norm(m.group(2)).upper() if m.group(2) else ""
            lines.append({"unit": ukey, "tid": m.group(1), "spk": spk, "tags": tags, "raw": raw})
    return lines


def audit(
    path_05b: str,
    path_script: str | None = None,
    profile: str = "common",
    audition_ids: set[str] | None = None,
) -> tuple[list[str], list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []
    infos: list[str] = []

    with open(path_05b, encoding="utf-8") as f:
        text = f.read()
    layout, units, table_roles, declared_tags, no_humor = parse_05b(text)
    if path_script and os.path.exists(path_script):
        with open(path_script, encoding="utf-8") as f:
            no_humor |= _extract_no_humor_units(f.read())

    all_lines = [ln for u in units for ln in u["lines"]]
    if not all_lines:
        fails.append("VA-C00: No T-ID payload lines parsed from §4/§4b.")
        return fails, warns, infos

    # VA-C01: Multi-voice Role / Voice ID table 1:1 parity
    if table_roles:
        merged = [r for r in table_roles if "," in r or "/" in r]
        if merged:
            fails.append(f"VA-C01: Merged role(s) in Voice ID table: {merged}")
        used_roles = sorted({ln["spk"] for ln in all_lines if ln["spk"]})
        if used_roles:
            table_set = set(table_roles)
            missing = sorted(set(used_roles) - table_set)
            extra = sorted(table_set - set(used_roles))
            if missing:
                fails.append(f"VA-C01: Speaker(s) in §4 missing from Voice ID table: {missing}")
            if extra:
                warns.append(f"VA-C01: Role(s) in Voice ID table unused in §4: {extra}")
        infos.append(f"VA-C01: Multi-voice table roles={len(table_roles)}, used={len(used_roles)}")
    else:
        infos.append("VA-C01: Single-voice / no '| Vai |' table (skipped multi-role check).")

    # VA-C02: BANNED_TAGS, SSML <break>, baked [pause]/[nghỉ]
    banned_lc = {b.lower() for b in BANNED_TAGS}
    for ln in all_lines:
        if SSML_OR_PAUSE_PAT.search(ln["raw"]):
            fails.append(f"VA-C02: Forbidden SSML <break> or baked pause tag in {ln['unit']} {ln['tid']}")
        for t in ln["tags"]:
            if t in banned_lc:
                fails.append(f"VA-C02: BANNED_TAG [{t}] in {ln['unit']} {ln['tid']}")

    # VA-C03: Anti-Fake-SFX inside TTS payload
    for ln in all_lines:
        for t in ln["tags"]:
            if SFX_PAT.search(t):
                fails.append(f"VA-C03: SFX/ambience tag [{t}] in {ln['unit']} {ln['tid']} (keep VO clean)")

    # VA-C04: Header declared tags vs used tags (when declared)
    tag_counts = Counter(t for ln in all_lines for t in ln["tags"])
    used_tags = set(tag_counts.keys())
    if declared_tags:
        unused_decl = sorted(declared_tags - used_tags)
        undecl_used = sorted(used_tags - declared_tags)
        if unused_decl:
            warns.append(f"VA-C04: Declared tag(s) unused in payload: {unused_decl}")
        if undecl_used:
            warns.append(f"VA-C04: Tag(s) used in payload but missing from declaration: {undecl_used}")

    # VA-C05: Factual reporting (no hard quota)
    tagged_lines = sum(1 for ln in all_lines if ln["tags"])
    ratio = tagged_lines / len(all_lines)
    zero_units = [u["unit"] for u in units if not any(ln["tags"] for ln in u["lines"])]
    factors = [
        r"ý đồ|intent",
        r"cảm xúc|trạng thái|emotion",
        r"thái độ|attitude",
        r"nhịp|ngắt|cadence|pacing",
        r"chuyển cảm xúc|chuyển tông|\[no-humor|transition",
    ]
    brief_units = 0
    for u in units:
        head = u["body"].split("**`T")[0].lower()
        if sum(1 for pat in factors if re.search(pat, head)) < 5:
            brief_units += 1
    infos.append(
        f"VA-C05: layout={layout}, units={len(units)}, lines={len(all_lines)}, "
        f"tagged={tagged_lines} ({ratio*100:.1f}%), unique_tags={len(used_tags)}, "
        f"zero_tag_units={len(zero_units)}, brief_cue_units={brief_units}/{len(units)}"
    )

    # VA-C06: [NO-HUMOR ZONE] protection
    if no_humor:
        for ln in all_lines:
            if ln["unit"] in no_humor:
                bad = [t for t in ln["tags"] if t in HUMOR_TAGS]
                if bad:
                    fails.append(f"VA-C06: Humor tag {bad} inside [NO-HUMOR ZONE] {ln['unit']} {ln['tid']}")
        infos.append(f"VA-C06: Checked [NO-HUMOR ZONE]: {sorted(no_humor)}")
    else:
        infos.append("VA-C06: No [NO-HUMOR ZONE] units declared.")

    # VA-C07: Stratified Scratch A/B tag-family coverage
    active_families: dict[str, list[dict]] = {}
    for ln in all_lines:
        for t in ln["tags"]:
            for fname, members in TAG_FAMILIES:
                if t in members:
                    active_families.setdefault(fname, []).append(ln)
    if active_families:
        suggested = [f"{fname}:{lns[0]['tid']}([{lns[0]['tags'][0]}])" for fname, lns in active_families.items()]
        infos.append(f"VA-C07: Active tag families ({len(active_families)}) min sample -> " + ", ".join(suggested))
        if audition_ids is not None:
            tested_lines = [ln for ln in all_lines if ln["tid"] in audition_ids]
            covered: set[str] = set()
            for ln in tested_lines:
                for t in ln["tags"]:
                    for fname, members in TAG_FAMILIES:
                        if t in members:
                            covered.add(fname)
            missing_fams = [f for f in active_families if f not in covered]
            if missing_fams:
                hints = [f"{f} (e.g. {active_families[f][0]['tid']})" for f in missing_fams]
                fails.append(
                    "VA-C07: Scratch A/B audition omits active tag family(ies): " + ", ".join(hints)
                )
            else:
                infos.append(f"VA-C07: Audition covers all {len(active_families)} active tag families.")

    # Niche Profile: AMN-16
    if profile == "amn16":
        # VA-N16-01: Tags outside 15 STT-tested eleven_v4 VI tags
        untested = sorted(used_tags - AMN16_TESTED_TAGS)
        if untested:
            warns.append(f"VA-N16-01: Tag(s) outside 15 STT-tested AMN-16 VI tags (audition required): {untested}")

        # VA-N16-02: Empirical reference range (Long vs Short, advisory only)
        is_long = len(all_lines) >= 60
        lo, hi = (0.25, 0.50) if is_long else (0.50, 0.85)
        kind = "Long" if is_long else "Short"
        if not (lo <= ratio <= hi):
            warns.append(
                f"VA-N16-02: {kind} tag ratio {ratio*100:.1f}% outside empirical AMN-16 reference {int(lo*100)}–{int(hi*100)}% (advisory)."
            )

        # VA-N16-03: Advisory abrupt humor -> [sad] transition
        for i, ln in enumerate(all_lines):
            if any(t in HUMOR_TAGS for t in ln["tags"]):
                for j in (i + 1, i + 2):
                    if j >= len(all_lines):
                        break
                    nxt = all_lines[j]
                    if "sad" in nxt["tags"]:
                        mid_tags = {t for k in range(i + 1, j) for t in all_lines[k]["tags"]}
                        if not (mid_tags & BUFFER_TAGS):
                            warns.append(
                                f"VA-N16-03: Advisory humor -> [sad] shift: "
                                f"{ln['tid']} ({ln['unit']}, {ln['tags']}) -> "
                                f"{nxt['tid']} ({nxt['unit']}, {nxt['tags']})"
                            )
                        break

    return fails, warns, infos


def main() -> int:
    ap = argparse.ArgumentParser(description="Audit voice acting rules (Common + optional niche profile).")
    ap.add_argument("file_05b", help="Path to 05b_VOICE_PRODUCTION.md")
    ap.add_argument("--script", dest="file_script", help="Optional path to 05_SCRIPT.md for [NO-HUMOR] detection")
    ap.add_argument("--profile", choices=("common", "amn16"), default="common", help="Rule profile (default: common)")
    ap.add_argument("--audition-ids", help="Comma-separated Scratch A/B T-IDs to verify VA-C07 tag-family coverage")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on WARN as well as FAIL")
    args = ap.parse_args()

    aud_set = {x.strip() for x in args.audition_ids.split(",") if x.strip()} if args.audition_ids else None
    fails, warns, infos = audit(args.file_05b, args.file_script, args.profile, audition_ids=aud_set)
    for line in infos:
        print(f"INFO  {line}")
    for line in warns:
        print(f"WARN  {line}")
    for line in fails:
        print(f"FAIL  {line}")

    status = "FAIL" if fails else ("WARN" if warns else "OK")
    print(f"SUMMARY [{args.profile}]: {status} ({len(fails)} fail, {len(warns)} warn)")
    if fails or (args.strict and warns):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
