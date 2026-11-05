#!/usr/bin/env python3
"""Fill the shot table of every Editor-Brief.md from the script in the same video folder (D-021).

The shot table is never edited by hand: it is copied from the script's section
"## 2. Kịch bản: lời và hình" (columns SC, seconds, voice-over, picture; the fact
column stays in the script), between the markers
<!-- BEGIN SHOTS --> and <!-- END SHOTS --> of the brief.
It also checks the asset IDs (VA-n, D-023 era): every VA cited in the script's
section 2 is a row of the script's asset register (its section 7), every file
named in the register exists and its name starts with the ID (VA-01_...), and the brief's section 2 lists exactly the
register's IDs.
Usage: editor_brief.py          rewrite every brief
       editor_brief.py --check  exit 1 if a brief is stale or asset IDs disagree (used by check_docs.py)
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


def section(text, number):
    m = re.search(r"\n## " + str(number) + r"\. [^\n]*\n", text)
    if not m:
        return ""
    return re.split(r"\n## ", text[m.end():], maxsplit=1)[0]


def table_ids(body):
    ids = []
    for line in body.splitlines():
        m = re.match(r"\|\s*(VA-\d+)\s*\|", line)
        if m:
            ids.append((m.group(1), line))
    return ids


def asset_problems(brief_path):
    folder = os.path.dirname(brief_path)
    rel = os.path.relpath(brief_path, ROOT)
    problems = []
    for script in sorted(glob.glob(os.path.join(folder, "S*_*.md"))):
        text = open(script, encoding="utf-8").read()
        register = table_ids(section(text, 7))
        if not register:
            continue
        name = os.path.relpath(script, ROOT)
        reg = {i for i, _ in register}
        if len(reg) != len(register):
            problems.append(name + ": duplicate VA ID in section 7")
        for i, line in register:
            for path in re.findall(r"`((?:images|clips)/[^`]+)`", line):
                if not os.path.exists(os.path.join(folder, path)):
                    problems.append(name + ": " + i + " file missing: " + path)
                elif not os.path.basename(path).startswith(i + "_"):
                    problems.append(name + ": " + i + " file name must start with " + i + "_: " + path)
        for line in section(text, 2).splitlines():
            m = re.match(r"\|\s*(SC-\d+)", line)
            if not m:
                continue
            cited = set(re.findall(r"VA-\d+", line))
            if not cited:
                problems.append(name + ": " + m.group(1) + " cites no asset ID (VA-n)")
            for c in sorted(cited - reg):
                problems.append(name + ": " + m.group(1) + " cites " + c + ", not in section 7")
        brief = {i for i, _ in table_ids(section(open(brief_path, encoding="utf-8").read(), 2))}
        for c in sorted(reg - brief):
            problems.append(rel + ": section 2 lacks " + c + " of the script's register")
        for c in sorted(brief - reg):
            problems.append(rel + ": section 2 has " + c + ", not in the script's register")
        break
    return problems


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
    stale, problems = [], []
    for b in glob.glob(os.path.join(ROOT, "Docs/Niches/*/Videos/*/Editor-Brief.md")):
        problems += asset_problems(b)
        old, new = build(b)
        if old != new:
            if "--check" in sys.argv:
                stale.append(os.path.relpath(b, ROOT))
            else:
                open(b, "w", encoding="utf-8").write(new)
                print("wrote " + os.path.relpath(b, ROOT))
    for p in problems:
        print("asset ID: " + p, file=sys.stderr)
    if stale:
        print("stale: " + ", ".join(stale), file=sys.stderr)
    if stale or problems:
        sys.exit(1)


if __name__ == "__main__":
    main()
