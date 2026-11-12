"""An asset register written as a table in a Markdown script."""
from __future__ import annotations

import re
from pathlib import Path

from ..contracts.register import AssetRegister
from ..models.errors import AssetError
from ..models.register import AssetIssue, AssetRecord

__all__ = ["MarkdownAssetRegister"]

FILE = r"`([^`\s]+\.[A-Za-z0-9]{2,5})`"          # a file name in backticks: a name, a dot and an extension
EMPTY = ("", "-", "—", "–")


class MarkdownAssetRegister(AssetRegister):
    """The table under the heading that matches `heading` (a regular expression, case-insensitive), with the ID in the first cell, the asset and its
    file(s) in backticks in the second, the source in the third and the licence in the fourth. Every word that identifies a niche's own habits is a
    parameter: the ID pattern, the heading, the words that mark a dropped asset and the licences that need no file (an asset made in the project).

    >>> MarkdownAssetRegister().read.__name__
    'read'
    """

    def __init__(self, heading: str = r"asset register", id_pattern: str = r"[A-Z]{2,}-\d+", dropped: tuple[str, ...] = ("dropped",),
                 no_file_licences: tuple[str, ...] = ("in-house",)) -> None:
        self._heading, self._id, self._dropped, self._no_file = re.compile(heading, re.I), re.compile(rf"^{id_pattern}$"), dropped, no_file_licences
        self._file = re.compile(FILE)

    def read(self, script: Path) -> list[AssetRecord]:
        lines, rows, inside = Path(script).read_text(encoding="utf-8").splitlines(), [], False
        for line in lines:
            if line.lstrip().startswith("#"):
                inside = bool(self._heading.search(line))
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if inside and len(cells) >= 4 and self._id.match(cells[0]):
                rows.append(self._record(cells))
        if not rows:
            raise AssetError("no asset register found in the script", file=str(script), fix=f"add a table under a heading that matches {self._heading.pattern!r}")
        return rows

    def _record(self, cells: list[str]) -> AssetRecord:
        text = " ".join(cells).lower()
        return AssetRecord(cells[0], tuple(self._file.findall(cells[1])), cells[2], cells[3], dropped=any(w.lower() in text for w in self._dropped))

    def check(self, records: list[AssetRecord], root: Path) -> list[AssetIssue]:
        issues = []
        for r in records:
            if r.dropped:
                continue
            made_here = r.licence.strip().lower() in self._no_file
            named = [f for f in r.files if Path(f).name.startswith(r.id)]      # other files in the row (a generator script, a data file) are references
            if not named and not made_here:
                issues.append(AssetIssue(r.id, "no file named with the asset ID (files must start with it)", ", ".join(r.files) or None))
            issues.extend(AssetIssue(r.id, "file does not exist", f) for f in named if not (Path(root) / f).is_file())
            for name, value in (("source", r.source), ("licence", r.licence)):
                if value.strip() in EMPTY:
                    issues.append(AssetIssue(r.id, f"{name} is not recorded"))
        return issues
