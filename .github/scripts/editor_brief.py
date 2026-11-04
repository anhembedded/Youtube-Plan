#!/usr/bin/env python3
"""Fill the shot table of every Editor-Brief.md from the script in the same video folder (D-021).

The shot table is never edited by hand: it is copied from the script's section
"## 2. Kịch bản: lời và hình" (columns SC, seconds, voice-over, picture; the fact
column stays in the script), between the markers
<!-- BEGIN SHOTS --> and <!-- END SHOTS --> of the brief.
Usage: editor_brief.py          rewrite every brief
       editor_brief.py --check  exit 1 if a brief is stale (used by check_docs.py)
"""
import glob, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BEGIN, END = "<!-- BEGIN SHOTS -->", "<!-- END SHOTS -->"


def shots(script_text):
    sec = script_text.split("## 2. Kịch bản: lời và hình", 1)
    if len(sec) < 2:
        return None
    body = re.split(r"\n## ", sec[1], maxsplit=1)[0]
    rows = []
    for line in body.splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if cells and re.match(r"SC-\d+", cells[0]) and len(cells) >= 4:
            rows.append(cells[:4])
    out = ["| Cảnh | Giây (ước tính) | Lời đọc (tiếng Anh, từ file giọng) | Hình và chữ trên màn hình |", "| :--- | :--- | :--- | :--- |"]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def build(brief_path):
    folder = os.path.dirname(brief_path)
    scripts = sorted(glob.glob(os.path.join(folder, "S*_*.md")))
    text = open(brief_path, encoding="utf-8").read()
    if BEGIN not in text or END not in text:
        return text, text
    table = None
    for s in scripts:
        table = shots(open(s, encoding="utf-8").read())
        if table:
            break
    if table is None:
        return text, text
    head, rest = text.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    return text, head + BEGIN + "\n" + table + "\n" + END + tail


def main():
    stale = []
    for b in glob.glob(os.path.join(ROOT, "Docs/Niches/*/Videos/*/Editor-Brief.md")):
        old, new = build(b)
        if old != new:
            if "--check" in sys.argv:
                stale.append(os.path.relpath(b, ROOT))
            else:
                open(b, "w", encoding="utf-8").write(new)
                print("wrote " + os.path.relpath(b, ROOT))
    if stale:
        print("stale: " + ", ".join(stale), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
