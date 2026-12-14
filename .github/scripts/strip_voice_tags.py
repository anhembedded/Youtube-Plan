#!/usr/bin/env python3
"""Remove unwanted voice tags (e.g. "[sighs]") from voiceover text.

Add a tag name to BANNED_TAGS to have it removed from now on. Names are matched
without the square brackets and ignoring case.

Usage:
    python3 .github/scripts/strip_voice_tags.py FILE              # print cleaned text
    python3 .github/scripts/strip_voice_tags.py FILE --in-place   # rewrite FILE
    python3 .github/scripts/strip_voice_tags.py FILE --markdown   # only touch ```text blocks
    python3 .github/scripts/strip_voice_tags.py FILE --check      # exit 1 if a banned tag is present
    python3 .github/scripts/strip_voice_tags.py FILE --check --allow="short pause,somber"
                                  # also exit 1 if any [tag] is not in the allowed list
    ... | python3 .github/scripts/strip_voice_tags.py -           # read stdin

Only the standard library is used. A summary goes to stderr.
"""

import re
import sys
from collections import Counter

# Tags the owner does not want in the voiceover. Add more names here.
BANNED_TAGS = [
    "inhales deeply",
    "sighs",
    "annoyed",
    "serious",
    "firmly",
    "quietly",
    "whisper",
    "whispers",
    "whispering",
    "softly",
    "hushed",
]


def _pattern(tags):
    names = "|".join(re.escape(t) for t in sorted(tags, key=len, reverse=True))
    return re.compile(r"[ \t]*\[\s*(" + names + r")\s*\][ \t]*", re.IGNORECASE)


def strip_tags(text, tags=None):
    """Return (cleaned text, Counter of removed tag names)."""
    tags = BANNED_TAGS if tags is None else tags
    if not tags:
        return text, Counter()
    found = Counter()
    pat = _pattern(tags)

    def repl(m):
        found[m.group(1).lower()] += 1
        before = text[m.start() - 1] if m.start() > 0 else "\n"
        after = text[m.end()] if m.end() < len(text) else "\n"
        # Keep one space only when the tag sat between two words on one line.
        return " " if before not in "\n" and after not in "\n" else ""

    return pat.sub(repl, text), found


def strip_markdown(text, tags=None):
    """Clean only fenced ```text blocks; leave the rest of the Markdown alone."""
    found = Counter()

    def block(m):
        cleaned, f = strip_tags(m.group(2), tags)
        found.update(f)
        return m.group(1) + cleaned + m.group(3)

    out = re.sub(r"(```text\n)(.*?)(\n```)", block, text, flags=re.DOTALL)
    return out, found


def tags_outside(text, allowed):
    """Counter of [tag] names in text that are not in the allowed list."""
    ok = {a.strip().lower() for a in allowed}
    return Counter(m.lower() for m in re.findall(r"\[\s*([^\]\n]+?)\s*\]", text) if m.lower() not in ok)


def main(argv):
    allow = None
    for a in argv[1:]:
        if a.startswith("--allow="):
            allow = [x for x in a[len("--allow="):].split(",") if x.strip()]
    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = {a for a in argv[1:] if a.startswith("--") and not a.startswith("--allow=")}
    if len(args) != 1 or flags - {"--in-place", "--markdown", "--check"}:
        print(__doc__, file=sys.stderr)
        return 2
    path = args[0]
    text = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    cleaned, found = (strip_markdown if "--markdown" in flags else strip_tags)(text)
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
