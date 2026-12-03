#!/usr/bin/env python3
"""Rewrite `FX-nn` effect codes in project documents to the effect names (EPIC-039E, VK-149, D-205 section 3.2, owner Q-053).

`--check` lists the files that still hold a code and exits 1 if there is one; `--write` rewrites them. The code stays valid in scene files (both build the same layer), so the
codes stay in the catalogue `tools/vidkit/docs/fx/README.md` (the mapping), in decision records and evidence (history is never edited), in source and result logs, and in
finished tasks. A range such as `FX-01 to FX-18` has no meaning with names, a heading is the target of links, and a file a build manifest hashed would make its build stale, so those are left for a person and listed.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "vidkit"))
from vidkit.project.models.fx_names import FX_NAMES  # noqa: E402

NAMES = {code: name for name, code in FX_NAMES}
CODE = re.compile(r"(?<![\w-])FX-(\d{2})(?![\w-])")
RANGE = re.compile(r"FX-\d{2}[`\"]?\s*(?:đến|to|tới|–|—|-|\.\.|…)\s*[`\"]?FX-\d{2}", re.I)
SKIP_PARTS = ("Tasks/epics/EPIC-039_", ".agents/rules/", "Docs/VOCABULARY/", "Docs/Decisions/", "/Evidence/", "/completed/", "/cancelled/", "tools/vidkit/docs/fx/", "tools/vidkit/docs/SPEC.md", ".github/")
SKIP_NAMES = ("Sources.md", "Results.md", "Status.md")


def manifest_inputs() -> set[str]:
    """Files a build manifest recorded by hash: editing one makes that build stale, so they stay as they are."""
    import json
    seen: set[str] = set()
    for manifest in ROOT.rglob("build-manifest.json"):
        try:
            seen.update(v["file"] for v in json.loads(manifest.read_text(encoding="utf-8")).get("inputs", {}).values() if isinstance(v, dict) and "file" in v)
        except (OSError, ValueError):
            continue
    return seen


def files() -> list[Path]:
    out, frozen = [], manifest_inputs()
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if any(part in "/" + rel for part in SKIP_PARTS) or path.name in SKIP_NAMES or "/node_modules/" in rel or "/.git/" in rel or rel in frozen:
            continue
        out.append(path)
    return out


def rewrite(text: str) -> tuple[str, list[int]]:
    """The text with each known code replaced by its name, and the line numbers left alone because of a range."""
    kept, lines = [], text.split("\n")
    for i, line in enumerate(lines):
        if RANGE.search(line) or line.lstrip().startswith("#"):         # a range has no meaning with names; a heading is an anchor other files link to
            if CODE.search(line):
                kept.append(i + 1)
            continue
        lines[i] = CODE.sub(lambda m: _name(line, m), line)
    return "\n".join(lines), kept


def _name(line: str, m: re.Match) -> str:
    code = f"FX-{m.group(1)}"
    name = NAMES.get(code)
    if name is None:
        return code
    before, after = line[:m.start()], line[m.end():]
    quoted = before.endswith(("`", '"')) and after.startswith(("`", '"'))
    return name if quoted else f"`{name}`"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="list files that still hold a code; exit 1 if any")
    parser.add_argument("--write", action="store_true", help="rewrite the files")
    args = parser.parse_args()
    changed, left = [], []
    for path in files():
        text = path.read_text(encoding="utf-8")
        new, kept = rewrite(text)
        if new != text:
            changed.append(path)
            if args.write:
                path.write_text(new, encoding="utf-8")
        left.extend((path, n) for n in kept)
    rel = lambda p: p.relative_to(ROOT).as_posix()  # noqa: E731
    print(f"{len(changed)} file(s) {'rewritten' if args.write else 'with a code to rewrite'}; {len(left)} range line(s) left for a person")
    for path in changed[: 0 if args.write else 200]:
        print("  " + rel(path))
    for path, n in left:
        print(f"  range left: {rel(path)}:{n}")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
