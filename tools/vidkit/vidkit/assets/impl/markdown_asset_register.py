"""An asset register written as a table in a Markdown script."""
from __future__ import annotations

import re
from pathlib import Path

from ..contracts.register import AssetRegister
from ..models.errors import AssetError
from ..models.register import AssetIssue, AssetRecord

__all__ = ["MarkdownAssetRegister"]

FILE = r"`([^`]+\.[A-Za-z][A-Za-z0-9]{1,4})`"      # a file name in backticks: a name (spaces allowed), a dot and an extension that starts with a letter
EMPTY = ("", "-", "\u2014", "\u2013")
# Defaults come from this repo's script template (section 7 "Asset register and rights", IDs VA-nn, licence "In-house" for what the project draws itself,
# dropped rows start with "dropped"); a niche that words them differently passes its own (D-076).


class MarkdownAssetRegister(AssetRegister):
    """The table under the heading that matches `heading` (a regular expression, case-insensitive; it ends at the next heading of the same or a higher level),
    with the ID in the first cell, the asset and its file(s) in backticks in the second, the source in the third and the licence in the fourth. Every word
    that belongs to a niche is a parameter: the ID pattern, the heading, the word that starts the asset cell of a dropped asset and the licences that need no
    file (an asset made in the project). A row whose first cell looks like an ID but cannot be read is an error, never silently skipped.

    >>> MarkdownAssetRegister().read.__name__
    'read'
    """

    def __init__(self, heading: str = r"asset register", id_pattern: str = r"[A-Z]{2,}-\d+", dropped: tuple[str, ...] = ("dropped",),
                 no_file_licences: tuple[str, ...] = ("in-house",)) -> None:
        self._heading, self._id = re.compile(heading, re.I), re.compile(rf"^{id_pattern}$", re.I)
        self._dropped = re.compile(r"^\W*(?:" + "|".join(re.escape(w) for w in dropped) + r")(?!\w)", re.I)
        self._no_file = tuple(w.strip().lower() for w in no_file_licences)
        self._file = re.compile(FILE)

    def read(self, script: Path) -> list[AssetRecord]:
        rows, level, fenced = [], None, False
        for number, line in enumerate(Path(script).read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                fenced = not fenced
            if fenced or line.lstrip().startswith("```"):
                continue
            head = re.match(r"^(#+)\s", line)
            if head:
                if level is None and self._heading.search(line):
                    level = len(head.group(1))
                elif level is not None and len(head.group(1)) <= level:
                    level = None
                continue
            if level is not None and line.lstrip().startswith("|"):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if self._id.match(cells[0].strip("*_` ")):
                    rows.append(self._record(cells, script, number))
        if not rows:
            raise AssetError("no asset register found in the script", file=str(script), fix=f"add a table under a heading that matches {self._heading.pattern!r}")
        return rows

    def _record(self, cells: list[str], script: Path, number: int) -> AssetRecord:
        if len(cells) < 4:
            raise AssetError(f"the register row of {cells[0]} has {len(cells)} cells, 4 are needed", file=f"{script}:{number}",
                             fix="write the ID, the asset with its file, the source and the licence")
        return AssetRecord(cells[0].strip("*_` "), tuple(self._file.findall(cells[1])), cells[2], cells[3], dropped=bool(self._dropped.search(cells[1])))

    def check(self, records: list[AssetRecord], root: Path) -> list[AssetIssue]:
        issues, seen = [], set()
        for r in records:
            if r.id in seen:
                issues.append(AssetIssue(r.id, "the ID appears twice in the register"))
            seen.add(r.id)
            if r.dropped:
                continue
            made_here = r.licence.strip().lower() in self._no_file
            named = [f for f in r.files if re.match(re.escape(r.id) + r"(?![A-Za-z0-9])", Path(f).name)]   # `VA-1` must not match `VA-10_x.jpg`
            if not named and not made_here:
                issues.append(AssetIssue(r.id, "no file named with the asset ID (files must start with it)", ", ".join(r.files) or None))
            for f in named:
                inside = (Path(root) / f).resolve().is_relative_to(Path(root).resolve())
                if not inside:
                    issues.append(AssetIssue(r.id, "file is outside the video folder", f))
                elif not (Path(root) / f).is_file():
                    issues.append(AssetIssue(r.id, "file does not exist", f))
            for name, value in (("source", r.source), ("licence", r.licence)):
                if value.strip() in EMPTY:
                    issues.append(AssetIssue(r.id, f"{name} is not recorded"))
        return issues
