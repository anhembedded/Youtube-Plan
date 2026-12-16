#!/usr/bin/env python3
"""Cinematic-craft signals of a storyboard (write-storyboard and review-preproduction).

Measures what can be counted from `06_VISUAL_STORYBOARD.md` (+ `05_SCRIPT.md` for the narration and on-screen text of each beat) and prints one
Markdown table of SIGNALS. A signal is a pattern that often means weak design (monotone framing, a picture that only echoes the words, text too fast to read);
it is never a pass or fail. A person or an agent must answer every flagged row with PROBLEM or JUSTIFIED and a reason
(.agents/skills/review-preproduction/references/cinematic-craft-lens.md).

Usage: craft_signals.py <video folder> [--format long|short] [--lang en|vi]        always exit 0 when the files parse
Standard library only; reuses the parsers of storyboard_html.py.
"""
import argparse, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import storyboard_html as sh   # noqa: E402

STOP = set("the a an and or of to in on at is are was were be been it its this that with for from as by his her their them they he she we you not no but have has had which who what into over under after before than then there here also very more most one two".split())


def framing(size):
    t = size.lower()
    if re.search(r"ecu|extreme|macro|cực cận", t):
        return "close"
    if re.search(r"\bcu\b|close|mcu|cận", t):
        return "close"
    if re.search(r"\bws\b|wide|toàn|top-down|overhead|establishing", t):
        return "wide"
    if re.search(r"\bms\b|medium|trung", t):
        return "mid"
    return "other"


def motion(m):
    t = m.lower().replace("_", " ")
    if re.search(r"push|đẩy|zoom in|slow in|tiến|creep|dz:\s*0?\.[0-9]*[1-9]", t):
        return "push"
    if re.search(r"pull|lùi|zoom out|slow out|reveal", t):
        return "pull"
    if re.search(r"\bpan\b|lia|track|trượt|\btilt\b", t):
        return "pan"
    if re.search(r"stillness|đứng|static|không chuyển động|không có chuyển động|^\s*[-—]?\s*$|\bnone\b|dz:\s*0(?:\.0+)?\b", t):
        return "static"
    return "other"


def direction(m):
    t = m.lower()
    if re.search(r"trái sang phải|left to right|left-to-right|→", t):
        return "L>R"
    if re.search(r"phải sang trái|right to left|right-to-left|←", t):
        return "R>L"
    return ""


def words(t):
    return [w for w in re.findall(r"[^\W\d_]{4,}", t.lower()) if w not in STOP]


def runs(seq, key, n):
    """Maximal runs of at least n consecutive items with the same key value (key not None)."""
    out, i = [], 0
    while i < len(seq):
        j = i
        while j + 1 < len(seq) and key(seq[j + 1]) == key(seq[i]) and key(seq[i]) is not None:
            j += 1
        if j - i + 1 >= n:
            out.append((i, j))
        i = j + 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--format", default="long")
    ap.add_argument("--lang", default="en")
    a = ap.parse_args()
    v = os.path.abspath(a.video)
    sb_dir = os.path.join(v, a.format, a.lang)
    if not os.path.exists(os.path.join(sb_dir, "06_VISUAL_STORYBOARD.md")):
        sb_dir = os.path.join(v, a.format)
    sb = open(os.path.join(sb_dir, "06_VISUAL_STORYBOARD.md"), encoding="utf-8").read()
    shots = sh.parse_shots(sb)
    if not shots:
        sys.exit("no shot rows in " + sb_dir)
    plan = sh.parse_plan(sb, shots)
    sc = os.path.join(v, a.format, a.lang, "05_SCRIPT.md")
    script_text = open(sc, encoding="utf-8").read() if os.path.exists(sc) else ""
    beats, _ = sh.parse_script(script_text.split("\n")) if script_text else ({}, {})
    ids = sorted(shots, key=lambda n: (sh.to_sec(plan[n]['win'].split('-')[0].strip()), n))
    rows = []

    def sid(i):
        return "S%02d" % ids[i]

    def rng(i, j):
        return sid(i) if i == j else "%s-%s" % (sid(i), sid(j))

    fr = [framing(shots[n]["size"]) for n in ids]
    mo = [motion(shots[n]["motion"] + " " + shots[n]["size"] + " " + shots[n]["asset"]) for n in ids]
    du = [plan[n]["dur"] for n in ids]
    r = runs(fr, lambda x: x if x != "other" else None, 3)
    rows.append(("CR-01", "3 or more shots in a row with the same framing class", "; ".join("%s (%s)" % (rng(i, j), fr[i]) for i, j in r), "Guide §2.4"))
    mid = sum(1 for f in fr if f == "mid")
    rows.append(("CR-02", "More than half the shots are mid shots", "%d of %d" % (mid, len(fr)) if mid * 2 > len(fr) else "", "Guide §2.4"))
    r = runs(mo, lambda x: x if x not in ("other",) else None, 3)
    rows.append(("CR-03", "3 or more shots in a row with the same camera-move class", "; ".join("%s (%s)" % (rng(i, j), mo[i]) for i, j in r), "Guide §3.1"))
    st = ["%s (%d s)" % (sid(i), du[i]) for i in range(len(ids)) if mo[i] == "static" and du[i] > 4]
    rows.append(("CR-04", "Static shot held longer than 4 s", "; ".join(st), "Guide §3.1"))
    r = runs(du, lambda x: x, 4)
    rows.append(("CR-05", "4 or more shots in a row with identical length (metronome cutting)", "; ".join("%s (%d s each)" % (rng(i, j), du[i]) for i, j in r), "Guide §3.2"))
    echo, empty = [], []
    for i, n in enumerate(ids):
        s = shots[n]
        meta = re.sub(r"\[(?:HOOK-CONTRAST|PROOF|ORIENTATION|SCALE|METAPHOR|BREATH)\]|[`*_—-]", " ", s["meta"]).strip()
        if not meta:
            empty.append(sid(i))
        b = beats.get(plan[n]["beat"])
        if b and b["text"]:
            dw, nw = set(words(s["desc"])), set(words(" ".join(b["text"])))
            if dw and len(dw & nw) / len(dw) >= 0.5 and len(meta.split()) < 8:
                echo.append("%s (%d%% of its description words are in the narration)" % (sid(i), 100 * len(dw & nw) // len(dw)))
    rows.append(("CR-06", "Picture closely matches narration (check whether it helps)", "; ".join(echo), "Guide §1"))
    rows.append(("CR-07", "Visual Purpose rationale missing", ", ".join(empty), "Guide §1"))
    use = {}
    seq_sources = []
    for i, n in enumerate(ids):
        shot_srcs = []
        blob = "\n".join([shots[n]["asset"], shots[n]["trans"], shots[n]["size"]])
        specs = re.findall(r"\[Asset có sẵn(?: theo manifest)?: ([^\]]*)\]", blob)
        if specs:
            for p in specs:
                for part in re.split(r"[,/&]+", p):
                    t = part.strip(" `*_")
                    m_va = re.search(r"\b(V[AF]-\d+)\b", t, re.I)
                    key = m_va.group(1).upper() if m_va else os.path.basename(t)
                    if key and not re.match(r"^(?:PL-\d+.*|)$", key, re.I):
                        if sid(i) not in use.setdefault(key, []):
                            use[key].append(sid(i))
                        if key not in shot_srcs:
                            shot_srcs.append(key)
        else:
            for m_va in re.finditer(r"\b(V[AF]-\d+)\b", blob, re.I):
                key = m_va.group(1).upper()
                if sid(i) not in use.setdefault(key, []):
                    use[key].append(sid(i))
                if key not in shot_srcs:
                    shot_srcs.append(key)
        seq_sources.append((sid(i), du[i], shot_srcs[0] if shot_srcs else ""))
    rows.append(("CR-08", "Same canonical VA/VF asset in 3 or more shots", "; ".join("%s: %s" % (k, ",".join(x)) for k, x in use.items() if len(x) >= 3), "common practice"))
    first = []
    if du[0] > 5:
        first.append("first shot lasts %d s" % du[0])
    if mo[0] == "static":
        first.append("first shot has no camera move")
    rows.append(("CR-09", "Opening shot duration or stillness (review against approved opening)", "; ".join(first), "Guide §3"))
    dr = [direction(shots[n]["motion"]) for n in ids]
    flips = ["%s,%s" % (sid(i), sid(i + 1)) for i in range(len(ids) - 1) if dr[i] and dr[i + 1] and dr[i] != dr[i + 1]]
    rows.append(("CR-10", "Adjacent pans in opposite directions (screen-direction flip)", "; ".join(flips), "common practice"))
    fast = []
    if script_text:
        cur, win = None, 0
        for l in script_text.split("\n"):
            mb = re.match(r"#### Beat `?B(\d\d)`? \((\d+):(\d+) - (\d+):(\d+)\)", l)
            if mb:
                cur = mb.group(1)
                win = (int(mb.group(4)) * 60 + int(mb.group(5))) - (int(mb.group(2)) * 60 + int(mb.group(3)))
                continue
            mt = re.match(r"^[ \t]*-[ \t]*\*\*(?:On-screen text|Chữ trên màn hình)[^*]*\*\*:?[ \t]*(.*)$", l)
            if cur and mt and win:
                w = len(re.findall(r"[\w'’-]+", mt.group(1)))
                if w >= 8 and w / win > 2.5:
                    fast.append("B%s: %d words in %d s" % (cur, w, win))
    card_shots = [bool(re.search(r"\bFX-07\b", shots[n]["desc"])) for n in ids]
    fast.extend(f"{rng(i, j)}: consecutive text-card cues" for i, j in runs(card_shots, lambda x: x or None, 2))
    rows.append(("CR-11", "Text reading load or consecutive cards (assess in context)", "; ".join(fast), "Guide §3"))
    mood = [re.sub(r"\s+", " ", shots[n]["mood"].lower()).strip() for n in ids]
    r = runs(mood, lambda x: x or None, 4)
    rows.append(("CR-12", "4 or more shots in a row with identical light and colour note", "; ".join(rng(i, j) for i, j in r), "Guide §4"))
    moving = [m for m in mo if m not in ("static", "other")]
    if len(moving) >= 4:
        counts = {}
        for m in moving:
            counts[m] = counts.get(m, 0) + 1
        top_m, top_c = max(counts.items(), key=lambda kv: kv[1])
        dom = f"{top_m}: {top_c}/{len(moving)} moving shots ({100 * top_c // len(moving)}%)" if top_c / len(moving) > 0.45 else ""
    else:
        dom = ""
    rows.append(("CR-13", "Single camera-move family > 45% of moving shots (monotonous motion)", dom, "Guide §3.1"))
    clips_dir = os.path.join(v, "clips")
    unused_vf = []
    if os.path.isdir(clips_dir):
        ref_blob = "\n".join(shots[n]["size"] + "\n" + shots[n]["desc"] + "\n" + shots[n]["asset"] + "\n" + shots[n]["trans"] + "\n" + shots[n]["mood"] for n in ids)
        for fn in sorted(os.listdir(clips_dir)):
            if fn.lower().endswith((".mp4", ".mov", ".mkv", ".webm")) and re.match(r"vf-\d+", fn, re.I):
                vf_code = re.match(r"(vf-\d+)", fn, re.I).group(1).upper()
                if fn not in ref_blob and vf_code not in ref_blob.upper():
                    unused_vf.append(fn)
    rows.append(("CR-14", "Archival VF-* video clip(s) on disk unused in storyboard", ", ".join(unused_vf), "Video-First"))
    dwell_hits = []
    total_dur = sum(du) or 1.0
    max_dwell = 7.0 if a.format == "short" else 16.0
    for i, j in runs(seq_sources, lambda x: x[2] or None, 2):
        src_k = seq_sources[i][2]
        span_s = sum(seq_sources[k][1] for k in range(i, j + 1))
        if span_s > max_dwell or (a.format == "short" and span_s / total_dur > 0.15):
            dwell_hits.append(f"{rng(i, j)} ({src_k}: {span_s:.1f} s / {100 * span_s / total_dur:.0f}%)")
    rows.append(("CR-15", f"Same canonical asset held consecutively (> {max_dwell:g} s)", "; ".join(dwell_hits), "Dwell cap"))
    short_long = [f"{sid(i)} ({du[i]:.1f} s)" for i in range(len(ids)) if a.format == "short" and du[i] > 6.5 and not re.search(r"VF-\d+|footage-clip", shots[ids[i]]["asset"] + shots[ids[i]]["size"] + shots[ids[i]]["desc"], re.I)]
    rows.append(("CR-16", "Short 9:16 single static/photo shot > 6.5 s (consider splitting/cutting)", ", ".join(short_long), "Guide §3.2"))

    flagged = [x for x in rows if x[2]]
    print("| ID | Signal | Found (shots) | Basis | Judgment (PROBLEM or JUSTIFIED, and why) |\n| :--- | :--- | :--- | :--- | :--- |")
    for rid, sig, found, basis in rows:
        print("| %s | %s | %s | %s | %s |" % (rid, sig, found or "none", basis, "TO ANSWER" if found else "n/a"))
    print("\n%d shots, %d of %d signals flagged. A flagged row is not a defect: answer each with PROBLEM or JUSTIFIED and one reason." % (len(ids), len(flagged), len(rows)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
