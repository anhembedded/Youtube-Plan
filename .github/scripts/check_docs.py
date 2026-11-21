#!/usr/bin/env python3
"""Mechanical checks for the project documents (Docs/, Tasks/, .agents/).

Enforces the rules that can be checked without judgement: links and anchors,
IDs cited but never defined, the assumption log and the source register,
the document map and the board, project documents free of AI-process words, the assumption backbone (epic folders hold only planning, settled assumptions and closed risks cite their evidence, no hardcoded charter-ID ranges in assistant files, niche Discover has its Clarify trace),
and no secrets. Exit code 1 lists every finding; 0 means all checks passed.
Rules: .agents/rules/document-rules.md; checks: .agents/skills/Project-Manager/references/framework.md §5.

Usage: python3 .github/scripts/check_docs.py [--extract-mermaid DIR] [--diff] [--skip-tests] [--full]
"""
import argparse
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
                    if not re.search(r"^\|\s*" + ax + r"\s*\|", sec, re.M):
                        fail(os.path.relpath(brief, ROOT), f"audience-experience section lacks a row for {ax}")
            if not re.search(r"^\|\s*Insight\s*\|", btext, re.M):
                fail(os.path.relpath(brief, ROOT), "no 'Insight' row: say in one sentence what the viewer will notice that they did not before (D-035)")
        # 7d. Any video folder in De-risk that has a rendered final cut (final/*.mp4) must also have its Publish-Pack.md,
        #     and Publish-Pack.md is mechanically checked against the Audience Experience (AX) and mobile UI rules.
        pp_path = os.path.join(d, "Publish-Pack.md")
        kit_manifests = glob.glob(os.path.join(d, "produce", "VP-*", "build-manifest.json"))
        manifests = glob.glob(os.path.join(d, "build-manifest*.json")) + glob.glob(os.path.join(d, "vi", "build-manifest*.json")) + kit_manifests
        if (glob.glob(os.path.join(d, "final/*.mp4")) or manifests) and not os.path.exists(pp_path):
            fail(rel, "video folder has final/*.mp4 but lacks Publish-Pack.md for copy-paste uploading across YouTube, TikTok and Facebook Reels")
        # 7e. D-056: a final cut in the repository only for the videos made before it; every build manifest is whole and current.
        finals = glob.glob(os.path.join(d, "final/*.mp4")) + glob.glob(os.path.join(d, "vi", "final/*.mp4"))
        if finals and os.path.basename(os.path.normpath(d)) not in FINAL_IN_REPO_ALLOWED:
            fail(rel, "final/*.mp4 in the repository: since D-056 the final cut is built locally (build.py) and stays out of Git; commit the build manifest instead")
        for mp in manifests:
            mp_rel = os.path.relpath(mp, ROOT)
            try:
                man = json.loads(read(mp_rel))
            except ValueError as e:
                fail(mp_rel, f"build manifest is not valid JSON: {e}")
                continue
            if mp in kit_manifests:
                # D-083: the manifest of a vidkit build (video-make): every input it names exists and is as it was built (a text input may have either line ending)
                for key, inp in man.get("inputs", {}).items():
                    f = inp.get("file") or ""
                    if not f or not os.path.exists(os.path.join(ROOT, f)):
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
        if glob.glob(os.path.join(d, "final/*.mp4")):
            for script in glob.glob(os.path.join(d, "S*_*.md")):
                s_rel = os.path.relpath(script, ROOT)
                s_text = read(s_rel)
                sec7 = re.search(r"\n## 7\.[^\n]*\n(.*?)(?:\n## |\Z)", s_text, re.S)
                if sec7:
                    for line in sec7.group(1).splitlines():
                        cells = [c.strip() for c in line.strip().strip("|").split("|")]
                        if len(cells) >= 5 and re.fullmatch(r"VA-\d+", cells[0]):
                            if "chưa làm" in cells[1].lower() or cells[4] in ("", "—", "-"):
                                fail(s_rel, f"final/*.mp4 exists, but §7 asset row {cells[0]} still says 'chưa làm' or has an empty check date (SRC-248 state drift guard)")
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
                if not re.search(r"^\|\s*" + oid + r"\s*\|", section, re.M):
                    fail(os.path.relpath(brief, ROOT), f"objective trace lacks a row for {oid}")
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


def check_resume():
    """CLAUDE.md, Starting a session: every in-progress task says where to pick it up, so a new session knows the next action."""
    for path in md_files("Tasks/**/incomplete/*.md", "Tasks/backlog/*.md"):
        text = read(path)
        if re.search(r"^\*\*Status:\*\*\s*🟡", text, re.M) and not re.search(r"^## Resume", text, re.M):
            fail(path, "task In progress without a '## Resume' section (last verified result, unchecked criteria, blocker, next action)")


def check_python():
    """Every Python script of the skills and the guard compiles: a broken edit script fails here, not at render time."""
    for path in md_files(".agents/**/*.py", ".github/**/*.py"):
        try:
            compile(read(path), path, "exec")
        except SyntaxError as e:
            fail(path, f"line {e.lineno}: Python syntax error: {e.msg}")


def check_vidkit_tests():
    """The four test levels of tools/vidkit run in order and must pass (D-069, VK-41); a skipped media level is printed, never silent."""
    runner = os.path.join(ROOT, "tools", "vidkit", "run_tests.py")
    if not os.path.exists(runner):
        return
    env = dict(os.environ)
    try:
        from PIL import features
        if not features.check("raqm"):
            env["VIDKIT_SKIP_REGRESSION"] = "1"
    except Exception:
        pass
    run = subprocess.run([sys.executable, runner], capture_output=True, text=True, env=env)
    if run.returncode != 0:
        fail("tools/vidkit", "tests failed:\n" + (run.stdout + run.stderr)[-2000:])
    else:
        print(run.stdout.rstrip())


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


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--extract-mermaid", metavar="DIR", help="also write every Mermaid block to DIR for rendering")
    parser.add_argument("--diff", action="store_true", help="only check Markdown files changed in git; skip vidkit tests unless tools/vidkit/ changed")
    parser.add_argument("--skip-tests", action="store_true", help="skip running tools/vidkit/run_tests.py")
    parser.add_argument("--full", action="store_true", help="force running tools/vidkit/run_tests.py even if tools/vidkit/ has no local diff")
    args = parser.parse_args()

    # .claude is a symlink to .agents; scan .agents only, so no file is checked twice.
    all_md = md_files("Docs/**/*.md", "Tasks/**/*.md", ".agents/**/*.md", "*.md")
    # Project documents: written for people; the method notes in Project-Process are generic reference.
    project = [f for f in md_files("Docs/**/*.md", "Tasks/**/*.md") if not f.startswith("Docs/Project-Process/")]

    changed = git_changed_files() if (args.diff or (not args.skip_tests and not args.full and not os.environ.get("CI"))) else None
    target_md = [f for f in all_md if f in changed] if (args.diff and changed is not None) else all_md
    target_project = [f for f in project if f in changed] if (args.diff and changed is not None) else project

    check_links(target_md)
    check_project_ids([f for f in target_project if not f.startswith("Tasks/proposal/")])
    check_assumption_log()
    check_maps()
    check_two_layers(target_project)
    check_secrets(target_md)
    check_agent_paths()
    check_gemini_instructions()
    check_backbone()
    check_status_page()
    check_file_sizes()
    check_skill_sizes()
    check_resume()
    check_python()
    if not args.skip_tests:
        vidkit_changed = args.full or bool(os.environ.get("CI")) or (changed is not None and any(f.startswith("tools/vidkit/") for f in changed))
        if vidkit_changed:
            check_vidkit_tests()
        else:
            print("vidkit tests: skipped (no changes in tools/vidkit/; pass --full to run)")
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
