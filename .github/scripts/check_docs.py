#!/usr/bin/env python3
"""Mechanical checks for the project documents (Docs/, Tasks/, .agents/).

Enforces the rules that can be checked without judgement: links and anchors,
IDs cited but never defined, the assumption log and the source register,
the document map and the board, project documents free of AI-process words, the assumption backbone (epic folders hold only planning, settled assumptions and closed risks cite their evidence, no hardcoded charter-ID ranges in assistant files, niche Discover has its Clarify trace),
Executable Task Contract classification and Definition of Ready (DoR) structural completeness on Ready tasks (structural check only, never a substitute for substantive quality review),
and no secrets. Exit code 1 lists every finding; 0 means all checks passed.
Rules: .agents/rules/document-rules.md; checks: .agents/skills/pm/references/framework.md §5.

Usage: python3 .github/scripts/check_docs.py [--extract-mermaid DIR] [--diff] [--jobs N]
"""
import argparse
from concurrent.futures import ProcessPoolExecutor
import glob
import hashlib
import json
import os
import re
import subprocess
import sys
import urllib.parse

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
INDEX = "Docs/README.md"
CLARIFY = "Docs/Project-Management/Initiation-phase/Clarify/Clarify.md"
APPROACH = "Docs/Project-Management/Initiation-phase/Approach.md"
BOARD = "Tasks/README.md"
FENCE = re.compile(r"```.*?```", re.S)
INLINE_CODE = re.compile(r"`[^`\n]*`")

findings = []


# D-056: from video 06 the final cut is built locally and stays out of Git; a build manifest locks what was reviewed.
def final_cuts(folder):
    """The rendered cuts in a `final/` folder: Matroska since D-185, MP4 before it."""
    return glob.glob(os.path.join(folder, "*.mkv")) + glob.glob(os.path.join(folder, "*.mp4"))


# Videos made before D-056 keep their final/*.mp4 (owner, 2026-11-11); this list may only shrink.
FINAL_IN_REPO_ALLOWED = {"dong-duong-planetary-deity-2026", "namban-screen-2026", "vietnam-covered-jar-2026", "duc-pho-tunnel-1967"}
MANIFEST_KEYS = ("schema", "lang", "script_file", "script_version", "voice_text_sha256_12", "inputs", "output", "probe", "built_at")


def voice_text_sha12(script_rel):
    """The voice-over text of section 2 of a script, tags removed (the algorithm of the old build.py)."""
    t = read(script_rel)
    m = re.search(r"\n## 2\. [^\n]*\n", t)
    body = t[m.end():].split("\n## ", 1)[0] if m else ""
    out = []
    for line in body.splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        mm = re.match(r"SC-(\d+)", c[0]) if c else None
        if mm and len(c) >= 4:
            out.append("SC-%s:%s" % (mm.group(1), re.sub(r"\s+", " ", re.sub(r"\s*\[[^\]]*\]\s*", " ", c[2])).strip()))
    return hashlib.sha256("\n".join(out).encode("utf-8")).hexdigest()[:12]


def file_sha12(rel):
    h = hashlib.sha256()
    with open(os.path.join(ROOT, rel), "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()[:12]


def text_sha12_variants(rel):
    """For a text input (.srt): the hash of the bytes as stored, with LF line ends, and with CRLF line ends. A manifest written on Windows hashes
    CRLF while Git stores LF; the line ending is not content, so any of the three matches (D-056)."""
    with open(os.path.join(ROOT, rel), "rb") as f:
        b = f.read()
    lf = b.replace(b"\r\n", b"\n")
    return {hashlib.sha256(x).hexdigest()[:12] for x in (b, lf, lf.replace(b"\n", b"\r\n"))}


def read(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        return f.read()


def md_files(*patterns):
    out = []
    for p in patterns:
        out += [os.path.relpath(f, ROOT).replace("\\", "/") for f in glob.glob(os.path.join(ROOT, p), recursive=True)]
    return sorted(set(out))


def count_tables(text):
    """Markdown tables outside code fences: a line starting with `|` followed by a separator line like `| :--- |`."""
    lines, fence, n = text.replace("\r\n", "\n").split("\n"), False, 0
    for i, ln in enumerate(lines[:-1]):
        if ln.lstrip().startswith(("```", "~~~")):
            fence = not fence
        if not fence and ln.lstrip().startswith("|") and re.match(r"^\s*\|\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", lines[i + 1]):
            n += 1
    return n


def fail(path, message):
    findings.append(f"{path}: {message}")


def table_ids(text, pattern):
    """IDs defined as the first cell of a table row."""
    return set(re.findall(r"^\|\s*(" + pattern + r")\s*\|", text, re.M))


def anchors(path):
    text = FENCE.sub("", read(path))
    out = set()
    for heading in re.findall(r"^#+\s+(.*?)\s*$", text, re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")
        out.add(slug)
    return out


def check_links(files):
    for f in files:
        text = FENCE.sub("", read(f))
        for target, anchor in re.findall(r"\]\(([^)#\s]*)(#[^)\s]*)?\)", text):
            if target.startswith(("http://", "https://", "mailto:")) or "{" in target:
                continue
            dest = os.path.normpath(os.path.join(os.path.dirname(f), urllib.parse.unquote(target))).replace("\\", "/") if target else f
            if not os.path.exists(os.path.join(ROOT, dest)):
                fail(f, f"broken link -> {target}")
            elif anchor and dest.endswith(".md") and anchor[1:] not in anchors(dest):
                fail(f, f"broken anchor -> {target}{anchor}")


def check_project_ids(project_files):
    """Clarify, risk, question, decision and source IDs cited must be defined in their home."""
    clarify = read(CLARIFY) if os.path.exists(os.path.join(ROOT, CLARIFY)) else ""
    index = read(INDEX) if os.path.exists(os.path.join(ROOT, INDEX)) else ""
    approach = read(APPROACH) if os.path.exists(os.path.join(ROOT, APPROACH)) else ""
    niche_a = set()
    for nf in md_files("Docs/Niches/*/Research/Discover.md"):
        niche_a |= table_ids(read(nf), r"A\d+")
    local_sources = set()  # a niche or a video keeps its own sources in Sources.md (same SRC number series)
    for sf in md_files("Docs/Niches/*/Sources.md", "Docs/Niches/*/Videos/*/Sources.md"):
        local_sources |= table_ids(read(sf), r"SRC-\d+")
    homes = {
        "Clarify": (table_ids(clarify, r"(?:P|O|DL|G|C|A|AC)\d+") | niche_a, r"(?<![\w-])((?:P|O|DL|G|C|A|AC)\d+)(?![\w-])"),
        "Approach §7": (table_ids(approach, r"R-\d+"), r"(?<![\w-])(R-\d+)(?![\w-])"),
        "the question register": (table_ids(index, r"Q-\d{3}"), r"(?<![\w-])(Q-\d{3})(?![\w-])"),
        "the decision log": (table_ids(index, r"D-\d{3}"), r"(?<![\w-])(D-\d{3})(?![\w-])"),
        "the source register": (table_ids(index, r"SRC-\d+") | local_sources, r"(?<![\w-])(SRC-\d+)(?![\w-])"),
    }
    for f in project_files:
        # IDs of an epic's own documents are cited with the epic ("EPIC-002 AC1"); skip those.
        text = re.sub(r"EPIC-\d{3}[A-Z]?\d*\s+(?:[A-Z]+-?\d+)", "", FENCE.sub("", read(f)))
        for home, (defined, pattern) in homes.items():
            for cited in sorted(set(re.findall(pattern, text)) - defined):
                fail(f, f"{cited} is cited but not defined in {home}")


def check_assumption_log():
    if not os.path.exists(os.path.join(ROOT, INDEX)):
        return
    log = read(INDEX).split("## 6. Assumption log", 1)
    logged = table_ids(log[1], r"(?:EPIC-\d{3}\s+)?A\d+") if len(log) == 2 else set()
    raised = set()
    for f in md_files("Docs/Project-Management/**/*.md"):
        section = re.search(r"### 5\.2 Assumptions(.*?)(?:\n## |\Z)", read(f), re.S)
        if section:
            raised |= table_ids(section.group(1), r"A\d+")
    # A niche's own assumptions live in that niche's Discover (document rules 5).
    for f in md_files("Docs/Niches/*/Research/Discover.md"):
        raised |= table_ids(read(f), r"A\d+")
    for a in sorted(raised - logged):
        fail(INDEX, f"assumption {a} is missing from the assumption log (§6)")
    for a in sorted(logged - raised):
        fail(INDEX, f"assumption log row {a} has no assumption in a project document")


def check_maps():
    index = read(INDEX)
    for f in md_files("Docs/Project-Management/**/*.md", "Docs/Decisions/**/*.md", "Docs/VOCABULARY/*.md"):
        rel = os.path.relpath(os.path.join(ROOT, f), os.path.join(ROOT, "Docs")).replace("\\", "/").replace(" ", "%20")
        if f"({rel})" not in index and f"({rel}#" not in index:
            fail(INDEX, f"document map or decision log does not link {f}")
    board = read(BOARD)
    for epic in sorted(glob.glob(os.path.join(ROOT, "Tasks/epics/EPIC-*/README.md"))):
        rel = os.path.relpath(epic, os.path.join(ROOT, "Tasks")).replace("\\", "/")
        if f"({rel})" not in board:
            fail(BOARD, f"board does not list {os.path.relpath(epic, ROOT).replace(chr(92), '/')}")
    for pro in sorted(glob.glob(os.path.join(ROOT, "Tasks/proposal/PRO-*.md")) + glob.glob(os.path.join(ROOT, "Tasks/backlog/TASK-*.md"))):
        rel = os.path.relpath(pro, os.path.join(ROOT, "Tasks")).replace("\\", "/")
        if f"({rel})" not in board:
            fail(BOARD, f"board does not list {os.path.relpath(pro, ROOT).replace(chr(92), '/')}")


def check_backbone():
    """Cheap, reliable checks of the assumption backbone (PRO-002 R3, owner 2026-11-04)."""
    # 1. An epic folder holds only plan and tracking.
    for d in sorted(glob.glob(os.path.join(ROOT, "Tasks/epics/EPIC-*/*/"))):
        name = os.path.basename(os.path.normpath(d))
        if name not in ("incomplete", "completed", "cancelled", "images"):
            fail(os.path.relpath(d, ROOT), "phase output folder inside an epic; outputs live under Docs/")
    # 2. An assumption marked Holds or False cites the spike or source that settled it.
    if os.path.exists(os.path.join(ROOT, INDEX)):
        log = read(INDEX).split("## 6. Assumption log", 1)
        for line in (log[1].split("\n## ", 1)[0].splitlines() if len(log) == 2 else []):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2 and re.fullmatch(r"(?:EPIC-\d{3}\s+)?A\d+", cells[0]) and re.search(r"\b(Holds|False)\b", cells[-1]):
                if not re.search(r"S-\d|SRC-\d", " ".join(cells[1:])):
                    fail(INDEX, f"assumption {cells[0]} is Holds or False without the spike (S-n) or source (SRC-n) that settled it")
    # 3. A closed risk names what closed it.
    if os.path.exists(os.path.join(ROOT, APPROACH)):
        for line in read(APPROACH).splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5 and re.fullmatch(r"R-\d+", cells[0]) and cells[-1].startswith("Closed"):
                if not re.search(r"D-\d{3}|S-\d|SRC-\d", cells[-1]):
                    fail(APPROACH, f"{cells[0]} is Closed without the decision, spike or source that closed it")
    # 4. Assistant files never hardcode a range of charter IDs (they go stale).
    for f in md_files(".agents/**/*.md") + list(AGENT_FILES):
        if not os.path.exists(os.path.join(ROOT, f)):
            continue
        for n, line in enumerate(INLINE_CODE.sub("", read(f)).splitlines(), 1):
            if re.search(r"\b(?:G|O|AC|P|DL)\d+ ?[–-] ?(?:G|O|AC|P|DL)?\d+\b", line):
                fail(f, f"line {n}: hardcoded range of charter IDs; read Clarify instead")
    # 5. A niche Discover written in the ten-area format has its Clarify trace.
    for f in md_files("Docs/Niches/*/Research/Discover.md"):
        text = read(f)
        if "DA-1" in text and "Đối chiếu Clarify" not in text:
            fail(f, "niche Discover with evidence areas but no 'Đối chiếu Clarify' section (Niche-Criteria §5)")
    # 6. Forward trace (document rules 7b): an open task of the De-risk gate or later cites the IDs it answers.
    trace_id = re.compile(r"\b(?:R-\d+|A\d+|KPI-\d+|C\d+|O\d+|AC\d+|DS-\d+|PB-\d+|Q-\d{3}|G\d+|P\d+|DL\d+|CR-\d+|AX-\d+|CH-\d+)\b")
    for f in md_files("Tasks/epics/*/incomplete/*.md", "Tasks/backlog/*.md"):
        text = read(f)
        if not re.search(r"^\*\*Gate[^*]*:\*\*\s*(De-risk|Plan|Implement|Validate)", text, re.M):
            continue
        m = re.search(r"## 3\. Acceptance criteria\n(.*?)(?=\n## |\Z)", text, re.S)
        if not m or not trace_id.search(m.group(1)):
            fail(f, "De-risk or later task whose acceptance criteria cite no ID they answer (document rules 7b)")
    # 7. A video folder of a niche in De-risk has its brief, and every requirement cites an ID.
    niches = read("Docs/Niches/README.md") if os.path.exists(os.path.join(ROOT, "Docs/Niches/README.md")) else ""
    for d in sorted(glob.glob(os.path.join(ROOT, "Docs/Niches/*/Videos/*/"))):
        niche = os.path.basename(os.path.dirname(os.path.dirname(os.path.normpath(d))))
        row = next((l for l in niches.splitlines() if l.startswith("| [" + niche + "]")), "")
        if "De-risk" not in row or "Bị bỏ" in row:
            continue
        brief = os.path.join(d, "Pilot-Brief.md")
        if not os.path.exists(brief):   # the 8-layer structure (D-141) keeps the brief inside 01_EDITORIAL_DIRECTION.md
            brief = os.path.join(d, "01_EDITORIAL_DIRECTION.md")
        rel = os.path.relpath(d, ROOT)
        if not os.path.exists(brief):
            fail(rel, "video folder of a niche in De-risk without its brief (Pilot-Brief.md or 01_EDITORIAL_DIRECTION.md, document rules 7b)")
            continue
        btext = read(os.path.relpath(brief, ROOT))
        for line in btext.splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 3 and re.fullmatch(r"PB-\d+", cells[0]) and not trace_id.search(cells[2]):
                fail(os.path.relpath(brief, ROOT), f"{cells[0]} cites no ID it answers")
        # the section form of the video templates: `### PB-1` followed by bullets, or a bullet `- **PB-1:** text`
        for pm in re.finditer(r"^#{3,6}[ \t]+(PB-\d+)[ \t]*\n((?:(?!#)[^\n]*(?:\n|\Z))*)", btext, re.M):
            if not trace_id.search(pm.group(2)):
                fail(os.path.relpath(brief, ROOT), f"{pm.group(1)} cites no ID it answers")
        for pm in re.finditer(r"^[-*][ \t]+\*\*(PB-\d+):?\*\*([^\n]*)", btext, re.M):
            if not trace_id.search(pm.group(2)):
                fail(os.path.relpath(brief, ROOT), f"{pm.group(1)} cites no ID it answers")
        # a table row `| ID |`, a bullet `- **ID:**` or a sub-heading `### ID` (the section form of the video templates)
        row_of = lambda oid: r"^(?:\|\s*" + oid + r"\s*\||[-*]\s+\*\*" + oid + r":?\*\*|#{3,6}\s+" + oid + r"\b)"
        # 7b. The brief carries what Discover learned about the viewer: every AX of the niche, and the video's insight.
        niche_discover = os.path.join(ROOT, "Docs/Niches", niche, "Research/Discover.md")
        axs = sorted(set(re.findall(r"^\|\s*(AX-\d+)\s*\|", read(os.path.relpath(niche_discover, ROOT)), re.M))) if os.path.exists(niche_discover) else []
        if axs:
            ax_section = re.search(r"\n## [^\n]*(Trải nghiệm người xem|Audience experience)[^\n]*\n", btext)
            if not ax_section:
                fail(os.path.relpath(brief, ROOT), "no audience-experience section ('Trải nghiệm người xem'): every AX of the niche needs a row (document rules 7b)")
            else:
                sec = btext[ax_section.end():].split("\n## ", 1)[0]
                for ax in axs:
                    if not re.search(row_of(ax), sec, re.M):
                        fail(os.path.relpath(brief, ROOT), f"audience-experience section lacks a row for {ax}")
            if not re.search(row_of("Insight"), btext, re.M):
                fail(os.path.relpath(brief, ROOT), "no 'Insight' row: say in one sentence what the viewer will notice that they did not before (D-035)")
        # 7d. Any video folder in De-risk that has a rendered final cut (final/*.mkv, or an older final/*.mp4) must also have its Publish-Pack.md,
        #     and Publish-Pack.md is mechanically checked against the Audience Experience (AX) and mobile UI rules.
        pp_path = os.path.join(d, "Publish-Pack.md")
        kit_manifests = glob.glob(os.path.join(d, "produce", "VP-*", "build-manifest.json"))
        manifests = glob.glob(os.path.join(d, "build-manifest*.json")) + glob.glob(os.path.join(d, "vi", "build-manifest*.json")) + kit_manifests
        # EPIC-045D (D-141): an 8-layer video keeps its pack per variant, <video>/{long,short}/<lang>/publish/Publish-Pack.md; the pack at the video root is the older layout.
        variant_packs = sorted(glob.glob(os.path.join(d, "long", "*", "publish", "Publish-Pack.md")) + glob.glob(os.path.join(d, "short", "*", "publish", "Publish-Pack.md")))
        if (final_cuts(os.path.join(d, "final")) or manifests) and not os.path.exists(pp_path) and not variant_packs:
            fail(rel, "video folder has a final cut but lacks Publish-Pack.md (at the video root, or at long|short/<lang>/publish/) for copy-paste uploading across YouTube, TikTok and Facebook Reels")
        for vp in variant_packs:
            # the text blocks of a pack are pasted into the upload form, so no internal code may be in them
            vp_rel = os.path.relpath(vp, ROOT)
            for block in re.findall(r"```text\n(.*?)\n```", read(vp_rel), re.S):
                code = re.search(r"\b(?:VA|SC|PB|AX|SRC|VP|TL|BP|CH|DS)-\d+\b|\bD-\d{3}\b", block)
                if code:
                    fail(vp_rel, f"a text block to paste into the upload form holds the internal code {code.group(0)}")
        # 7e. D-056: a final cut in the repository only for the videos made before it; every build manifest is whole and current.
        finals = final_cuts(os.path.join(d, "final")) + final_cuts(os.path.join(d, "vi", "final"))
        if finals and os.path.basename(os.path.normpath(d)) not in FINAL_IN_REPO_ALLOWED:
            fail(rel, "final/*.mkv or final/*.mp4 in the repository: since D-056 the final cut is built locally (build.py) and stays out of Git; commit the build manifest instead")
        for mp in manifests:
            mp_rel = os.path.relpath(mp, ROOT)
            try:
                man = json.loads(read(mp_rel))
            except ValueError as e:
                fail(mp_rel, f"build manifest is not valid JSON: {e}")
                continue
            mm_path = os.path.join(os.path.dirname(mp), "media-manifest.json")
            media_archived = False
            if os.path.exists(mm_path):
                try:
                    media_archived = json.loads(open(mm_path, encoding="utf-8").read()).get("status") == "archived"
                except (OSError, ValueError):
                    media_archived = False
            if mp in kit_manifests:
                # D-083: the manifest of a vidkit build (video-make): every input it names exists and is as it was built (a text input may have either line ending)
                # D-253: if a sibling media-manifest.json has status == "archived", skip existence check on missing off-Git inputs
                for key, inp in man.get("inputs", {}).items():
                    f = inp.get("file") or ""
                    if not f or not os.path.exists(os.path.join(ROOT, f)):
                        if not media_archived:
                            fail(mp_rel, f"vidkit build manifest input '{key}' is missing in the repository: {f}")
                    elif inp.get("sha256_12") not in (text_sha12_variants(f) if f.endswith((".srt", ".json", ".md")) else {file_sha12(f)}):
                        fail(mp_rel, f"input '{key}' ({f}) changed after this build: run video-make again, then review the new cut (D-056)")
                continue
            lacking = [k for k in MANIFEST_KEYS if k not in man]
            if lacking:
                fail(mp_rel, f"build manifest lacks keys {lacking} (D-056)")
                continue
            norm = lambda x: (x or "").replace("\\", "/")        # a manifest written on Windows has backslashes
            man["script_file"] = norm(man["script_file"])
            for _k in man.get("inputs", {}): man["inputs"][_k]["file"] = norm(man["inputs"][_k].get("file"))
            if not os.path.exists(os.path.join(ROOT, man["script_file"])):
                fail(mp_rel, f"build manifest names a script that does not exist: {man['script_file']}")
            elif voice_text_sha12(man["script_file"]) != man["voice_text_sha256_12"]:
                fail(mp_rel, "the spoken text of the script changed after this build: build again, then review the new cut (D-056, CS-008)")
            for key in ("voice", "subtitles"):
                inp = man["inputs"].get(key, {})
                if not inp.get("file") or not os.path.exists(os.path.join(ROOT, inp["file"])):
                    if not media_archived:
                        fail(mp_rel, f"build manifest input '{key}' is missing in the repository: {inp.get('file')}")
                elif inp.get("sha256_12") not in (text_sha12_variants(inp["file"]) if inp["file"].endswith(".srt") else {file_sha12(inp["file"])}):
                    fail(mp_rel, f"input '{key}' ({inp['file']}) changed after this build: build again (D-056)")
        if os.path.exists(pp_path):
            pp_rel = os.path.relpath(pp_path, ROOT)
            pp_text = read(pp_rel)
            for req_id in ("AX-1", "AX-7", "AX-8", "AX-9", "AX-10", "SRC-204"):
                if req_id not in pp_text:
                    fail(pp_rel, f"Publish-Pack.md lacks required audience/evidence trace ID {req_id} (document rules 7b)")
            cap_hdrs = [h for h in ("### 2.1.", "### 3.1.") if h in pp_text] or ["### 2.1."]
            for sec_hdr in cap_hdrs:
                m_cap = re.search(re.escape(sec_hdr) + r"[^\n]*\n+```text\n(.*?)\n```", pp_text, re.S)
                if not m_cap:
                    fail(pp_rel, f"missing ```text``` block under {sec_hdr}")
                else:
                    paras = m_cap.group(1).strip().split("\n\n")
                    if len(paras) < 2 or len(paras[0].splitlines()[0]) > 90:
                        fail(pp_rel, f"{sec_hdr} caption must have Line 1 <= 90 chars followed by a blank line before sources so it does not cover mobile video (AX-1, D-029)")
            pin_hdrs = ["### 1.5."] + ([h for h in ("### 2.3.", "### 3.3.") if h in pp_text] or ["### 2.3."])
            for pin_hdr in pin_hdrs:
                m_pin = re.search(re.escape(pin_hdr) + r"[^\n]*\n+```text\n(.*?)\n```", pp_text, re.S)
                if not m_pin:
                    fail(pp_rel, f"missing ```text``` block under {pin_hdr}")
                else:
                    paras = m_pin.group(1).strip().split("\n\n")
                    if len(paras) < 2 or not paras[0].strip().endswith("?") or not paras[1].strip().startswith("Sources:"):
                        fail(pp_rel, f"{pin_hdr} pinned comment must separate Paragraph 1 (viewer question ending with '?' for AX-9) from Paragraph 2 ('Sources: ...' for AX-8) with a blank line")
        if final_cuts(os.path.join(d, "final")):
            for script in glob.glob(os.path.join(d, "S*_*.md")):
                s_rel = os.path.relpath(script, ROOT)
                s_text = read(s_rel)
                sec7 = re.search(r"\n## 7\.[^\n]*\n(.*?)(?:\n## |\Z)", s_text, re.S)
                if sec7:
                    for line in sec7.group(1).splitlines():
                        cells = [c.strip() for c in line.strip().strip("|").split("|")]
                        if len(cells) >= 5 and re.fullmatch(r"VA-\d+", cells[0]):
                            if "chưa làm" in cells[1].lower() or cells[4] in ("", "—", "-"):
                                fail(s_rel, f"a final cut exists, but §7 asset row {cells[0]} still says 'chưa làm' or has an empty check date (SRC-248 state drift guard)")
        # 7c. The script the owner is asked to approve is the version last reviewed (D-035, CS-008).
        for script in glob.glob(os.path.join(d, "S*_*.md")):
            stext = read(os.path.relpath(script, ROOT))
            ver = re.search(r"^\|\s*Version\s*\|\s*(\d+\.\d+)", stext, re.M)
            status = re.search(r"^\|\s*Status\s*\|([^\n]*)", stext, re.M)
            if not ver or not status or "chờ owner duyệt" not in status.group(1):
                continue
            rev = re.search(r"\n## 10\.[^\n]*\n(.*?)(?:\n## |\Z)", stext, re.S)
            rows = [l for l in (rev.group(1).splitlines() if rev else []) if l.startswith("|") and not l.startswith("| :") and not l.startswith("| Lần")]
            if not rows or ("bản " + ver.group(1)) not in rows[-1]:
                fail(os.path.relpath(script, ROOT), f"waits for the owner at version {ver.group(1)}, but the last review row (section 10) does not name 'bản {ver.group(1)}': review the version you send (CS-008)")
        # 7a. The brief traces every active project objective and acceptance criterion (O, AC of Clarify).
        m = re.search(r"\n## [^\n]*(Truy vết mục tiêu|Objective trace)[^\n]*\n", btext)
        if not m:
            fail(os.path.relpath(brief, ROOT), "no objective trace section ('Truy vết mục tiêu'): every O and AC of Clarify needs a row")
        else:
            section = btext[m.end():].split("\n## ", 1)[0]
            for oid in clarify_objectives():
                if not re.search(row_of(oid), section, re.M):
                    fail(os.path.relpath(brief, ROOT), f"objective trace lacks a row for {oid}")
    # 7e. A video document marked `<!-- LAYOUT: SECTIONS` uses sections and bullets, never a Markdown table (D-237).
    #     The marker comes from the artifact templates, so documents of older videos (no marker) keep their tables.
    for vf in sorted(glob.glob(os.path.join(ROOT, "Docs/Niches/*/Videos/**/*.md"), recursive=True)):
        vrel = os.path.relpath(vf, ROOT)
        vtext = read(vrel)
        if "<!-- LAYOUT: SECTIONS" in vtext:
            ntab = count_tables(vtext)
            if ntab:
                fail(vrel, f"{ntab} Markdown table(s) in a document marked 'LAYOUT: SECTIONS': write sections and bullets (Docs/Documentary-System/scripts/tables_to_sections.py converts them, D-237)")
    # 8. Research vs. Official directory separation (document rules 2b):
    #    - Project level: Discover/Frameworks/README.md indexes official frameworks and links back to ../Research/
    #    - Niche level (in De-risk): Docs/Niches/<niche>/Channel/README.md indexes official CH-n / AX-n specs and links back to ../Research/
    fw_idx = "Docs/Project-Management/Initiation-phase/Discover/Frameworks/README.md"
    if not os.path.exists(os.path.join(ROOT, fw_idx)):
        fail(fw_idx, "missing project-level official frameworks index (document rules 2b)")
    elif "../Research/" not in read(fw_idx):
        fail(fw_idx, "project-level official frameworks index does not link back to ../Research/ (document rules 2b)")
    for d in sorted(glob.glob(os.path.join(ROOT, "Docs/Niches/*/"))):
        niche = os.path.basename(os.path.normpath(d))
        row = next((l for l in niches.splitlines() if l.startswith("| [" + niche + "]")), "")
        if "Gate 2 đã duyệt" not in row or "De-risk" not in row or "Bị bỏ" in row:
            continue
        ch_idx = f"Docs/Niches/{niche}/Channel/README.md"
        if not os.path.exists(os.path.join(ROOT, ch_idx)):
            fail(ch_idx, f"active De-risk niche {niche} lacks official Channel/README.md index separated from Research/ (document rules 2b)")
        else:
            ch_text = read(ch_idx)
            if "../Research/" not in ch_text or not re.search(r"\bCH-\d+\b", ch_text):
                fail(ch_idx, "official Channel/README.md must index CH-n IDs and link back to ../Research/ (document rules 2b)")


def clarify_objectives():
    """Active O and AC IDs of Clarify (rows not withdrawn)."""
    path = "Docs/Project-Management/Initiation-phase/Clarify/Clarify.md"
    if not os.path.exists(os.path.join(ROOT, path)):
        return []
    ids = []
    for line in read(path).splitlines():
        m = re.match(r"\|\s*((?:O|AC)\d+)\s*\|", line)
        if m and "Rút lại" not in line and "Withdrawn" not in line and m.group(1) not in ids:
            ids.append(m.group(1))
    return ids


def check_status_page():
    """Docs/Status.md is generated from the registers and must be current (PRO-002 layer 5)."""
    import subprocess
    script = os.path.join(ROOT, ".github/scripts/status_page.py")
    if not os.path.exists(script):
        fail(".github/scripts/status_page.py", "missing; Docs/Status.md cannot be checked")
    elif subprocess.run([sys.executable, script, "--check"]).returncode != 0:
        fail("Docs/Status.md", "stale; run python3 .github/scripts/status_page.py")
    brief = os.path.join(ROOT, ".github/scripts/editor_brief.py")
    if os.path.exists(brief) and subprocess.run([sys.executable, brief, "--check"]).returncode != 0:
        fail("Docs/Niches/*/Videos/*/Editor-Brief.md", "shot table stale or asset IDs (VA-n) disagree with the script; see the lines above, run python3 .github/scripts/editor_brief.py")


def check_file_sizes():
    """D-028: video and image files may live in the repository, each under 50 MiB (GitHub warns above it, SRC-186)."""
    limit = 50 * 1024 * 1024
    for base, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "node_modules", "build")]
        for n in names:
            path = os.path.join(base, n)
            if not os.path.islink(path) and os.path.getsize(path) >= limit:
                fail(os.path.relpath(path, ROOT), "file over 50 MiB (D-028); lower the bitrate or keep it outside the repository")


def check_skill_sizes():
    """EPIC-015D: assistant skills (.agents/skills/*/SKILL.md) must stay concise (under 15 KB)."""
    limit = 15 * 1024
    for path in md_files(".agents/skills/*/SKILL.md"):
        full = os.path.join(ROOT, path)
        if not os.path.islink(full) and os.path.getsize(full) > limit:
            size_kb = os.path.getsize(full) / 1024
            fail(path, f"skill file size {size_kb:.1f} KB exceeds 15 KB ceiling (EPIC-015D)")


NICHE_LEAK_RE = re.compile(
    r"\b(AMN-\d+|Museum-Object-Stories|Vietnam-War-Vietnamese-Eyes|"
    r"English-Learning-System|World-Tales-Retold-Vietnamese|"
    r"Best-Practice-Visuals|Channel-vi|Object-Pool|"
    r"gulf-of-tonkin-1964|lam-di-vu-trong-phung|lao-hac-nam-cao)\b"
)


def check_skill_niche_agnostics():
    """Global skills (.agents/skills/*/SKILL.md) must stay strictly niche-agnostic."""
    for path in md_files(".agents/skills/*/SKILL.md"):
        text = read(path)
        for m in NICHE_LEAK_RE.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            fail(path, f"line {line_no}: niche-specific reference '{m.group(0)}' in global SKILL.md (move to Docs/Niches/<niche>/rules/<skill>.md)")


def check_resume():
    """CLAUDE.md, Starting a session: every in-progress task says where to pick it up, so a new session knows the next action."""
    for path in md_files("Tasks/**/incomplete/*.md", "Tasks/backlog/*.md"):
        text = read(path)
        if re.search(r"^\*\*Status:\*\*\s*🟡", text, re.M) and not re.search(r"^## Resume", text, re.M):
            fail(path, "task In progress without a '## Resume' section (last verified result, unchecked criteria, blocker, next action)")


HTML_COMMENT = re.compile(r"<!--.*?-->", re.S)
MODEL_NAME_RE = re.compile(
    r"\b(?:gpt-[345][\w.-]*|gpt4[\w.-]*|o1(?:-\w+)?|o3(?:-\w+)?|claude(?:-[\w.-]+)?|opus|sonnet|haiku|gemini-[1234][\w.-]*|deepseek(?:-[\w.-]+)?)\b",
    re.I,
)


def _md_table_data_rows(block):
    """Return data rows (each a list of stripped cell strings) from the first Markdown table in block."""
    out = []
    seen_header = False
    for line in block.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if out:
                break
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", s.strip("|"))]
        if set("".join(cells)) <= set(":- "):
            continue
        if not seen_header:
            seen_header = True
            continue
        out.append(cells)
    return out


def validate_task_contract_text(path, text):
    """Mechanical structural validation of an Executable Task Contract (.agents/skills/task-runner/references/task-contract.md).

    Enforces classification headers and Definition of Ready (DoR) structural completeness on Execution tasks marked Ready.
    Legacy tasks without classification headers are skipped for backward compatibility.
    Note: structural compliance does not certify substantive design or execution quality (Constitution invariant 4).
    """
    local_findings = []

    def err(msg):
        local_findings.append(f"{path}: {msg}")

    clean = HTML_COMMENT.sub("", text)
    m_type = re.search(r"^\*\*Task type:\*\*\s*(.+?)\s*$", clean, re.M)
    m_reas = re.search(r"^\*\*Reasoning demand:\*\*\s*(.+?)\s*$", clean, re.M)
    m_ready = re.search(r"^\*\*Readiness:\*\*\s*(.+?)\s*$", clean, re.M)

    # Backward compatibility: legacy pre-contract tasks have none of the three headers.
    if not (m_type or m_reas or m_ready):
        return local_findings

    if not m_type:
        err("missing required classification header '**Task type:**' (Research / Design / Execution / Review)")
    if not m_reas:
        err("missing required classification header '**Reasoning demand:**' (Low / Medium / High)")
    if not m_ready:
        err("missing required classification header '**Readiness:**' (Draft / Ready / Blocked)")
    if local_findings:
        return local_findings

    for hdr_name, hdr_val in (("Task type", m_type.group(1)), ("Reasoning demand", m_reas.group(1)), ("Readiness", m_ready.group(1))):
        mm = MODEL_NAME_RE.search(hdr_val)
        if mm:
            err(f"hardcoded model name '{mm.group(0)}' in '**{hdr_name}:**'; classify by task type and reasoning demand instead")

    t_match = re.match(r"^(Research|Design|Execution|Review)\b", m_type.group(1))
    if not t_match:
        err(f"invalid Task type '{m_type.group(1)}'; expected Research / Design / Execution / Review")
    r_match = re.match(r"^(Low|Medium|High)\b", m_reas.group(1))
    if not r_match:
        err(f"invalid Reasoning demand '{m_reas.group(1)}'; expected Low / Medium / High")
    rd_match = re.match(r"^(Draft|Ready|Blocked)\b", m_ready.group(1))
    if not rd_match:
        err(f"invalid Readiness '{m_ready.group(1)}'; expected Draft / Ready / Blocked")
    if not (t_match and r_match and rd_match):
        return local_findings

    task_type = t_match.group(1)
    readiness = rd_match.group(1)
    m_status = re.search(r"^\*\*Status:\*\*\s*(.+?)\s*$", clean, re.M)
    status_val = m_status.group(1) if m_status else ""
    is_in_progress = "🟡" in status_val or "In progress" in status_val
    is_done = "✅" in status_val or "Done" in status_val
    is_backlog = "🔵" in status_val or "Backlog" in status_val

    if task_type == "Execution" and is_in_progress and readiness == "Draft":
        err("Execution task is In progress while Readiness is Draft; must pass Definition of Ready (Readiness: Ready) before execution")
    if task_type == "Execution" and is_done and readiness != "Ready":
        err("completed Execution task must have Readiness: Ready")

    if readiness != "Ready":
        return local_findings

    # Every Ready task must have all template braces filled.
    unbraced = INLINE_CODE.sub("", FENCE.sub("", clean))
    if re.search(r"\{[^{}\n]+\}", unbraced):
        err("task marked Readiness: Ready still contains unreplaced template placeholder '{...}'")

    # DoR-1: Required inputs
    m_inp = re.search(r"^### 1\.3 Required inputs\b[^\n]*\n(.*?)(?=\n### |\n## |\Z)", clean, re.M | re.S)
    if not m_inp:
        err("task marked Ready lacks '### 1.3 Required inputs' section (DoR-1)")
    else:
        inp_body = m_inp.group(1)
        inp_rows = _md_table_data_rows(inp_body)
        if not inp_rows:
            err("task marked Ready has no data rows in '### 1.3 Required inputs' table (DoR-1)")
        else:
            has_auth = False
            for idx, row in enumerate(inp_rows, 1):
                if len(row) < 4 or any(not c for c in row[:4]):
                    err(f"'### 1.3 Required inputs' row {idx} must have 4 non-empty cells (Input path, Section / Scope, Role, Baseline / Effective version) (DoR-1)")
                elif row[1].strip().lower() in ("tbd", "n/a", "none", "—", "-", "?"):
                    err(f"'### 1.3 Required inputs' row {idx} must specify an exact section, symbol, line range or scope instead of '{row[1]}' (DoR-1)")
                elif not re.search(r"\b(Authoritative|Reference)\b", row[2]):
                    err(f"'### 1.3 Required inputs' row {idx} role '{row[2]}' must specify Authoritative or Reference (DoR-1)")
                elif re.search(r"\bAuthoritative\b", row[2]):
                    has_auth = True
            if not has_auth:
                err("'### 1.3 Required inputs' must include at least one Authoritative input (DoR-1)")
        if re.search(r"\bTODO\b", inp_body):
            err("'### 1.3 Required inputs' contains unresolved TODO in a Ready task (DoR-1)")

    # DoR-2: Bounded scope
    m_scope = re.search(r"^### 1\.4 Scope\b[^\n]*\n(.*?)(?=\n### |\n## |\Z)", clean, re.M | re.S)
    if not m_scope:
        err("task marked Ready lacks '### 1.4 Scope' section (DoR-2)")
    else:
        scope_body = m_scope.group(1)
        if not re.search(r"\*\*In-scope:\*\*\s*\S+", scope_body):
            err("'### 1.4 Scope' lacks non-empty '**In-scope:**' (DoR-2)")
        if not re.search(r"\*\*Out-of-scope:\*\*\s*\S+", scope_body):
            err("'### 1.4 Scope' lacks non-empty '**Out-of-scope:**' (DoR-2)")
        if not re.search(r"\*\*(?:Invariants to preserve|Constraints to preserve[^*]*):\*\*\s*\S+", scope_body):
            err("'### 1.4 Scope' lacks non-empty '**Invariants to preserve:**' (DoR-2)")
        if re.search(r"\bTODO\b", scope_body):
            err("'### 1.4 Scope' contains unresolved TODO in a Ready task (DoR-2)")

    # DoR-3, DoR-4, DoR-5, DoR-6 strictly enforced for Execution tasks marked Ready
    if task_type == "Execution":
        m_sol = re.search(r"^### 4\.1 Selected solution\b[^\n]*\n(.*?)(?=\n### |\n## |\Z)", clean, re.M | re.S)
        if not m_sol:
            err("Execution task marked Ready lacks '### 4.1 Selected solution' section (DoR-3)")
        else:
            sol_body = m_sol.group(1)
            if not re.search(r"\*\*(?:Locked option / approach|Selected solution|Selected option[^*]*):\*\*\s*\S+", sol_body):
                err("'### 4.1 Selected solution' lacks non-empty '**Locked option / approach:**' (DoR-3)")
            if not re.search(r"\*\*Rationale:\*\*\s*\S+", sol_body):
                err("'### 4.1 Selected solution' lacks non-empty '**Rationale:**' (DoR-3)")
            m_auth = re.search(r"\*\*Decision / authority reference:\*\*\s*(.+?)\s*$", sol_body, re.M)
            if not m_auth or m_auth.group(1).strip() in ("", "None", "—", "-", "TBD"):
                err("'### 4.1 Selected solution' lacks a valid '**Decision / authority reference:**' (DoR-3)")
            if re.search(r"\bTODO\b|\bQ-\d{3}\b|waiting for (?:the )?owner|chờ owner|need to ask", sol_body, re.I):
                err("Execution task marked Ready has unresolved decision, Q-nnn or TODO in '### 4.1 Selected solution' (DoR-4)")

        m_plan = re.search(r"^### 4\.2 Execution plan\b[^\n]*\n(.*?)(?=\n### |\n## |\Z)", clean, re.M | re.S)
        if not m_plan:
            err("Execution task marked Ready lacks '### 4.2 Execution plan' section (DoR-5)")
        else:
            plan_body = m_plan.group(1)
            plan_rows = _md_table_data_rows(plan_body)
            if not plan_rows:
                err("Execution task marked Ready has no step rows in '### 4.2 Execution plan' table (DoR-5)")
            else:
                for idx, row in enumerate(plan_rows, 1):
                    if len(row) < 4 or any(not c for c in row[:4]):
                        err(f"'### 4.2 Execution plan' row {idx} must have 4 non-empty cells (Step, Target file or object, Action, Expected result) (DoR-5)")
            if re.search(r"\bTODO\b", plan_body):
                err("'### 4.2 Execution plan' contains unresolved TODO in a Ready Execution task (DoR-5)")

        m_cond = re.search(r"^### 4\.3 Conditional handling and stop conditions\b[^\n]*\n(.*?)(?=\n### |\n## |\Z)", clean, re.M | re.S)
        if not m_cond:
            err("Execution task marked Ready lacks '### 4.3 Conditional handling and stop conditions' section (DoR-6)")
        else:
            cond_body = m_cond.group(1)
            if not re.search(r"\*\*Conditional handling:\*\*\s*\S+", cond_body):
                err("'### 4.3 Conditional handling and stop conditions' lacks non-empty '**Conditional handling:**' (DoR-6)")
            if not re.search(r"\*\*Stop conditions:\*\*\s*\S+", cond_body):
                err("'### 4.3 Conditional handling and stop conditions' lacks non-empty '**Stop conditions:**' (DoR-6)")
            if re.search(r"\bTODO\b", cond_body):
                err("'### 4.3 Conditional handling and stop conditions' contains unresolved TODO in a Ready Execution task (DoR-6)")

        m_out = re.search(r"^## 5\. Output\b[^\n]*\n(.*?)(?=\n## |\Z)", clean, re.M | re.S)
        if not m_out or not m_out.group(1).strip():
            err("Execution task marked Ready lacks non-empty '## 5. Output' section")

    # DoR-7: Acceptance criteria and 5-column Verification matrix
    m_ac = re.search(r"^## 3\. Acceptance criteria\b[^\n]*\n(.*?)(?=\n## |\Z)", clean, re.M | re.S)
    ac_items = re.findall(r"^\s*-\s*\[[ xX]\]\s*(\d+)\.\s+\S+", m_ac.group(1), re.M) if m_ac else []
    if not ac_items:
        err("task marked Ready lacks numbered checklist items in '## 3. Acceptance criteria' (DoR-7)")

    m_ver = re.search(r"^## 6\. Verification\b[^\n]*\n(.*?)(?=\n## |\Z)", clean, re.M | re.S)
    if not m_ver:
        err("task marked Ready lacks '## 6. Verification' section (DoR-7)")
    else:
        ver_body = m_ver.group(1)
        ver_rows = _md_table_data_rows(ver_body)
        if not ver_rows:
            err("task marked Ready lacks 5-column Verification Matrix table in '## 6. Verification' (DoR-7)")
        else:
            for idx, row in enumerate(ver_rows, 1):
                if len(row) != 5 or any(not c for c in row):
                    err(f"'## 6. Verification' matrix row {idx} must have 5 non-empty cells (AC, Check method, Expected result, Evidence, Actual result) (DoR-7)")
                elif task_type == "Execution" and not INLINE_CODE.search(row[1]):
                    err(f"'## 6. Verification' matrix row {idx} Check method in a Ready Execution task must include an exact runnable command or deterministic check in backticks (`...`) (DoR-7)")
            if ac_items and len(ver_rows) < len(ac_items):
                err(f"'## 6. Verification' matrix has {len(ver_rows)} row(s) for {len(ac_items)} acceptance criteria (DoR-7)")
        m_irev = re.search(r"\*\*Independent review:\*\*\s*(.+?)\s*$", ver_body, re.M)
        if not m_irev:
            err("task marked Ready lacks '**Independent review:**' declaration in '## 6. Verification' (DoR-7)")
        else:
            irev_val = m_irev.group(1)
            if re.search(r"\b(?:self-certified|self-check|tự kiểm)\b", irev_val, re.I):
                err("Executor must not self-certify independent review in '## 6. Verification'")
            if re.match(r"^Completed\b", irev_val, re.I):
                if is_backlog:
                    err("Backlog task cannot declare 'Independent review: Completed' before execution")
                if not re.search(r"\]\(|D-\d{3}|EPIC-\d{3}|TASK-\d{3}|\.md\b", irev_val):
                    err("'Independent review: Completed' must cite the review record or artifact path")

    return local_findings


def check_task_contracts(target_md=None):
    """Enforce Executable Task Contract rules across Tasks/ and run contract unit tests."""
    task_files = md_files("Tasks/epics/*/incomplete/*.md", "Tasks/epics/*/completed/*.md", "Tasks/epics/*/cancelled/*.md", "Tasks/backlog/*.md")
    if target_md is not None:
        target_set = set(target_md)
        task_files = [f for f in task_files if f in target_set]
    for path in task_files:
        for item in validate_task_contract_text(path, read(path)):
            findings.append(item)
    test_script = os.path.join(ROOT, ".github", "scripts", "test_check_docs.py")
    if os.path.exists(test_script):
        run = subprocess.run([sys.executable, test_script], capture_output=True, text=True, cwd=ROOT)
        if run.returncode != 0:
            fail(".github/scripts/test_check_docs.py", "contract unit tests failed:\n" + (run.stdout + run.stderr)[-1500:])


def check_voice_sync_files(target_md=None):
    """Enforce CLEAN <-> EXPRESSIVE_TAGGED <-> 05_SCRIPT parity and common voice-acting guardrails on dual-profile / AMN-16 05b files."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if script_dir not in sys.path:
        sys.path.insert(0, script_dir)
    from check_voice_acting import audit as audit_voice_acting
    from check_voice_sync import validate_voice_sync

    for test_name in ("test_check_voice_sync.py", "test_check_voice_acting.py", "test_gen_elevenlabs_tts.py", "test_check_script_safety.py"):
        tpath = os.path.join(script_dir, test_name)
        if os.path.exists(tpath):
            run = subprocess.run([sys.executable, tpath], capture_output=True, text=True, cwd=ROOT)
            if run.returncode != 0:
                fail(f".github/scripts/{test_name}", f"voice script unit tests failed:\n" + (run.stdout + run.stderr)[-1500:])

    files = md_files("Docs/Niches/*/Videos/**/05b_VOICE_PRODUCTION.md")
    if target_md is not None:
        tset = set(target_md)
        files = [f for f in files if f in tset]
    for path in files:
        content = read(path)
        has_dual = bool(re.search(r"^##\s+4b\.", content, re.MULTILINE))
        has_3b = bool(re.search(r"^##\s+3b\.", content, re.MULTILINE))
        is_amn16 = path.startswith("Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/")
        if not (has_dual or is_amn16):
            continue
        script_rel = os.path.join(os.path.dirname(path), "05_SCRIPT.md").replace("\\", "/")
        script_full = os.path.join(ROOT, script_rel)
        script_txt = read(script_rel) if os.path.exists(script_full) else None
        errs, _ = validate_voice_sync(
            content,
            clean_sec4=True if has_dual else False,
            max_tag_ratio=0.85 if (has_dual or (is_amn16 and not has_3b)) else None,
            script_text=script_txt,
        )
        for err in errs:
            fail(path, f"voice sync/tag violation: {err}")
        va_fails, _, _ = audit_voice_acting(
            os.path.join(ROOT, path),
            script_full if os.path.exists(script_full) else None,
            profile="common",
        )
        for vf in va_fails:
            if not vf.startswith("VA-C00"):
                fail(path, f"voice acting guardrail: {vf}")


def check_python():
    """Every Python script of the skills and the guard compiles: a broken edit script fails here, not at render time."""
    for path in md_files(".agents/**/*.py", ".github/**/*.py"):
        try:
            compile(read(path), path, "exec")
        except SyntaxError as e:
            fail(path, f"line {e.lineno}: Python syntax error: {e.msg}")


AGENT_FILES = ("CLAUDE.md", "GEMINI.md")
AGENT_PATH = re.compile(r"(?:`|@|@\[[^\]]*\]\()((?:\.agents|\.claude|\.github|Docs|Tasks)/[^`\s)]+)")


def check_agent_paths():
    """Paths that assistant instruction files point to must exist; a broken one means rules or skills are not loaded."""
    for f in AGENT_FILES + tuple(md_files(".agents/rules/*.md")):
        if not os.path.exists(os.path.join(ROOT, f)):
            continue
        for n, line in enumerate(read(f).splitlines(), 1):
            for path in AGENT_PATH.findall(line):
                path = path.rstrip(".,;:")
                if path == ".agents/HANDOVER.md" or any(c in path for c in "<>{}*"):
                    continue
                if not os.path.exists(os.path.join(ROOT, path)):
                    fail(f, f"line {n}: path does not exist: {path}")


def check_gemini_instructions():
    """EPIC-015A: GEMINI.md loads core rules and describes optional handovers."""
    if not os.path.exists(os.path.join(ROOT, "GEMINI.md")):
        fail("GEMINI.md", "missing file")
        return
    text = read("GEMINI.md")

    # Check rule inclusion for constitution and project-context (e.g. @[label](path) or @path)
    has_constitution = bool(re.search(r"@(?:\[[^\]]*\]\()?(?:\.agents|\.claude)/rules/constitution\.md\)?", text))
    has_project_context = bool(re.search(r"@(?:\[[^\]]*\]\()?(?:\.agents|\.claude)/rules/project-context\.md\)?", text))

    if not has_constitution:
        fail("GEMINI.md", "must load constitution.md (e.g. @[constitution](.agents/rules/constitution.md))")
    if not has_project_context:
        fail("GEMINI.md", "must load project-context.md (e.g. @[project-context](.agents/rules/project-context.md))")

    # Check handover and session start instructions
    if ".agents/HANDOVER.md" not in text:
        fail("GEMINI.md", "starting a session must explain the optional .agents/HANDOVER.md")
    if "Docs/README.md" not in text or "Resume" not in text:
        fail("GEMINI.md", "starting a session must instruct reading Docs/README.md §1 and ## Resume sections")


AI_WORDS = re.compile(r"\b(constitution|tier [abc]|skills?|hats?|invariant)\b", re.I)

# Known exceptions, each with its reason. This list may only shrink: a listed file
# that no longer needs its exception is itself a finding.
TWO_LAYER_ALLOWLIST = {
    "Tasks/proposal/PRO-001.md": "its subject is the repository's own process, including the AI rules folder; kept as accepted history",
}


def check_two_layers(project_files):
    for f in TWO_LAYER_ALLOWLIST:
        if f in project_files and not AI_WORDS.search(INLINE_CODE.sub("", FENCE.sub("", read(f)))):
            fail(f, "no longer needs its two-layer allowlist entry; remove it")
    for f in project_files:
        if f in TWO_LAYER_ALLOWLIST:
            continue
        text = INLINE_CODE.sub("", FENCE.sub("", read(f)))
        for n, line in enumerate(text.splitlines(), 1):
            m = AI_WORDS.search(line)
            if m:
                fail(f, f"line {n}: AI-process word '{m.group(0)}' in a project document")


SECRETS = re.compile(r"[\w.+-]+@[A-Za-z][\w-]*(?:\.[\w-]+)*\.[A-Za-z]{2,}\b|\b(?:sk|ghp|gho|xox[abp])[-_][A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16}")


def check_secrets(files):
    for f in files:
        for n, line in enumerate(read(f).splitlines(), 1):
            m = SECRETS.search(line)
            if m and not m.group(0).endswith("@anthropic.com"):
                fail(f, f"line {n}: looks like personal data or a secret: {m.group(0)[:12]}…")


def extract_mermaid(files, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    count = 0
    for f in files:
        for i, block in enumerate(re.findall(r"```mermaid\n(.*?)```", read(f), re.S)):
            name = re.sub(r"[^\w]+", "_", f) + f"_{i}.mmd"
            with open(os.path.join(out_dir, name), "w", encoding="utf-8") as out:
                out.write(block)
            count += 1
    print(f"extracted {count} Mermaid blocks to {out_dir}")


def git_changed_files():
    """Return relative paths (forward slashes) of uncommitted or unpushed files in the repo."""
    changed = set()
    st = subprocess.run(["git", "status", "--porcelain", "-uall"], capture_output=True, text=True, cwd=ROOT)
    if st.returncode == 0:
        for line in st.stdout.splitlines():
            if len(line) > 3:
                path = line[3:].strip()
                if " -> " in path:
                    path = path.split(" -> ")[-1].strip()
                path = path.strip('"').replace("\\", "/")
                changed.add(path)
    df = subprocess.run(["git", "diff", "--name-only", "@{u}...HEAD"], capture_output=True, text=True, cwd=ROOT)
    if df.returncode == 0:
        for line in df.stdout.splitlines():
            p = line.strip().strip('"').replace("\\", "/")
            if p:
                changed.add(p)
    return changed


def run_check(check):
    check_fn, args = check
    findings.clear()
    check_fn(*args)
    return findings.copy()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--extract-mermaid", metavar="DIR", help="also write every Mermaid block to DIR for rendering")
    parser.add_argument("--diff", action="store_true", help="limit per-file checks to changed Markdown files")
    parser.add_argument("--jobs", type=int, default=min(os.cpu_count() or 1, 4), help="number of worker processes")
    parser.add_argument("--skip-tests", action="store_true", help=argparse.SUPPRESS)
    parser.add_argument("--full", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.full:
        parser.error("run python3 tools/vidkit/run_tests.py --full for the full Vidkit suite")
    if args.jobs < 1:
        parser.error("--jobs must be positive")
    findings.clear()

    # .claude is a symlink to .agents; scan .agents only, so no file is checked twice.
    all_md = md_files("Docs/**/*.md", "Tasks/**/*.md", ".agents/**/*.md", "*.md")
    # Project documents: written for people; the method notes in Project-Process are generic reference.
    project = [f for f in md_files("Docs/**/*.md", "Tasks/**/*.md") if not f.startswith("Docs/Project-Process/")]

    changed = git_changed_files() if args.diff else None
    target_md = [f for f in all_md if f in changed] if changed is not None else all_md
    target_project = [f for f in project if f in changed] if changed is not None else project

    checks = [
        (check_links, (target_md,)),
        (check_project_ids, ([f for f in target_project if not f.startswith("Tasks/proposal/")],)),
        (check_assumption_log, ()),
        (check_maps, ()),
        (check_two_layers, (target_project,)),
        (check_secrets, (target_md,)),
        (check_agent_paths, ()),
        (check_gemini_instructions, ()),
        (check_backbone, ()),
        (check_status_page, ()),
        (check_file_sizes, ()),
        (check_skill_sizes, ()),
        (check_skill_niche_agnostics, ()),
        (check_resume, ()),
        (check_task_contracts, (target_md if args.diff else None,)),
        (check_voice_sync_files, (target_md if args.diff else None,)),
        (check_python, ()),
    ]
    if args.jobs == 1:
        results = [run_check(check) for check in checks]
    else:
        with ProcessPoolExecutor(max_workers=min(args.jobs, len(checks))) as pool:
            results = list(pool.map(run_check, checks))
    findings[:] = [finding for result in results for finding in result]
    if args.extract_mermaid:
        extract_mermaid(target_md, args.extract_mermaid)

    if findings:
        print(f"FAILED: {len(findings)} finding(s)")
        for line in findings:
            print("  " + line)
        return 1
    if args.diff and changed is not None:
        print(f"OK: {len(target_md)} changed Markdown file(s) checked (--diff)")
    else:
        print(f"OK: {len(all_md)} Markdown files checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
