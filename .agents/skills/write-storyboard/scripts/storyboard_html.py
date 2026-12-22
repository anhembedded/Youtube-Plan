#!/usr/bin/env python3
"""Make the owner's review page of a Layer-6 storyboard: 06_VISUAL_STORYBOARD_review.html.

Usage: python3 storyboard_html.py <video folder> [--format long] [--lang vi] [--out <file.html>]

Reads  <video>/<format>/<lang>/06_VISUAL_STORYBOARD.md (else <video>/<format>/)   (the shot table, section 2; optional timeline table "| Sxx | Bnn | window | seconds | need | note |")
       <video>/<format>/<lang>/05_SCRIPT.md       (beat headings "#### Beat Bnn (m:ss - m:ss) — title", narration lines "  > text", chapters "### SC-n")
       <video>/images/ and <video>/clips/         (the files named in the "Tư liệu nguồn" column)
Writes 06_VISUAL_STORYBOARD_review.html beside the storyboard  (relative links to the video's images/ and clips/; opens from disk)

One card per shot: the real pictures and clips, the beat's narration, the shot fields, flags (long shot, missing asset,
silence) and a Duyệt / Cần sửa / Hỏi lại box with a note (kept in the browser, "Sao chép ghi chú" copies them).
It fails when the table has no shots or a named file is missing from images/ or clips/ (shown as a red box and counted).
The page is derived: regenerate it after every edit of the storyboard (QG-6 checklist of `.agents/skills/write-storyboard/SKILL.md`).
Standard library only.
"""
import argparse, glob, html, os, re, sys

esc = html.escape


def section_rows(md):
    """Items written as sections: (title of the last `## ` heading, heading text, bullet values in order) for every
    `###`..`######` heading followed by `- **Label:** value` bullets (the form tables_to_sections.py writes)."""
    out, h2, cur = [], "", None
    for line in md.split('\n'):
        if line.startswith("## "):
            h2, cur = line[3:], None
            continue
        m = re.match(r"^#{3,6}\s+(.*?)\s*$", line)
        if m:
            cur = (h2, m.group(1), [])
            out.append(cur)
            continue
        m = re.match(r"^-\s+\*\*.+?:\*\*[ \t]*(.*)$", line)
        if m and cur is not None:
            cur[2].append(m.group(1).strip())
    return out


def parse_shots(md):
    shots = {}
    for h2, title, v in section_rows(md):
        m = re.match(r"\**`?S(\d+)`?\**(?:\s.*)?$", title)       # the ID may be followed by a note: "### `S01` (hook)"
        if m and "Phương án" not in h2:
            if len(v) < 9:
                print("warning: shot S%s has %d fields, needs 9 in the order of the template's PARSER_CONTRACT; it is skipped" % (m.group(1), len(v)), file=sys.stderr)
                continue
            shots[int(m.group(1))] = dict(beat_old=v[0], time_old=v[1], size=v[2], desc=v[3], meta=v[4], motion=v[5],
                                          asset=v[6], mood=v[7], trans=v[8])
    for line in md.split('\n'):
        if re.match(r"^\| \*\*`?S\d+", line):
            # The old template put an unescaped pipe before FALLBACK. Treat it
            # as part of the spec, like the escaped pipe in current templates.
            line = re.sub(r"(\[Asset Spec mới:[^\]\n]*?)(?<!\\)\|(?=\s*FALLBACK:)", r"\1\\|", line)
            c = [x.strip().replace(r"\|", "|") for x in re.split(r"(?<!\\)\|", line)]
            m = re.search(r"S(\d+)", c[1])
            if m and len(c) >= 11:
                shots[int(m.group(1))] = dict(beat_old=c[2], time_old=c[3], size=c[4], desc=c[5], meta=c[6], motion=c[7],
                                              asset=c[8], mood=c[9], trans=c[10])
    return shots


def parse_alts(md):
    """Rows `| S01 | option | description | trade-off | recommended |` of a section whose heading contains "Phương án" (RULE-06-ALTERNATIVES)."""
    alts, on = {}, False
    for h2, title, v in section_rows(md):
        m = re.match(r"\**`?S(\d+)`?\**(?:\s.*)?$", title)
        if m and "Phương án" in h2 and len(v) >= 4:
            alts.setdefault(int(m.group(1)), []).append(dict(opt=v[0], desc=v[1], trade=v[2], rec=bool(re.search(r"(?<!không )khuyến nghị|recommend|✓|✅", v[3], re.I))))
    for line in md.split('\n'):
        if line.startswith("## "):
            on = "Phương án" in line
            continue
        if on:
            m = re.match(r"^\|\s*\**`?S(\d+)`?\**\s*\|(.*)", line)
            if m:
                c = [x.strip() for x in m.group(2).split('|')]
                if len(c) >= 4:
                    alts.setdefault(int(m.group(1)), []).append(dict(opt=c[0], desc=c[1], trade=c[2], rec=bool(re.search(r"(?<!không )khuyến nghị|recommend|✓|✅", c[3], re.I))))
    return alts


def to_sec(t):
    m, s = t.split(':')
    return float(m) * 60 + float(s)


def is_visual_only(shot):
    """Match the explicit non-VO anchor or an existing silence marker."""
    return bool(re.search(r"\bVO\s*=\s*N/A\b", shot['beat_old'], re.I)) or any(
        "khoảng lặng" in shot[field].casefold() for field in ('size', 'desc', 'trans', 'motion')
    )


def parse_plan(md, shots):
    plan = {}
    for line in md.split('\n'):
        m = re.match(r"\| S(\d+) \| B(\d+) \| ([\d:.]+ - [\d:.]+) \| (\d+) \| (\d+) \|", line)
        if m:
            plan[int(m.group(1))] = dict(beat=int(m.group(2)), win=m.group(3), dur=int(m.group(4)), need=int(m.group(5)))
    for n, s in shots.items():            # fall back to the shot table's own beat and time columns
        if n in plan:
            continue
        mb = re.search(r"B(\d+)", s['beat_old'])
        mt = re.match(r"\s*([\d:.]+)\s*-\s*([\d:.]+)", s['time_old'])
        if not (mb and mt):
            sys.exit("S%02d: no beat or time (neither the timeline table nor the shot table gives them)" % n)
        dur = to_sec(mt.group(2)) - to_sec(mt.group(1))
        dur_int = int(round(dur))
        plan[n] = dict(beat=int(mb.group(1)), win=s['time_old'].strip(), dur=dur_int, need=1 if dur <= 12 else -(-dur_int // 10))
    return plan


def parse_script(lines):
    beats, chapters, cur = {}, {}, None
    chap = None
    for l in lines:
        m = re.match(r"### (SC-\d+)", l)
        if m:
            chap = m.group(1)
        m = re.match(r"#### Beat `?B(\d\d)`? \(([\d:.]+\s*-\s*[\d:.]+)\) — (.*)", l)
        if not m:
            m2 = re.match(r"### `?B(\d\d)`?\s*[·–-]\s*([\d:.,]+)\s*[–-]\s*([\d:.,]+)(?:\s*[—–-]\s*(.*))?", l)
            if m2:
                cur = int(m2.group(1))
                w1 = m2.group(2).replace(',', '.')
                w2 = m2.group(3).replace(',', '.')
                win = w1 + ' - ' + w2
                title = (m2.group(4) or ('Beat B' + m2.group(1))).strip()
                beats[cur] = dict(win=win, title=title, text=[])
                if chap:
                    chapters.setdefault(chap, cur)
                continue
        else:
            cur = int(m.group(1))
            beats[cur] = dict(win=m.group(2), title=m.group(3).strip(), text=[])
            if chap:
                chapters.setdefault(chap, cur)
            continue
        if l.startswith("## "):
            cur = None
        if cur and (l.startswith("  > ") or l.startswith("> ")):
            raw = l[4:] if l.startswith("  > ") else l[2:]
            t = re.sub(r"\s*\[[^\]]+\]", "", raw).strip()
            if t and not (t.startswith("[") and t.endswith("]")):
                beats[cur]['text'].append(t)
    return beats, {b: c for c, b in chapters.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--format", default="long")
    ap.add_argument("--lang", default="vi")
    ap.add_argument("--out")
    ap.add_argument("--wpm", "--units-per-minute", type=float, default=None,
                    help="effective rate for rough timing (English words or Vietnamese syllable proxies per minute; default 140 for en, off otherwise; 0 = off)")
    ap.add_argument("--check-previews", action="store_true", help="exit 1 when any shot lacks a rendered preview frame")
    a = ap.parse_args()
    wpm = a.wpm if a.wpm is not None else (140.0 if a.lang == "en" else 0.0)
    rate_label = f"{wpm:g} {'tiếng/phút (ước tính âm tiết)' if a.lang == 'vi' else 'từ/phút'}"
    v = os.path.abspath(a.video)
    # the storyboard sits in <format>/<lang>/ when its on-screen text and timing belong to one language, else in <format>/
    sb_dir = os.path.join(v, a.format, a.lang)
    if not os.path.exists(os.path.join(sb_dir, "06_VISUAL_STORYBOARD.md")):
        sb_dir = os.path.join(v, a.format)
    sb_path = os.path.join(sb_dir, "06_VISUAL_STORYBOARD.md")
    sc_path = os.path.join(v, a.format, a.lang, "05_SCRIPT.md")
    lang_dir = os.path.join(v, a.format, a.lang)
    out_dir = lang_dir if os.path.isdir(lang_dir) and not os.path.exists(os.path.join(sb_dir, "06_VISUAL_STORYBOARD_review.html")) else sb_dir
    out = a.out or os.path.join(out_dir, "06_VISUAL_STORYBOARD_review.html")
    sb = open(sb_path, encoding='utf-8').read()
    shots = parse_shots(sb)
    alts = parse_alts(sb)
    if not shots:
        sys.exit("no shot rows in " + sb_path)
    plan = parse_plan(sb, shots)
    beats, chap_at = parse_script(open(sc_path, encoding='utf-8').read().split('\n'))
    preview_dir = os.path.join(lang_dir, 'preview')
    if not glob.glob(os.path.join(preview_dir, 'S*_preview.jpg')):
        preview_dir = os.path.join(sb_dir, 'preview')
    # estimated narration per shot: the beat's lines run one after another from the beat start at <wpm>,
    # skipping shots marked "Khoảng lặng"; a line is shown in the shot where it starts; overflow past the beat end is flagged
    def window(n):
        m = re.match(r"\s*([\d:.]+)\s*-\s*([\d:.]+)", plan[n]['win'])
        return to_sec(m[1]), to_sec(m[2])

    order = sorted(shots, key=lambda n: (window(n)[0], n))

    vo = {n: [] for n in shots}
    spill = {}
    if wpm:
        for b, bt in beats.items():
            bs = [n for n in order if plan[n]['beat'] == b]
            if not bs:
                continue
            start, end = window(bs[0])[0], window(bs[-1])[1]
            silences = [window(n) for n in bs if is_visual_only(shots[n])]
            t = float(start)
            for line in bt['text']:
                d = len(re.findall(r"[\w'’-]+", line)) / wpm * 60
                for sa, se in silences:      # an estimated line waits for any reserved hold to end
                    if t < se and t + d > sa:
                        t = float(se)
                where = [n for n in bs if window(n)[0] <= t < window(n)[1]]
                if where:
                    vo[where[0]].append((t, t + d, line))
                t += d
            over = t - end
            if over > 0.2:
                spill[bs[-1]] = over
    img_dir = os.path.join(v, "images")
    if not glob.glob(os.path.join(img_dir, "*")):
        alt_img_dir = os.path.join(v, "assets", "images")
        if os.path.isdir(alt_img_dir):
            img_dir = alt_img_dir
    clip_dir = os.path.join(v, "clips")
    if not glob.glob(os.path.join(clip_dir, "*")):
        alt_clip_dir = os.path.join(v, "assets", "clips")
        if os.path.isdir(alt_clip_dir):
            clip_dir = alt_clip_dir
    imgs = {os.path.basename(p): p for p in glob.glob(os.path.join(img_dir, "*"))}
    clips = {os.path.basename(p): p for p in glob.glob(os.path.join(clip_dir, "*"))}
    rel = os.path.relpath(v, os.path.dirname(out)).replace("\\", "/")
    rel_img = os.path.relpath(img_dir, os.path.dirname(out)).replace("\\", "/")
    rel_clip = os.path.relpath(clip_dir, os.path.dirname(out)).replace("\\", "/")

    def find_by_id(i):
        return [n for n in list(imgs) + list(clips) if n.startswith(i + "_")]

    def media(name, cls=""):
        ext = name.rsplit('.', 1)[-1].lower()
        if name in clips:
            return '<figure><video controls preload="metadata" muted src="%s/%s"></video><figcaption>%s</figcaption></figure>' % (rel_clip, esc(name), esc(name))
        src_url = os.path.relpath(imgs[name], os.path.dirname(out)).replace("\\", "/") if name in imgs else f"{rel_img}/{name}"
        if ext == 'pdf':
            return '<figure class="pdf"><a href="%s" target="_blank">Mở PDF</a><figcaption>%s</figcaption></figure>' % (esc(src_url), esc(name))
        return '<figure><a href="%s" target="_blank"><img src="%s" alt=""></a><figcaption>%s</figcaption></figure>' % (esc(src_url), esc(src_url), esc(name))

    cards, missing, missing_previews, nmiss_spec = {}, [], [], 0
    for n in order:
        s, p = shots[n], plan[n]
        names, specs = [], re.findall(r"\[Asset Spec mới: ([^\]]*)\]", s['asset'])
        for path in re.findall(r"\[Asset có sẵn(?: theo manifest)?: ([^\]]*)\]", s['asset']):
            for part in path.split(','):
                raw = part.strip().strip("`")
                b = os.path.basename(raw)
                cand = os.path.normpath(os.path.join(os.path.dirname(sb_path), raw))
                if b not in imgs and b not in clips and os.path.isfile(cand):
                    imgs[b] = cand
                if b in imgs or b in clips:
                    names.append(b)
                else:
                    names.append("!" + b)
                    missing.append("S%02d %s" % (n, b))
        have = {re.match(r"!?(VA-\d+[a-z]?)_", x).group(1) for x in names if re.match(r"!?(VA-\d+[a-z]?)_", x)}
        extra = []
        for mid in sorted(set(re.findall(r"VA-\d+[a-z]?", s['desc'] + " " + s['asset'])) - have):
            f = find_by_id(mid)
            if len(f) == 1:
                extra.append(f[0])
        flags = []
        if specs:
            flags.append(("chk", "Có hạng mục dự kiến · đối chiếu phương án dự phòng"))
            nmiss_spec += 1
        preview_status = re.search(r"\[Preview:\s*(Fallback|Placeholder)\]", s['asset'], re.I)
        if preview_status:
            label = "Khung dùng phương án dự phòng" if preview_status[1].lower() == "fallback" else "Khung tạm để duyệt bố cục"
            flags.append(("chk", label))
        if re.search(r"minh họa", s['desc'] + s['asset'], re.I):
            flags.append(("ill", "Ảnh minh họa, phải dán nhãn"))
        if is_visual_only(s):
            flags.append(("sil", "Khung hình không có lời"))
        if n in spill:
            flags.append(("long", "Lời đọc ước tính tràn %.1f giây (%s) · cần đối chiếu thời lượng" % (spill[n], rate_label)))
        def mm(t):
            return "%d:%02d" % (int(t) // 60, int(t) % 60)
        vo_html = ""
        if wpm:
            if vo[n]:
                vo_html = '<div class="vo"><b>Lời đọc ước tính trong shot này (%s):</b>%s</div>' % (rate_label, "".join(
                    "<p>%s-%s · %s</p>" % (mm(x), mm(y), esc(z)) for x, y, z in vo[n]))
            else:
                vo_html = '<div class="vo none">Không có lời đọc bắt đầu trong shot này (ước tính %s).</div>' % rate_label
        preview_pattern = "S%02d*_preview.jpg" % n
        prev = sorted(p for p in glob.glob(os.path.join(preview_dir, preview_pattern))
                      if re.match(rf"S{n:02d}(?!\d)", os.path.basename(p)) and os.path.isfile(p) and os.path.getsize(p))
        if not prev:
            missing_previews.append(f"S{n:02d}")
            flags.append(("miss", "Thiếu khung xem trước"))
        pv = "".join('<figure class="pv"><a href="%s" target="_blank"><img src="%s" alt=""></a><figcaption>Khung xem trước dựng bằng bộ công cụ (%s)</figcaption></figure>' % (esc(os.path.relpath(x, os.path.dirname(out)).replace("\\", "/")), esc(os.path.relpath(x, os.path.dirname(out)).replace("\\", "/")), esc(os.path.basename(x))) for x in prev)
        ms = pv + "".join(media(x) for x in names if not x.startswith("!"))
        ms += "".join('<figure class="miss"><div class="ph">Tư liệu không tìm thấy: %s</div></figure>' % esc(x[1:]) for x in names if x.startswith("!"))
        ms += "".join('<figure class="extra"><span class="tag">nhắc trong mô tả</span>%s</figure>' % media(x)[8:-9] for x in extra)
        ms += "".join('<figure class="spec"><div class="ph">HẠNG MỤC DỰ KIẾN<br><small>%s</small></div></figure>' % esc(x) for x in specs)
        for tc in re.findall(r"T[1-8]-[A-Z-]+", s['asset']):
            flags.append(("miss" if tc.startswith("T7") else "cls", tc))
        fl = "".join('<span class="fl %s">%s</span>' % (k, esc(t)) for k, t in flags)
        alt_html = ""
        if alts.get(n):
            alt_html = '<div class="alts"><b>Phương án để Owner chọn (ghi lựa chọn vào ô ghi chú):</b><ol>' + "".join(
                '<li class="%s"><b>%s</b>%s<br>%s<br><i>Đánh đổi:</i> %s</li>' % ("rec" if a_['rec'] else "", esc(a_['opt']), " (khuyến nghị)" if a_['rec'] else "", esc(a_['desc']), esc(a_['trade']))
                for a_ in alts[n]) + "</ol></div>"
        cards.setdefault(p['beat'], []).append(CARD.format(
            n=n, win=esc(p['win']), fl=fl, ms=ms, vo=vo_html, alts=alt_html, desc=esc(s['desc']), size=esc(s['size']), anchor=esc(s['beat_old']),
            motion=esc(s['motion']), meta=esc(s['meta']), mood=esc(s['mood']), trans=esc(s['trans'])))
    body = []
    for b in cards:
        bt = beats.get(b, dict(win="", title="(beat không có trong kịch bản)", text=[]))
        if b in chap_at:
            body.append('<h2 class="chap">%s</h2>' % esc(chap_at[b]))
        txt = "".join("<p>%s</p>" % esc(t) for t in bt['text'])
        body.append('<section class="beat"><h2>Beat B%02d · %s <small>%s</small></h2><details><summary>Lời đọc của beat (%d câu)</summary><div class="narr">%s</div></details>%s</section>'
                    % (b, esc(bt['title']), bt['win'], len(bt['text']), txt, "".join(cards[b])))
    title = os.path.basename(v)
    page = PAGE.replace("@@TITLE@@", esc(title)).replace("@@N@@", str(len(shots))).replace("@@BODY@@", "".join(body)).replace("@@SB@@", os.path.basename(sb_path))
    open(out, 'w', encoding='utf-8').write(page)
    print("wrote %s: %d shots, %d without a real asset yet, %d named files missing" % (out, len(shots), nmiss_spec, len(missing)))
    for m in missing:
        print("MISSING", m)
    print(f"Rendered frames: {len(shots) - len(missing_previews)}/{len(shots)} shots" + (f"; missing {', '.join(missing_previews)}" if missing_previews else ""))
    return 1 if missing or (a.check_previews and missing_previews) else 0


CARD = '''
<article class="shot" id="S{n:02d}" data-shot="S{n:02d}">
  <header><h3>S{n:02d}</h3><span class="win">{win}</span>{fl}</header>
  <div class="media">{ms}</div>
  {vo}
  {alts}
  <div class="info"><p class="desc">{desc}</p>
    <dl><dt>Beat và lời neo</dt><dd>{anchor}</dd><dt>Cỡ cảnh</dt><dd>{size}</dd><dt>Chuyển động</dt><dd>{motion}</dd><dt>Mục đích thị giác</dt><dd>{meta}</dd><dt>Ánh sáng, âm thanh</dt><dd>{mood}</dd><dt>Chuyển cảnh</dt><dd>{trans}</dd></dl></div>
  <div class="review"><label><input type="radio" name="v{n}" value="ok"> Duyệt</label>
    <label><input type="radio" name="v{n}" value="fix"> Cần sửa</label>
    <label><input type="radio" name="v{n}" value="q"> Hỏi lại</label>
    <textarea placeholder="Ghi chú cho S{n:02d}"></textarea></div>
</article>'''

PAGE = '''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Storyboard @@TITLE@@ — bản xem duyệt</title>
<style>
:root{--bg:#f6f4ee;--fg:#1c1b19;--mut:#6b675e;--card:#fff;--line:#d9d4c7;--acc:#8a6a1f;--miss:#b3261e;--ok:#1b6e3c}
@media(prefers-color-scheme:dark){:root{--bg:#12151a;--fg:#ece8dc;--mut:#9a958a;--card:#1b1f26;--line:#2e343e;--acc:#d6a84e;--miss:#ff8a80;--ok:#7bd88f}}
body{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,Segoe UI,sans-serif}
.wrap{max-width:1100px;margin:0 auto;padding:16px}
h1{font-size:22px} h2{font-size:18px;margin:28px 0 6px} h2 small{color:var(--mut);font-weight:400}
h2.chap{font-size:20px;border-top:3px solid var(--acc);padding-top:12px;color:var(--acc)}
.top{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px 16px}
.top ul{margin:6px 0 0 18px;padding:0}
.bar{position:sticky;top:0;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--line);z-index:5;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
button{background:var(--acc);color:#fff;border:0;border-radius:6px;padding:6px 12px;cursor:pointer}
.shot{background:var(--card);border:1px solid var(--line);border-radius:8px;margin:12px 0;padding:12px}
.fl.cls{background:#e8eef7;color:#1d3557}.alts{margin:8px 0;padding:8px 12px;border:1px solid #c9b037;background:#fffbe6;color:#1d1d1d;border-radius:6px}.alts li.rec{font-weight:600}.shot header{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.shot h3{margin:0;font-size:18px} .win{color:var(--acc);font-weight:600} .dur{color:var(--mut)}
.fl{font-size:12px;padding:2px 8px;border-radius:10px;border:1px solid var(--line)}
.fl.miss{color:var(--miss);border-color:var(--miss)} .fl.long,.fl.chk,.fl.ill{color:var(--acc);border-color:var(--acc)} .fl.sil{color:var(--ok);border-color:var(--ok)}
.media{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}
figure{margin:0;max-width:300px} figure.pv img{border:2px solid var(--acc)} figure img,figure video{width:300px;max-height:220px;object-fit:contain;background:#000;border-radius:4px}
figcaption{font-size:11px;color:var(--mut);word-break:break-all}
.ph{width:300px;min-height:120px;border:2px dashed var(--miss);color:var(--miss);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:8px;box-sizing:border-box}
.spec .ph small{color:var(--fg)} .tag{font-size:11px;color:var(--mut);display:block}
.pdf a{display:block;width:300px;padding:40px 0;text-align:center;border:1px solid var(--line);border-radius:4px}
.desc{font-weight:600;margin:4px 0} dl{display:grid;grid-template-columns:110px 1fr;gap:2px 10px;margin:6px 0;font-size:13px} dt{color:var(--mut)} dd{margin:0}
.review{display:flex;gap:12px;flex-wrap:wrap;align-items:flex-start;border-top:1px dashed var(--line);padding-top:8px}
textarea{flex:1;min-width:220px;min-height:36px;background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:4px;padding:6px}
.vo{background:var(--bg);border-left:3px solid var(--ok);padding:4px 10px;margin:6px 0;font-size:13px}.vo p{margin:2px 0}.vo.none{border-left-color:var(--line);color:var(--mut)}
.narr{background:var(--card);border-left:3px solid var(--acc);padding:6px 12px;margin:6px 0;font-size:14px} .narr p{margin:4px 0}
@media(max-width:640px){figure,figure img,figure video,.ph{max-width:100%;width:100%} dl{grid-template-columns:1fr}}
</style></head><body><div class="wrap">
<h1>Storyboard @@TITLE@@ — bản xem duyệt</h1>
<div class="top"><b>Cách xem:</b> mỗi thẻ là một shot, kèm ảnh/clip thật, lời đọc của beat (bấm mũi tên để mở) và ô duyệt. Khung đỏ nét đứt là chỗ <b>chưa có tư liệu</b>. Chọn Duyệt / Cần sửa / Hỏi lại, ghi chú ngay trên trang (lưu trong trình duyệt này), rồi bấm "Sao chép ghi chú" để dán lại.
<ul><li>Trang sinh từ <code>@@SB@@</code> và <code>05_SCRIPT.md</code>; sửa storyboard thì tạo lại trang, không sửa tay.</li>
<li>Ảnh có bản quyền của bên thứ ba có thể xuất hiện ở đây: đừng đăng trang này công khai.</li></ul></div>
<div class="bar"><button id="copy">Sao chép ghi chú</button><button id="clear">Xóa hết</button><span id="stat"></span></div>
@@BODY@@
</div>
<script>
const K='sb-review-'+location.pathname;let st={};
try{const OLD='tonkin-sb-review-v1';if(!localStorage.getItem(K)&&localStorage.getItem(OLD))localStorage.setItem(K,localStorage.getItem(OLD))}catch(e){}
try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
const save=()=>{try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}stat()};
function stat(){const v=Object.values(st);document.getElementById('stat').textContent='Duyệt '+v.filter(x=>x.v==='ok').length+' · Cần sửa '+v.filter(x=>x.v==='fix').length+' · Hỏi lại '+v.filter(x=>x.v==='q').length+' / @@N@@'}
document.querySelectorAll('.shot').forEach(a=>{const id=a.dataset.shot;st[id]=st[id]||{v:'',n:''};
 a.querySelectorAll('input[type=radio]').forEach(r=>{if(st[id].v===r.value)r.checked=true;r.onchange=()=>{st[id].v=r.value;save()}});
 const t=a.querySelector('textarea');t.value=st[id].n||'';t.oninput=()=>{st[id].n=t.value;save()}});
document.getElementById('copy').onclick=()=>{const names={ok:'DUYỆT',fix:'CẦN SỬA',q:'HỎI LẠI','':'(chưa chọn)'};
 const out=Object.entries(st).filter(([k,x])=>x.v||x.n).map(([k,x])=>k+': '+names[x.v]+(x.n?' — '+x.n:'')).join('\\n');
 navigator.clipboard.writeText(out||'(chưa có ghi chú)').then(()=>alert('Đã sao chép'),()=>prompt('Sao chép thủ công:',out))};
document.getElementById('clear').onclick=()=>{if(confirm('Xóa toàn bộ lựa chọn và ghi chú?')){st={};save();location.reload()}};
stat();
</script></body></html>'''

if __name__ == "__main__":
    sys.exit(main())
