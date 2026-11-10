#!/usr/bin/env python3
"""Mechanical pre-publish check of one video folder: the file, its review, and the Publish-Pack text.

Usage: prepublish.py VIDEO_DIR [--cut FILE] [--title-max 70] [--line-max 90]
Prints a Markdown table of PASS/FLAG/REVIEW rows. It checks what a script can check (version lock, unfilled
placeholders, lengths, links, state drift); wording, policy and fit stay with a person (references/checklist.md).
"""
import argparse, glob, hashlib, os, re, subprocess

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
    a = ap.parse_args(); d = a.dir.rstrip('/')
    R = []
    def row(i, c, v, ok, flag='FLAG'): R.append((i, c, v, 'PASS' if ok else flag))
    cuts = sorted(glob.glob(os.path.join(d, 'final', '*.mp4')), key=os.path.getmtime)
    cut = a.cut or (cuts[-1] if cuts else None)
    if not cut or not os.path.exists(cut):
        print('No cut found in %s/final' % d); return
    sh = sha12(cut); size = os.path.getsize(cut) / 2**20
    c2 = int(subprocess.run(['grep', '-c', '-a', 'c2pa', cut], capture_output=True, text=True).stdout.strip() or 0)
    row('PP-1', 'Cut file, size <= 50 MiB (D-028)', '%s, %.1f MiB, sha256 %s' % (os.path.basename(cut), size, sh), size <= 50)
    row('PP-2', 'No C2PA signature (CH-9)', str(c2), c2 == 0)
    res = os.path.join(d, 'Results.md'); rt = open(res, encoding='utf-8').read() if os.path.exists(res) else ''
    row('PP-3', 'Version lock: Results.md logs a review of exactly this file (sha256)', 'found' if sh in rt else 'not found', sh in rt)
    srts = glob.glob(os.path.join(d, 'clips', '*.srt')); row('PP-4', 'Subtitle file exists (SRT)', ', '.join(os.path.basename(s) for s in srts) or 'none', bool(srts))
    pp = os.path.join(d, 'Publish-Pack.md')
    if not os.path.exists(pp):
        row('PP-5', 'Publish-Pack.md exists', 'missing', False)
    else:
        t = open(pp, encoding='utf-8').read(); bl = blocks(t)
        row('PP-5', 'Publish-Pack.md exists', 'yes', True)
        left = [h[:40] for h, c in bl if re.search(r'\{[^}\n]{1,80}\}', c)]
        row('PP-6', 'No unfilled {placeholder} in any copy-paste block', str(left) if left else 'none', not left)
        titles = [c.strip() for h, c in bl if 'Title' in h]
        bad = [len(x) for x in titles if len(x) > a.title_max]
        row('PP-7', 'Titles <= %d characters' % a.title_max, str([len(x) for x in titles]), not bad)
        caps = [(h, c.strip().split('\n')[0]) for h, c in bl if re.search(r'Caption|Description', h) and 'YouTube' not in h and ('2.1' in h or '3.1' in h)]
        badc = [len(x) for _, x in caps if len(x) > a.line_max]
        row('PP-8', 'Caption line 1 <= %d characters (D-029)' % a.line_max, str([len(x) for _, x in caps]), not badc)
        desc = ' '.join(c for h, c in bl if '1.2' in h)
        row('PP-9', 'YouTube description has a transparency block (Image / Script / Narration lines, D-033)', 'yes' if all(k in desc for k in ('Image:', 'Script:', 'Narration:')) else 'missing a line', all(k in desc for k in ('Image:', 'Script:', 'Narration:')), 'REVIEW')
        linked = re.findall(r'\]\((final/[^)]+\.mp4)\)', t)
        wrong = [l for l in linked if os.path.basename(l) != os.path.basename(cut)]
        row('PP-10', 'Every final/*.mp4 link in the Pack points to the cut', 'links: %s' % (sorted(set(os.path.basename(l) for l in linked)) or 'none'), not wrong)
        st = re.search(r'\| Trạng thái đăng \| (.*?) \|', t)
        row('PP-11', 'Status of posting in the Pack (state drift: must match what the owner reported)', (st.group(1)[:90] if st else 'no line'), False, 'REVIEW')
    print('# Pre-publish check of %s\n' % d)
    print('| ID | Check | Measured | Verdict |\n| :--- | :--- | :--- | :--- |')
    for i, c, v, vd in R: print('| %s | %s | %s | %s |' % (i, c, v.replace('|', '/'), vd))
    print('\nFLAG = fix before the owner uploads; REVIEW = a person confirms. Wording, policy and the settings of each platform: references/checklist.md.')

if __name__ == '__main__':
    main()
