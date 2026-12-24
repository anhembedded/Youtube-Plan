#!/usr/bin/env python3
"""Screen 05_SCRIPT.md (and optional 05b) for YouTube EDSA / Ad-Friendly risks.

Grounded in real YouTube Advertiser-Friendly & Community Guidelines (SRC-21 / SRC-73:
https://support.google.com/youtube/answer/6162278), NOT word-swapping "algospeak".

Checks:
  SS-01 (WARN): Direct self-harm method/instruction terms (verify no graphic/how-to details).
  SS-02 (FAIL): Humor/meme terms or humor Audio Tags combined with suicide/sexual-assault lines.
  SS-03 (WARN): Sensitive/adult/shock terms inside the opening ~30 s window (first ~90 VI syl / ~75 EN words),
                where automated ad-suitability filters are strictest.
  SS-04 (INFO): Factual inventory of sensitive lines for human EDSA context review
                (never auto-fails respectful literary/documentary wording).

NOTE: Mechanical screening cannot determine artistic/EDSA context or guarantee a green
monetization icon. Human review at QG-7 / pre-publish remains mandatory.

Usage:
    python .github/scripts/check_script_safety.py <05_SCRIPT.md> [--voice <05b_VOICE_PRODUCTION.md>] [--lang vi|en]
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

from voice_line_ids import VOICE_LINE_ID

SELFHARM_TOPIC_RE = re.compile(
    r"tự\s*tử|tự\s*kết\s*liễu|tự\s*vẫn|tự\s*hại|suicide|self[\s-]harm|kill\s+(?:him|her|my|them)self",
    re.IGNORECASE,
)
SELFHARM_METHOD_RE = re.compile(
    r"cách\s*tự\s*tử|treo\s*cổ|nhảy\s*lầu|gieo\s*mình|uống\s*thuốc\s*độc|cắt\s*tay|"
    r"how\s+to\s+kill|hang\s+(?:him|her|my)self|slit\s+(?:his|her|my)\s+wrist|overdose\s+on",
    re.IGNORECASE,
)
SEXUAL_ASSAULT_RE = re.compile(
    r"\bhiếp\b|cưỡng\s*bức|cưỡng\s*hiếp|xâm\s*hại\s*tình\s*dục|\brape\b|sexual\s+assault",
    re.IGNORECASE,
)
HUMOR_MEME_RE = re.compile(
    r"đăng\s*xuất|về\s*lobby|\bafk\b|game\s*over|xóa\s*tài\s*khoản\s*cuộc\s*đời|bay\s*màu",
    re.IGNORECASE,
)
HUMOR_TAG_RE = re.compile(
    r"\[(?:chuckles|laughs|laughing|giggles|sarcastic|mischievously|playfully|amused|excited)\]",
    re.IGNORECASE,
)
OPENING_SENSITIVE_RE = re.compile(
    r"nhà\s*thổ|mại\s*dâm|gái\s*điếm|làm\s*đĩ|tự\s*tử|tự\s*kết\s*liễu|\bhiếp\b|cưỡng\s*bức|"
    r"máu\s*me|phanh\s*thây|tra\s*tấn|\bbrothel\b|prostitut|suicide|\brape\b|\bgore\b",
    re.IGNORECASE,
)
INVENTORY_PATS = {
    "self_harm": SELFHARM_TOPIC_RE,
    "violence_gore": re.compile(r"\bmáu\b|giết|tra\s*tấn|xác\s*chết|thi\s*thể|\bgore\b|murder", re.IGNORECASE),
    "sexual_adult": re.compile(r"nhà\s*thổ|mại\s*dâm|gái\s*điếm|làm\s*đĩ|làng\s*chơi|\bhiếp\b|cưỡng\s*bức|brothel|prostitut|\brape\b", re.IGNORECASE),
}

SCRIPT_LINE_RE = re.compile(
    rf"^- \*\*(?:Lời dẫn|Narration)\s*`({VOICE_LINE_ID})`[^\n]*\n\s*> (.+)$",
    re.MULTILINE,
)
VOICE_BLOCK_RE = re.compile(
    rf"^\*\*`({VOICE_LINE_ID})`\*\*[^\n]*\n```text\s*\n(.*?)\n```",
    re.MULTILINE | re.DOTALL,
)


def parse_script_lines(text: str) -> list[tuple[str, str]]:
    return [(m.group(1), m.group(2).strip()) for m in SCRIPT_LINE_RE.finditer(text)]


def parse_voice_payloads(text: str) -> dict[str, str]:
    return {m.group(1): m.group(2).strip() for m in VOICE_BLOCK_RE.finditer(text)}


def audit_safety(
    path_script: str,
    path_voice: str | None = None,
    lang: str = "vi",
) -> tuple[list[str], list[str], list[str]]:
    fails: list[str] = []
    warns: list[str] = []
    infos: list[str] = []

    script_txt = Path(path_script).read_text(encoding="utf-8")
    lines = parse_script_lines(script_txt)
    if not lines:
        warns.append("SS-00: No `T-ID` narration blockquotes parsed from 05_SCRIPT.md.")
        return fails, warns, infos

    voice_map: dict[str, str] = {}
    if path_voice and os.path.exists(path_voice):
        voice_map = parse_voice_payloads(Path(path_voice).read_text(encoding="utf-8"))

    opening_limit = 90 if lang.lower() == "vi" else 75
    running_tokens = 0
    inv_counts: dict[str, list[str]] = {k: [] for k in INVENTORY_PATS}

    for tid, body in lines:
        payload = voice_map.get(tid, "")
        is_opening = running_tokens < opening_limit
        running_tokens += len(body.split())

        # SS-01: Self-harm method/instruction terms
        m_meth = SELFHARM_METHOD_RE.search(body)
        if m_meth:
            warns.append(
                f"SS-01: Self-harm method term '{m_meth.group(0)}' in {tid} "
                "(verify no instruction/graphic detail)."
            )

        # SS-02: Humor/meme or humor Audio Tag paired with suicide or sexual assault
        is_severe = bool(SELFHARM_TOPIC_RE.search(body) or SELFHARM_METHOD_RE.search(body) or SEXUAL_ASSAULT_RE.search(body))
        if is_severe:
            if HUMOR_MEME_RE.search(body):
                fails.append(f"SS-02: Meme/joke phrasing paired with suicide/sexual-assault topic in {tid}: '{body}'")
            if payload and HUMOR_TAG_RE.search(payload):
                fails.append(f"SS-02: Humor Audio Tag paired with suicide/sexual-assault topic in {tid}: '{payload}'")

        # SS-03: Opening ~30 s ad-suitability screen
        if is_opening:
            m_op = OPENING_SENSITIVE_RE.search(body)
            if m_op:
                warns.append(
                    f"SS-03: Sensitive term '{m_op.group(0)}' inside opening ~30s window ({tid}) — "
                    "check Shorts/ad-suitability risk."
                )

        # SS-04: Factual inventory for human EDSA review
        for cat, pat in INVENTORY_PATS.items():
            if pat.search(body):
                inv_counts[cat].append(tid)

    for cat, tids in inv_counts.items():
        if tids:
            infos.append(f"SS-04: [{cat}] ({len(tids)}) -> {', '.join(tids)} (verify EDSA framing)")
    if not any(inv_counts.values()):
        infos.append("SS-04: Zero sensitive-topic terms matched.")

    return fails, warns, infos


def main() -> int:
    ap = argparse.ArgumentParser(description="Screen 05_SCRIPT.md for YouTube EDSA / Ad-Friendly risks.")
    ap.add_argument("file_script", help="Path to 05_SCRIPT.md")
    ap.add_argument("--voice", dest="file_voice", help="Optional path to 05b_VOICE_PRODUCTION.md")
    ap.add_argument("--lang", choices=("vi", "en"), default="vi", help="Script language (default: vi)")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on WARN as well as FAIL")
    args = ap.parse_args()

    fails, warns, infos = audit_safety(args.file_script, args.file_voice, args.lang)
    for line in infos:
        print(f"INFO  {line}")
    for line in warns:
        print(f"WARN  {line}")
    for line in fails:
        print(f"FAIL  {line}")

    status = "FAIL" if fails else ("WARN" if warns else "OK")
    print(f"SUMMARY [safety]: {status} ({len(fails)} fail, {len(warns)} warn)")
    if fails or (args.strict and warns):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
