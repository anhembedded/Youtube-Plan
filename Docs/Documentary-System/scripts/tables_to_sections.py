#!/usr/bin/env python3
"""tables_to_sections.py - rewrite the Markdown tables of a document as sections and bullet lists.

Why: a wide table is hard to read and edit in a text editor (one long line per row). The video documents 01..08
(and TRACKING, Results, DECISIONS, Publish-Pack) use sections instead:

* a table of three or more columns becomes one sub-section per row:
      #### `S01`                      <- the first cell, one heading level below the current heading
      - **Beat:** B01                 <- one bullet per other column, in column order
      - **Duration:** 0:00 - 0:04
* a table of two columns (field | value) becomes a bullet list:
      - **Field:** value
* the original column headers are kept once, in a comment above the first item, so the hints are not lost.

Parsers (check_voice_sync.py, storyboard_html.py, prepublish.py) read the bullets in column order.
Tables inside code fences are left alone. Line endings of the input file are kept.

Usage:  python tables_to_sections.py FILE [FILE ...]      (rewrites in place)
        python tables_to_sections.py --check FILE         (exit 1 when a table is left)
"""
import re
import sys

SEP_RE = re.compile(r"^\|\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
HEAD_RE = re.compile(r"^(#{1,6})\s")


FALLBACK_RE = re.compile(r"(\[Asset Spec mới:[^\]\n]*?)(?<!\\)\|(?=\s*FALLBACK:)")
KEEP_HINT_RE = re.compile(r"[%≤≥<>/]|giây|\bdB\b|LUFS|\bs\b|\d")


def split_cells(line):
    line = FALLBACK_RE.sub(r"\1\\|", line.strip())   # old storyboards: an unescaped pipe before FALLBACK: belongs to the asset cell
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"):
        line = line[:-1]
    cells, cur, i = [], "", 0
    while i < len(line):
        if line[i] == "\\" and i + 1 < len(line) and line[i + 1] == "|":
            cur += "|"
            i += 2
            continue
        if line[i] == "|":
            cells.append(cur.strip())
            cur = ""
        else:
            cur += line[i]
        i += 1
    cells.append(cur.strip())
    return cells


def plain(cell):
    cell = re.sub(r"^\*\*(.*)\*\*$", r"\1", cell.strip())
    return cell.replace("<br>", " ").replace("<br/>", " ").strip()


def label_of(header):
    """Header text without a parenthetical code name, but a unit or a list of allowed values stays in the label."""
    h = plain(header)
    m = re.search(r"\s+\((.*)\)\s*$", h)
    if m and not KEEP_HINT_RE.search(m.group(1)):
        h = h[:m.start()].strip()                # "Cỡ cảnh (`Framing`)" -> "Cỡ cảnh"
    return h or plain(header)


def convert_table(rows, level, used):
    header, body = rows[0], rows[2:]
    cols = len(header)
    out = ["<!-- Trường: " + " · ".join(plain(h) for h in header).replace("-->", "- ->") + " -->"]
    if cols <= 2:
        for r in body:
            r = r + [""] * (cols - len(r))
            out.append(("- **%s:** %s" % (plain(r[0]), r[1].strip() if cols > 1 else "")).rstrip())
        return out
    lvl = min(level + 1, 6)
    labels = [label_of(h) for h in header]
    for n, r in enumerate(body):
        if len(r) > cols:                        # never drop a cell: the extra ones stay in the last field
            sys.stderr.write("warning: row %r has %d cells for %d columns; extras joined to the last field\n" % (r[0], len(r), cols))
            r = r[:cols - 1] + [" | ".join(r[cols - 1:])]
        r = r + [""] * (cols - len(r))
        if n:
            out.append("")
        title = plain(r[0])
        if title in ("", "—", "-"):
            title = "Dòng %d" % (n + 1)
        if title in used and len(r) > 1 and plain(r[1]):   # a repeated heading gets its second cell: "`S01` — A"
            title = "%s — %s" % (title, plain(r[1])[:40].strip())
        used.add(title)
        out.append("#" * lvl + " " + title)
        for lab, val in zip(labels[1:], r[1:]):
            out.append(("- **%s:** %s" % (lab, val.strip())).rstrip())
    return out


def convert(text):
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.replace("\r\n", "\n").split("\n")
    out, i, fence, level = [], 0, False, 1
    used = set()                                  # row headings already written under the current section heading
    while i < len(lines):
        ln = lines[i]
        if ln.lstrip().startswith("```"):
            fence = not fence
        m = HEAD_RE.match(ln)
        if m and not fence:
            level = len(m.group(1))
            used = set()
        if (not fence and ln.startswith("|") and i + 1 < len(lines) and SEP_RE.match(lines[i + 1])):
            j, rows = i, []
            while j < len(lines) and lines[j].startswith("|"):
                rows.append(split_cells(lines[j]))
                j += 1
            if len(rows) >= 3:
                if out and out[-1].strip() != "":
                    out.append("")
                out.extend(convert_table(rows, level, used))
                i = j
                k = j
                while k < len(lines) and lines[k].strip() == "":
                    k += 1
                if len(rows[0]) >= 3 and k < len(lines) and not lines[k].startswith("#") and lines[k].strip() != "---":
                    # text that followed the table must not read as part of its last item
                    out.extend(["", "#" * min(level + 1, 6) + " Phần còn lại của mục"])
                continue
        out.append(ln)
        i += 1
    return nl.join(out)


def tables_left(text):
    fence, n = False, 0
    lines = text.split("\n")
    for i, ln in enumerate(lines[:-1]):
        if ln.lstrip().startswith("```"):
            fence = not fence
        if not fence and ln.startswith("|") and SEP_RE.match(lines[i + 1]):
            n += 1
    return n


def main(argv):
    check = "--check" in argv
    files = [a for a in argv if not a.startswith("--")]
    bad = 0
    for f in files:
        raw = open(f, "rb").read().decode("utf-8")
        if check:
            n = tables_left(raw.replace("\r\n", "\n"))
            if n:
                print("%s: %d table(s) left" % (f, n))
                bad += 1
            continue
        new = convert(raw)
        if new != raw:
            open(f, "wb").write(new.encode("utf-8"))
            print("rewrote", f)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
