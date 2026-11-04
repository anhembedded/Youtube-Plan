#!/usr/bin/env python3
"""Generate Docs/Status.md, the owner's monitoring page, from the registers (PRO-002 layer 5).

The page is never edited by hand: every line comes from a register that is the single source
of truth (owner queue in Docs/README.md §1a, niches in Docs/Niches/README.md, risks in
Approach §7, questions in Docs/README.md §5, epics in Tasks/README.md).
Usage: status_page.py          write Docs/Status.md
       status_page.py --check  exit 1 if Docs/Status.md is stale (used by check_docs.py)
"""
import glob, os, posixpath, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = "Docs/Status.md"
INDEX = "Docs/README.md"
NICHES = "Docs/Niches/README.md"
APPROACH = "Docs/Project-Management/Initiation-phase/Approach.md"
BOARD = "Tasks/README.md"


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def section(text, start, stop=r"\n#{2,3} "):
    i = text.find(start)
    if i < 0:
        return ""
    rest = text[i + len(start):]
    m = re.search(stop, rest)
    return rest[: m.start()] if m else rest


def rows(block):
    """Table rows of a block, as lists of cells, header and separator removed."""
    out = []
    for line in block.splitlines():
        if not line.startswith("|"):
            if out:
                break
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if set("".join(cells)) <= set(":- "):
            continue
        out.append(cells)
    return out[1:]


def relink(cell, src):
    """Rewrite relative links of a cell from the folder of src to the folder of OUT."""
    def fix(m):
        target, anchor = m.group(1), m.group(2) or ""
        if re.match(r"^[a-z]+:", target) or target.startswith("#"):
            return m.group(0)
        dest = posixpath.normpath(posixpath.join(posixpath.dirname(src), target))
        return "](" + posixpath.relpath(dest, posixpath.dirname(OUT)) + anchor + ")"
    return re.sub(r"\]\(([^)#\s]+)(#[^)\s]*)?\)", fix, cell)


def table(header, body):
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join(":---" for _ in header) + " |"]
    lines += ["| " + " | ".join(r) + " |" for r in body]
    return "\n".join(lines) if body else "_Không có._"


def generate():
    index, niches, approach, board = read(INDEX), read(NICHES), read(APPROACH), read(BOARD)
    queue = [[relink(c, INDEX) for c in r] for r in rows(section(index, "### 1a. Waiting for the owner"))]
    niche_rows = [[relink(c, NICHES) for c in r] for r in rows(section(niches, "## Các ngách"))]
    risks = []
    for r in rows(section(approach, "## 7. Risk register", r"\n### ")):
        if len(r) >= 5 and "Closed" not in r[-1] and re.search(r"Very high|High", r[2].split("(")[0]):
            risks.append([r[0], relink(r[1], APPROACH), r[2].split("(")[0].strip()])
    questions = []
    for r in rows(section(index, "## 5. Open-question register")):
        if len(r) >= 6 and "Closed" not in r[-1]:
            questions.append([r[0], relink(r[1], INDEX), r[3], relink(r[-1], INDEX)])
    epics = [[relink(c, BOARD) for c in r] for r in rows(section(board, "## Epics"))]
    published = 0
    for f in glob.glob(os.path.join(ROOT, "Docs/Niches/*/Videos/*/Results.md")):
        if re.search(r"^\*\*Status:\*\* Published\b", open(f, encoding="utf-8").read(), re.M):
            published += 1
    first = "Chưa có video thử nào được đăng." if published == 0 else f"{published} video thử đã đăng."
    derisk = [r for r in epics if "De-risk" in r[1]]
    steps = [f"- Epic De-risk trên bảng: " + ("; ".join(f"{r[0]} ({r[2]})" for r in derisk) if derisk else "chưa mở.")]
    steps.append(f"- Việc chờ owner: {len(queue)} (§1).")
    first = first + "\n" + "\n".join(steps)
    return "\n".join([
        "# Trạng thái dự án",
        "",
        "Trang này sinh tự động từ các sổ đăng ký; không sửa tay. Sửa ở sổ gốc rồi chạy `python3 .github/scripts/status_page.py`.",
        "",
        "## 1. Chờ owner quyết",
        "Nguồn: [Docs/README.md §1a](README.md#1a-waiting-for-the-owner).",
        "",
        table(["Việc", "Phương án", "Khuyến nghị", "Hỏi ngày"], queue),
        "",
        "## 2. Khoảng cách tới video thử đầu tiên",
        first,
        "",
        "## 3. Ngách",
        "Nguồn: [Sổ ngách](Niches/README.md).",
        "",
        table(["Thư mục", "Ngách", "Epic", "Trạng thái"], niche_rows),
        "",
        "## 4. Rủi ro mở, ưu tiên cao",
        "Nguồn: [Approach §7](Project-Management/Initiation-phase/Approach.md#7-risk-register).",
        "",
        table(["ID", "Rủi ro", "Ưu tiên"], risks),
        "",
        "## 5. Câu hỏi mở",
        "Nguồn: [Docs/README.md §5](README.md#5-open-question-register).",
        "",
        table(["ID", "Câu hỏi", "Người trả lời", "Trạng thái"], questions),
        "",
        "## 6. Epic",
        "Nguồn: [Bảng công việc](../Tasks/README.md).",
        "",
        table(["Id", "Epic", "Trạng thái", "Tiếp theo"], epics),
        "",
    ])


def main():
    text = generate()
    path = os.path.join(ROOT, OUT)
    if "--check" in sys.argv:
        current = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        sys.exit(0 if current == text else 1)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
