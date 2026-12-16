#!/usr/bin/env python3
"""Mechanical pre-publish check of one video folder: the file, its review, and the Publish-Pack text.

Usage: prepublish.py VIDEO_DIR [--cut FILE] [--title-max 70] [--line-max 90]
VIDEO_DIR is a video folder with its Publish-Pack.md, or a variant folder of the layout of D-141 (e.g. <video>/long/en, or its publish/ folder):
then the pack is <variant>/publish/Publish-Pack.md, Results.md is found in the video folder above, the script is <variant>/05_SCRIPT.md and the cut
is looked for in <video>/produce/*/build/ by the name of the variant (e.g. `long-en`); --cut names it when that fails.
Prints a Markdown table of PASS/FLAG/REVIEW rows. It checks what a script can check (version lock, unfilled
placeholders, lengths, links, state drift, facts comment); wording, policy and fit stay with a person (references/checklist.md).
"""
import argparse, glob, hashlib, json, os, re, subprocess
import sys
if hasattr(sys.stdout, 'reconfigure'): sys.stdout.reconfigure(encoding='utf-8')   # the Vietnamese status line stopped the script on Windows (cp1252) when its output was redirected

def sha12(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''): h.update(ch)
    return h.hexdigest()[:12]

def blocks(text):
    """(heading, content) of every fenced code block, with the nearest heading above it."""
    out = []; head = ''
    for m in re.finditer(r'^(#{2,4} [^\n]*)$|^```(?:\w*)\n(.*?)^```', text, re.M | re.S):
        if m.group(1): head = m.group(1)
        else: out.append((head, m.group(2)))
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('dir'); ap.add_argument('--cut')
    ap.add_argument('--title-max', type=int, default=70); ap.add_argument('--line-max', type=int, default=90)
    a = ap.parse_args(); d = os.path.normpath(os.path.abspath(a.dir.rstrip('/\\')))
    if os.path.basename(d) == 'publish': d = os.path.dirname(d)     # the publish/ folder of a variant
    variant = os.path.isdir(os.path.join(d, 'publish'))
    root = d
    if variant:                                                       # <video>/<format>/<language>: the video folder is the nearest folder above with a Results.md
        root = d
        while root and not os.path.exists(os.path.join(root, 'Results.md')) and os.path.dirname(root) != root: root = os.path.dirname(root)
        parts = os.path.normpath(d).split(os.sep); tag = '-'.join(parts[-2:])
    R = []
    def row(i, c, v, ok, flag='FLAG'): R.append((i, c, v, 'PASS' if ok else flag))
    videos = lambda *folder: glob.glob(os.path.join(*folder, '*.mkv')) + glob.glob(os.path.join(*folder, '*.mp4'))    # MKV since D-185, MP4 before it
    cuts = sorted(videos(d, 'final'), key=os.path.getmtime)
    if variant and not cuts:
        lang = parts[-1]
        fmt_sub = parts[-2] if len(parts) >= 2 else ''
        cand = videos(root, 'produce', '*_%s' % lang, 'build') or videos(root, 'produce', '*', 'build')
        if fmt_sub == 'short':
            cand = [c for c in cand if '_short_' in c or '_short.' in c] or cand
        elif fmt_sub == 'long':
            cand = [c for c in cand if '_short_' not in c and '_short\\' not in c and '_short/' not in c] or cand
        cuts = sorted((c for c in cand if not re.search(r'(_draft|_demo|_preview|_SC-\d+(_draft|_preview)?)\.(mkv|mp4)$', c)), key=os.path.getmtime)
    cut = a.cut or (cuts[-1] if cuts else None)
    if variant:
        fmt_sub = parts[-2] if len(parts) >= 2 else ''
        mf_cand = sorted(glob.glob(os.path.join(root, 'produce', '*_%s' % parts[-1], 'build-manifest*.json')) or glob.glob(os.path.join(root, 'produce', '*', 'build-manifest*.json')))
        if fmt_sub == 'short':
            mf_cand = [m for m in mf_cand if '_short_' in m] or mf_cand
        elif fmt_sub == 'long':
            mf_cand = [m for m in mf_cand if '_short_' not in m] or mf_cand
        mfs = mf_cand
    else:
        mfs = sorted(glob.glob(os.path.join(d, 'build-manifest*.json')))
    if variant and cuts: mfs = []     # a cut found in build/ is measured here
    o = None
    if cut and os.path.exists(cut):
        sh = sha12(cut); size = os.path.getsize(cut) / 2**20; c2 = open(cut, 'rb').read().count(b'c2pa'); cutname = os.path.basename(cut); src = 'file in the repository'
    elif mfs:   # D-056: the cut is built locally and is not in the repository; the manifest carries what was measured at the build
        man = json.load(open(mfs[0], encoding='utf-8')); o = man['output']
        sh = o['sha256_12']; size = o['size_bytes'] / 2**20; c2 = o.get('c2pa_count', 0); cutname = o['file_name']; src = 'from %s (D-056, built locally)' % os.path.basename(mfs[0])
        cut = os.path.join(root, 'produce', os.path.basename(os.path.dirname(mfs[0])), 'build', cutname) if variant else os.path.join(d, 'final', cutname)
    else:
        print('No cut found in %s/final and no build-manifest*.json' % d); return
    ignored = True if mfs else (subprocess.run(['git', 'check-ignore', '-q', os.path.abspath(cut)], capture_output=True, cwd=os.path.dirname(os.path.abspath(cut)) if os.path.isdir(os.path.dirname(os.path.abspath(cut))) else None).returncode == 0 if cut and os.path.exists(cut) else False)
    if size > 50 and ignored: row('PP-1', 'Cut file, size <= 50 MiB (D-028) or kept outside the repository (D-056)', '%s, %.1f MiB, sha256 %s, in an ignored build/ folder (%s): not in the repository, so the limit does not apply' % (cutname, size, sh, src), True)
    else: row('PP-1', 'Cut file, size <= 50 MiB (D-028, D-056)', '%s, %.1f MiB, sha256 %s, %s' % (cutname, size, sh, src), size <= 50)
    row('PP-2', 'No C2PA signature (CH-9)', str(c2), c2 == 0)
    res = os.path.join(root, 'Results.md'); rt = open(res, encoding='utf-8').read() if os.path.exists(res) else ''
    row('PP-3', 'Version lock: Results.md logs a review of exactly this file (sha256)', 'found' if sh in rt else 'not found', sh in rt)
    srts = glob.glob(os.path.join(d, 'clips', '*.srt')) + (glob.glob(glob.escape(os.path.splitext(cut)[0]) + '*.srt') if cut else [])
    manifest_srt = (o.get('subtitle', {}).get('srt_file') if isinstance(o, dict) and isinstance(o.get('subtitle'), dict) else None)
    srt_names = [os.path.basename(s) for s in srts] + ([os.path.basename(manifest_srt)] if manifest_srt and not srts else [])
    row('PP-4', 'Subtitle file exists (SRT)', ', '.join(srt_names) or 'none', bool(srt_names))
    pdir = os.path.join(d, 'publish') if variant else d
    pp = next((x for x in (os.path.join(pdir, 'Publish-Pack.md'), os.path.join(pdir, 'Publish-Pack_vi.md')) if os.path.exists(x)), os.path.join(pdir, 'Publish-Pack.md'))   # a Vietnamese pack lives in vi/ as Publish-Pack_vi.md
    if not os.path.exists(pp):
        row('PP-5', 'Publish-Pack.md (or Publish-Pack_vi.md) exists', 'missing', False)
    else:
        t = open(pp, encoding='utf-8').read(); bl = blocks(t)
        row('PP-5', 'Publish-Pack.md (or Publish-Pack_vi.md) exists', os.path.basename(pp), True)
        left = [h[:40] for h, c in bl if re.search(r'(\{[^}\n]{1,80}\}|\[(?:PUBLIC [^\]]+|Từ khóa \d+|CÂU CHỐT[^\]]*|Tiêu đề[^\]]*)\])', c)]
        row('PP-6', 'No unfilled placeholder in any copy-paste block', str(left) if left else 'none', not left)
        titles = [c.strip() for h, c in bl if 'Title' in h]
        bad = [len(x) for x in titles if len(x) > a.title_max]
        row('PP-7', 'Titles <= %d characters' % a.title_max, str([len(x) for x in titles]), not bad)
        caps = [(h, c.strip().split('\n')[0]) for h, c in bl if re.search(r'Caption|Description', h) and 'YouTube' not in h and 'Video Description' not in h]
        badc = [len(x) for _, x in caps if len(x) > a.line_max]
        row('PP-8', 'Caption line 1 <= %d characters (D-029)' % a.line_max, str([len(x) for _, x in caps]), not badc)
        desc = ' '.join(c for h, c in bl if '1.2' in h or 'Description' in h or 'Mô tả' in h)
        if not desc:     # a pack with no YouTube section: the caption of each platform in it must carry the same three credit lines (D-033, CH-5), so the check is not lighter than for a YouTube description
            marks = (('Image', 'Ảnh'), ('Script', 'Kịch bản'), ('Narration', 'Giọng đọc'))
            texts = [c for h, c in bl if re.search(r'Caption|Description', h) and 'YouTube' not in h and 'Video Description' not in h]
            ok = bool(texts) and all(all(any(k in c for k in alt) for alt in marks) for c in texts)
            row('PP-9', 'Transparency block (Image / Script / Narration lines, D-033) in the caption of every platform of a pack with no YouTube description', 'yes in %d caption(s)' % len(texts) if ok else 'missing a line or no caption found', ok)
        else:
            has_tr = ('Image:' in desc and 'Script:' in desc and ('Narration:' in desc or 'AI voice' in desc))
            row('PP-9', 'YouTube description has a transparency/archival disclosure block (D-033)', 'yes' if has_tr else 'missing disclosure lines', has_tr)
        linked = re.findall(r'\]\((final/[^)]+\.(?:mkv|mp4))\)', t)
        wrong = [l for l in linked if os.path.basename(l) != os.path.basename(cut)]
        row('PP-10', 'Every final/ video link in the Pack points to the cut', 'links: %s' % (sorted(set(os.path.basename(l) for l in linked)) or 'none'), not wrong)
        st = re.search(r'\| Trạng thái đăng \| (.*?) \|', t)
        row('PP-11', 'Status of posting in the Pack (state drift: must match what the owner reported)', (st.group(1)[:90] if st else 'no line'), False, 'REVIEW')
    # PP-12, PP-13: facts comment (D-053): the Pack's trace table covers every F-n the script speaks
    if os.path.exists(pp):
        t = open(pp, encoding='utf-8').read()
        m = re.search(r'^## 0\. .*?(?=^## 1\.)', t, re.M | re.S)
        sec = m.group(0) if m else ''
        cell = [r for r in re.findall(r'^\|[^\n]*\|\s*$', sec, re.M) if re.search(r'F-\d+', r)]
        traced = set(re.findall(r'F-\d+', ' '.join(cell)))
        row('PP-12', 'Facts comment trace table (section 0 of the Pack) lists F-n for its lines', ', '.join(sorted(traced)) or 'none', bool(traced))
        scripts = sorted(glob.glob(os.path.join(d, '05_SCRIPT.md'))) if variant else sorted(glob.glob(os.path.join(d, 'S*_*.md')))
        if scripts:
            st = open(scripts[0], encoding='utf-8').read()
            m2 = re.search(r'^## 2\. .*?(?=^## 3\.)', st, re.M | re.S)
            # a scene is a table row `| SC-n | ... |` or a sub-heading `### SC-n` with a bullet `- **Dữ kiện:** F-n, ...` (video-script template)
            spoken = set(re.findall(r'F-\d+', ' '.join(re.findall(r'^\| SC-[^\n]*\|\s*$', m2.group(0), re.M) + re.findall(r'^\s*[-*]\s+\*\*(?:Dữ kiện|Facts?)\b[^\n]*', m2.group(0), re.M)))) if m2 else set()
            note = re.search(r'Dữ kiện F-n có nói trong lời đọc mà không vào bình luận:([^\n]*)', sec)
            omitted = set(re.findall(r'F-\d+', note.group(1))) if note else set()
            missing = sorted(spoken - traced - omitted)
            row('PP-13', 'Every F-n spoken in the script is in the facts comment or listed as omitted with a reason', 'missing: %s' % (missing or 'none'), not missing)
    # PP-14, PP-15: 3 thumbnail variants & clean public Episode Research Notes
    ps = os.path.join(root, 'photo-set')
    ps_thumbs = sorted({os.path.basename(x) for x in glob.glob(os.path.join(ps, 'thumbnail_*.jpg')) if not os.path.basename(x).startswith('thumbnail_16x9')})
    pub_thumbs = sorted({os.path.basename(x) for x in glob.glob(os.path.join(pdir, 'thumbnail_*.jpg')) if not os.path.basename(x).startswith('thumbnail_16x9')})
    has_16x9 = os.path.isfile(os.path.join(pdir, 'thumbnail_16x9.jpg'))
    is_long_variant = variant and len(parts) >= 2 and parts[-2] == 'long'
    if is_long_variant:
        thumb_ok = len(ps_thumbs) >= 3 and len(pub_thumbs) >= 3 and set(ps_thumbs) >= set(pub_thumbs) and has_16x9
        row('PP-14', 'Three YouTube 16:9 thumbnail variants produced in photo-set & publish (+ thumbnail_16x9.jpg) (PM-16)',
            'photo-set=%d, publish=%d, 16x9=%s (%s)' % (len(ps_thumbs), len(pub_thumbs), has_16x9, ', '.join(pub_thumbs) or 'none'), thumb_ok)
    notes_p = os.path.join(pdir, 'Episode-Research-Notes.md')
    if os.path.exists(notes_p):
        nt = open(notes_p, encoding='utf-8').read()
        leaks = sorted(set(re.findall(r'\b(?:CL-\d+|B\d{2}|SRC-\d+|TASK-\d+|SC-\d+|F-\d+|VA-\d+)\b|\[[A-Z0-9_ ]*LINK\]', nt)))
        row('PP-15', 'Public Episode-Research-Notes.md has zero internal IDs or [... LINK] placeholders', 'leaks: %s' % (leaks or 'none'), not leaks)
    elif is_long_variant:
        row('PP-15', 'Public Episode-Research-Notes.md present and free of internal IDs', 'missing', False)
    if os.path.exists(pp):
        t_pack = open(pp, encoding='utf-8').read()
        bl_pack = blocks(t_pack)
        public_copy = '\n'.join(c for _, c in bl_pack)
        overclaims = sorted(set(re.findall(r'\b(?:NO AI|real footage)\b|Every (?:tank|vehicle|weapon|helicopter|battle|word|phrase)|(?:What .+ Reveals Beyond|A, B, and C:)', public_copy, re.I)))
        row('PP-16', 'Public titles/copy free of unverified scope/AI overclaims or AI clichés (D-233)', 'found: %s' % (overclaims or 'none'), not overclaims)
        has_af = bool(re.search(r'(?:Audience[- ]First|Learner[- ]Centric Packaging|Browse|Search|Shorts\s*/?\s*Reels|EDITORIAL HYPOTHESIS)', t_pack, re.I))
        row('PP-17', 'Publish-Pack declares Audience-First intent, surface separation & hypothesis status (D-233)', 'present' if has_af else 'legacy / missing surface & intent block', has_af, 'REVIEW')
    print('# Pre-publish check of %s\n' % d)
    print('| ID | Check | Measured | Verdict |\n| :--- | :--- | :--- | :--- |')
    for i, c, v, vd in R: print('| %s | %s | %s | %s |' % (i, c, v.replace('|', '/'), vd))
    print('\nFLAG = fix before the owner uploads; REVIEW = a person confirms. Wording, policy and the settings of each platform: references/checklist.md.')

if __name__ == '__main__':
    main()
