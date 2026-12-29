#!/usr/bin/env python3
"""Remove unwanted voice tags (e.g. "[sighs]") from voiceover text.

Add a tag name to BANNED_TAGS to have it removed from now on. Names are matched
without the square brackets and ignoring case.

Usage:
    python3 .github/scripts/strip_voice_tags.py FILE              # print cleaned text (removes BANNED_TAGS)
    python3 .github/scripts/strip_voice_tags.py FILE --in-place   # rewrite FILE
    python3 .github/scripts/strip_voice_tags.py FILE --markdown   # only touch ```text blocks
    python3 .github/scripts/strip_voice_tags.py FILE --strip-all  # strip ALL inline [...] audio tags, preserving punctuation & Unicode
    python3 .github/scripts/strip_voice_tags.py FILE --check      # exit 1 if a banned tag is present
    python3 .github/scripts/strip_voice_tags.py FILE --check --allow="short pause,somber"
                                  # also exit 1 if any [tag] is not in the allowed list
                                  # use ';' or '|' delimiter when tags contain commas, e.g. --allow="calm, serious;deadpan"
    ... | python3 .github/scripts/strip_voice_tags.py -           # read stdin

Only the standard library is used. A summary goes to stderr.
"""

import re
import sys
import unicodedata
from collections import Counter

# Legacy standalone documentary BANNED_TAGS retired by Owner (2026-12-29).
# ElevenLabs `eleven_v4` natively supports acting cues such as [softly], [quietly],
# [whisper], [sighs], [hushed], mid-line multi-tag shifts, and compound tags.
# Real engine/production guardrails remain enforced in check_voice_acting.py &
# gen_elevenlabs_tts.py: no SSML <break>, no baked [pause]/[nghỉ], no SFX tags,
# and no inline IPA in Vietnamese TTS. Pass explicit tags to strip_tags() or use
# --allow=... when a specific episode wants a custom allowlist.
BANNED_TAGS: list[str] = []

ANY_TAG_RE = re.compile(r"[ \t]*\[\s*([^\]\n]+?)\s*\][ \t]*")


def parse_allow_arg(raw: str) -> list[str]:
    """Parse --allow value; prefer ';' or '|' when tags contain commas (e.g. 'calm, serious')."""
    if ";" in raw:
        parts = raw.split(";")
    elif "|" in raw:
        parts = raw.split("|")
    else:
        parts = raw.split(",")
    return [x.strip() for x in parts if x.strip()]


def _tidy_after_strip(match: re.Match, full_text: str) -> str:
    """Keep one space only when removing a tag between words (never before punctuation)."""
    before = full_text[match.start() - 1] if match.start() > 0 else "\n"
    after = full_text[match.end()] if match.end() < len(full_text) else "\n"
    if before in "\n" or after in "\n":
        return ""
    if after in ",.;:!?…)]}":
        return ""
    if before in "([{":
        return ""
    return " "


def _pattern(tags):
    names = "|".join(re.escape(t) for t in sorted(tags, key=len, reverse=True))
    return re.compile(r"[ \t]*\[\s*(" + names + r")\s*\][ \t]*", re.IGNORECASE)


def strip_all_tags(text):
    """Remove all inline [...] audio tags while preserving punctuation and Unicode."""
    found = Counter()
    src = unicodedata.normalize("NFC", text)

    def repl(m):
        found[m.group(1).strip().lower()] += 1
        return _tidy_after_strip(m, src)

    cleaned = ANY_TAG_RE.sub(repl, src)
    cleaned = re.sub(r"[ \t]+([,.;:!?…])", r"\1", cleaned)
    cleaned = re.sub(r"[ \t]{2,}", " ", cleaned)
    return cleaned.strip() if "\n" not in src else cleaned, found


def strip_tags(text, tags=None):
    """Return (cleaned text, Counter of removed tag names)."""
    tags = BANNED_TAGS if tags is None else tags
    if not tags:
        return text, Counter()
    found = Counter()
    src = unicodedata.normalize("NFC", text)
    pat = _pattern(tags)

    def repl(m):
        found[m.group(1).lower()] += 1
        return _tidy_after_strip(m, src)

    cleaned = pat.sub(repl, src)
    cleaned = re.sub(r"[ \t]+([,.;:!?…])", r"\1", cleaned)
    return cleaned, found


def strip_markdown(text, tags=None, strip_all=False):
    """Clean only fenced ```text blocks; leave the rest of the Markdown alone."""
    found = Counter()

    def block(m):
        if strip_all:
            cleaned, f = strip_all_tags(m.group(2))
        else:
            cleaned, f = strip_tags(m.group(2), tags)
        found.update(f)
        return m.group(1) + cleaned + m.group(3)

    out = re.sub(r"(```text\n)(.*?)(\n```)", block, text, flags=re.DOTALL)
    return out, found


def tags_outside(text, allowed):
    """Counter of [tag] names in text that are not in the allowed list."""
    ok = {a.strip().lower() for a in allowed}
    return Counter(m.strip().lower() for m in re.findall(r"\[\s*([^\]\n]+?)\s*\]", text) if m.strip().lower() not in ok)


def main(argv):
    allow = None
    for a in argv[1:]:
        if a.startswith("--allow="):
            allow = parse_allow_arg(a[len("--allow="):])
    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = {a for a in argv[1:] if a.startswith("--") and not a.startswith("--allow=")}
    if len(args) != 1 or flags - {"--in-place", "--markdown", "--check", "--strip-all"}:
        print(__doc__, file=sys.stderr)
        return 2
    path = args[0]
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    strip_all = "--strip-all" in flags
    if "--markdown" in flags:
        cleaned, found = strip_markdown(text, strip_all=strip_all)
    else:
        cleaned, found = strip_all_tags(text) if strip_all else strip_tags(text)
    total = sum(found.values())
    detail = ", ".join(f"[{k}] x{v}" for k, v in sorted(found.items())) or "none"
    print(f"removed {total} tag(s): {detail}; characters {len(text)} -> {len(cleaned)}", file=sys.stderr)
    if "--check" in flags:
        if allow is not None:
            scope = "".join(re.findall(r"```text\n(.*?)\n```", text, re.DOTALL)) if "--markdown" in flags else text
            extra = tags_outside(scope, allow)
            if extra:
                print("not in the allowed list: " + ", ".join(f"[{k}] x{v}" for k, v in sorted(extra.items())), file=sys.stderr)
                return 1
        return 1 if total else 0
    if "--in-place" in flags and path != "-":
        open(path, "w", encoding="utf-8").write(cleaned)
    else:
        sys.stdout.write(cleaned)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
