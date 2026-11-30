#!/usr/bin/env python3
"""Measure one rendered short vertical video and print a Markdown table of PASS/FLAG/INFO rows.

Machine pass of the review-video skill: container, picture, colour tags, audio loudness, black/freeze/silence,
flash screening, subtitle timing, and contact sheets to look at. It measures; a person (or the assistant looking
at the sheets) judges. Thresholds mirror Editor-Brief section 4 and the sources named in references/rubric.md.

Usage: probe.py VIDEO [--srt FILE] [--out DIR] [--min-s 60 --max-s 180] [--target-lufs -14 --tol 1.0]
                      [--times 0,1,2,...] [--step 1.0] [--tile-w 270] [--cols 4] [--per 12]
  Default sampling (owner, 2026-11-11): one frame every second for the whole video (--step 1.0), each tile 270 px wide (a quarter of the
  1080 px frame, enough to read an on-screen line), 4 tiles across and 12 per sheet, plus one frame just after every detected cut.
Needs ffmpeg, ffprobe, Pillow. Exit code 0 always; read the table.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys

def _find_ffmpeg():
    exe = shutil.which('ffmpeg')
    if exe: return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return 'ffmpeg'

FFMPEG_EXE = _find_ffmpeg()

def sh(cmd):
    if cmd[0] == 'ffmpeg': cmd = [FFMPEG_EXE] + cmd[1:]
    return subprocess.run(cmd, capture_output=True, text=True)

def banner_tags(text, match):
    """The DURATION tag printed under a stream's line of `ffmpeg -i`, as ffprobe would report it."""
    found = re.search(r'DURATION *: *([0-9:.]+)', text[match.end():].split('Stream #')[0])
    return {'DURATION': found.group(1)} if found else {}

def probe(path):
    if shutil.which('ffprobe'):
        r = sh(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', path])
        return json.loads(r.stdout)
    # Fallback via ffmpeg -i stderr when ffprobe is absent (e.g. imageio_ffmpeg on Windows)
    err = sh(['ffmpeg', '-hide_banner', '-i', path]).stderr
    m_dur = re.search(r'Duration:\s*(\d+):(\d+):([\d.]+)', err)
    dur = str(int(m_dur.group(1))*3600 + int(m_dur.group(2))*60 + float(m_dur.group(3))) if m_dur else '0'
    m_br = re.search(r'bitrate:\s*(\d+)\s*kb/s', err)
    br = str(int(m_br.group(1)) * 1000) if m_br else '0'
    streams = []
    mv = re.search(r'Stream #\d+:\d+[^\n]*?Video:\s*(\S+)(?:\s*\(([^)]+)\))?(?:\s*\([^)]+\))?,\s*([^,(\n]+)(?:\(([^)]+)\))?[^\n]*?(\d+)x(\d+)[^\n]*?([\d.]+)\s*fps', err)
    if mv:
        col_parts = [x.strip() for x in (mv.group(4) or '').split(',')]
        rng = col_parts[0] if col_parts and col_parts[0] else 'tv'
        cs = (col_parts[1].split('/')[0] if len(col_parts) > 1 else 'unknown')
        fps_str = mv.group(7) + '/1'
        streams.append({
            'codec_type': 'video', 'codec_name': mv.group(1), 'profile': (mv.group(2) or '').split()[0] if mv.group(2) else '',
            'pix_fmt': mv.group(3).strip(), 'width': int(mv.group(5)), 'height': int(mv.group(6)),
            'r_frame_rate': fps_str, 'avg_frame_rate': fps_str, 'duration': dur,
            'color_range': rng, 'color_space': cs, 'color_primaries': cs, 'color_transfer': cs, 'tags': banner_tags(err, mv),
        })
    ma = re.search(r'Stream #\d+:\d+[^\n]*?Audio:\s*(\S+)(?:\s*\(([^)]+)\))?(?:\s*\([^)]+\))?,\s*(\d+)\s*Hz,\s*(\w+)', err)
    if ma:
        ch = 2 if 'stereo' in ma.group(4) else (1 if 'mono' in ma.group(4) else 2)
        streams.append({
            'codec_type': 'audio', 'codec_name': ma.group(1), 'profile': ma.group(2) or '',
            'sample_rate': ma.group(3), 'channels': ch, 'duration': dur, 'tags': banner_tags(err, ma),
        })
    mc = re.search(r'Input #0, ([^ ]+), from', err)
    return {'format': {'duration': dur, 'bit_rate': br, 'format_name': mc.group(1) if mc else ''}, 'streams': streams}

def fnum(x, d=None):
    try:
        return float(x)
    except (TypeError, ValueError):
        return d

def frac(s):
    try:
        a, b = s.split('/'); return float(a) / float(b) if float(b) else None
    except Exception:
        return None

def sha12(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for ch in iter(lambda: f.read(1 << 20), b''):
            h.update(ch)
    return h.hexdigest()[:12]

def tag_seconds(stream):
    """Seconds of the DURATION tag of a Matroska stream, or None."""
    tag = (stream.get('tags') or {}).get('DURATION')
    if not tag: return None
    h, m, s = tag.split(':'); return int(h) * 3600 + int(m) * 60 + float(s)

def moov_first(path):
    """True when the moov atom precedes mdat (fast start)."""
    with open(path, 'rb') as f:
        pos = 0
        while True:
            f.seek(pos); hd = f.read(8)
            if len(hd) < 8: return None
            size = int.from_bytes(hd[:4], 'big'); typ = hd[4:8]
            if size == 1: size = int.from_bytes(f.read(8), 'big')
            if typ == b'moov': return True
            if typ == b'mdat': return False
            if size < 8: return None
            pos += size

def loudness(path):
    r = sh(['ffmpeg', '-nostats', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'])
    t = r.stderr
    s = t[t.rfind('Summary:'):] if 'Summary:' in t else ''
    g = lambda pat: (lambda m: float(m.group(1)) if m else None)(re.search(pat, s))
    return dict(I=g(r'I:\s+(-?[\d.]+) LUFS'), LRA=g(r'LRA:\s+(-?[\d.]+) LU'), TP=g(r'Peak:\s+(-?[\d.]+) dBFS'))

def intervals(path, vf=None, af=None):
    cmd = ['ffmpeg', '-nostats', '-i', path]
    cmd += (['-vf', vf] if vf else ['-af', af]) + ['-f', 'null', '-']
    t = sh(cmd).stderr
    return t

def black(path):
    t = intervals(path, vf='blackdetect=d=0.1:pic_th=0.98')
    return [(float(a), float(b)) for a, b in re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', t)]

def freeze(path):
    t = intervals(path, vf='freezedetect=n=0.001:d=1.5')
    st = [float(x) for x in re.findall(r'freeze_start: ([\d.]+)', t)]
    du = [float(x) for x in re.findall(r'freeze_duration: ([\d.]+)', t)]
    return list(zip(st, du + [None] * (len(st) - len(du))))

def silence(path):
    t = intervals(path, af='silencedetect=n=-45dB:d=0.8')
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', t)]
    en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', t)]
    return [(a, en[i] if i < len(en) else None) for i, a in enumerate(st)]

def luma_series(path):
    """Per frame: mean luma (YAVG) and mean absolute luma difference to the previous frame (YDIF)."""
    r = sh(['ffmpeg', '-nostats', '-i', path, '-vf', 'signalstats,metadata=print:file=-', '-an', '-f', 'null', '-'])
    ys = [float(x) for x in re.findall(r'signalstats\.YAVG=([\d.]+)', r.stdout)]
    yd = [float(x) for x in re.findall(r'signalstats\.YDIF=([\d.]+)', r.stdout)]
    return ys, yd

def motion_report(yd, fps):
    """Cuts, shot lengths, motion per second and the longest near-static run, from YDIF.
    Cut = a frame whose YDIF is >= 25 after three quiet frames (a crossfade does not register).
    Relative numbers only: no source gives a limit, so they point the eye at seconds to look at."""
    cuts = []
    for i in range(3, len(yd)):
        if yd[i] >= 25 and max(yd[i - 3:i]) <= 10: cuts.append(i / fps)
    per = []
    n = int(fps)
    for k in range(0, len(yd) - n + 1, n): per.append(sum(yd[k:k + n]) / n)
    run = best = 0; start = bs = 0
    for k, v in enumerate(per):
        if v < 0.15:
            if run == 0: start = k
            run += 1
            if run > best: best, bs = run, start
        else: run = 0
    srt = sorted(per); med = srt[len(srt) // 2] if srt else 0; p95 = srt[int(len(srt) * .95)] if srt else 0
    top = sorted(range(len(per)), key=lambda k: -per[k])[:5]
    shots = [b - a for a, b in zip([0] + cuts, cuts + [len(yd) / fps])]
    return dict(cuts=cuts, shots=shots, med=med, p95=p95, top=sorted(top), still=(bs, best), per=per)

def flash_screen(ys, fps):
    """Screening only: count windows of 1 s with >3 opposing frame-to-frame swings of mean luma >= 10% of 255.
    Whole-frame mean misses local flashes; a pass here is not WCAG conformance (SRC-280)."""
    th = 0.10 * 255; sw = []
    for i in range(1, len(ys)):
        d = ys[i] - ys[i - 1]
        if abs(d) >= th: sw.append((i / fps, 1 if d > 0 else -1))
    bad = []
    for k, (t, s) in enumerate(sw):
        win = [x for x in sw if t <= x[0] < t + 1.0]
        flips = sum(1 for a, b in zip(win, win[1:]) if a[1] != b[1])
        if flips >= 6: bad.append(round(t, 2))
    return sw, bad

def parse_srt(path):
    txt = open(path, encoding='utf-8-sig').read().replace('\r', '')
    cues = []
    for blk in re.split(r'\n\s*\n', txt.strip()):
        ln = blk.split('\n')
        m = re.search(r'(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)', blk)
        if not m: continue
        g = [int(x) for x in m.groups()]
        a = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000; b = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        body = [l for l in ln[1:] if '-->' not in l] if '-->' in ln[0] or '-->' in (ln[1] if len(ln) > 1 else '') else ln
        body = [l for l in ln if '-->' not in l and not l.strip().isdigit()]
        cues.append((a, b, body))
    return cues

def srt_report(cues):
    rows = []; fast = []; long_ = []; many = []; short = []; overlap = []
    for i, (a, b, body) in enumerate(cues):
        chars = len(' '.join(body)); dur = b - a
        if dur > 0 and chars / dur > 20: fast.append((i + 1, round(chars / dur, 1)))
        if any(len(l) > 42 for l in body): long_.append(i + 1)
        if len(body) > 2: many.append(i + 1)
        if dur < 0.8: short.append(i + 1)
        if i and a < cues[i - 1][1] - 0.001: overlap.append(i + 1)
    return fast, long_, many, short, overlap

def sheet(path, out, times, w=270, cols=4, per=12):
    from PIL import Image, ImageDraw
    os.makedirs(out, exist_ok=True); files = []
    for t in times:
        f = os.path.join(out, 'f_%07.2f.png' % t)
        sh(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % t, '-i', path, '-frames:v', '1', '-vf', 'scale=%d:-2' % w, f])
        if os.path.exists(f): files.append((t, f))
    sheets = []
    for k in range(0, len(files), per):
        part = files[k:k + per]; ims = [Image.open(f) for _, f in part]
        h = max(i.height for i in ims); rows = (len(ims) + cols - 1) // cols
        S = Image.new('RGB', (cols * w, rows * (h + 18)), (24, 24, 24)); d = ImageDraw.Draw(S)
        for j, ((t, _), im) in enumerate(zip(part, ims)):
            x, y = (j % cols) * w, (j // cols) * (h + 18)
            S.paste(im, (x, y + 18)); d.text((x + 4, y + 3), '%.1fs' % t, fill=(255, 255, 0))
        p = os.path.join(out, 'sheet_%02d.png' % (k // per + 1)); S.save(p); sheets.append(p)
    for _, f in files: os.remove(f)
    return sheets

def storyboard(path, cues, out, w=250, cols=4, per=12):
    """One tile per subtitle cue: the frame at the middle of the cue with its sentence below,
    so a reviewer can judge whether the picture and the motion fit what is said (AX-6)."""
    from PIL import Image, ImageDraw
    import textwrap
    os.makedirs(out, exist_ok=True); tiles = []
    for i, (a_, b_, body) in enumerate(cues):
        t = (a_ + b_) / 2; f = os.path.join(out, 'sb_%03d.png' % i)
        sh(['ffmpeg', '-y', '-v', 'error', '-ss', '%.3f' % t, '-i', path, '-frames:v', '1', '-vf', 'scale=%d:-2' % w, f])
        if os.path.exists(f): tiles.append((i + 1, a_, b_, ' '.join(body), f))
    sheets = []
    for k in range(0, len(tiles), per):
        part = tiles[k:k + per]; ims = [Image.open(x[4]) for x in part]; h = ims[0].height
        cap = 70; rows = (len(part) + cols - 1) // cols
        S = Image.new('RGB', (cols * w, rows * (h + cap)), (24, 24, 24)); d = ImageDraw.Draw(S)
        for j, ((n, a_, b_, txt, _), im) in enumerate(zip(part, ims)):
            x, y = (j % cols) * w, (j // cols) * (h + cap)
            S.paste(im, (x, y)); d.text((x + 3, y + h + 2), '#%d %.1f-%.1fs' % (n, a_, b_), fill=(255, 255, 0))
            for q, line in enumerate(textwrap.wrap(txt, 36)[:4]): d.text((x + 3, y + h + 14 + 12 * q), line, fill=(235, 235, 235))
        p_ = os.path.join(out, 'storyboard_%02d.png' % (k // per + 1)); S.save(p_); sheets.append(p_)
    for t_ in tiles: os.remove(t_[4])
    return sheets

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('--srt'); ap.add_argument('--out', default='review_out')
    ap.add_argument('--min-s', type=float, default=60); ap.add_argument('--max-s', type=float, default=180)
    ap.add_argument('--target-lufs', type=float, default=-14.0); ap.add_argument('--tol', type=float, default=1.0)
    ap.add_argument('--times'); ap.add_argument('--step', type=float, default=1.0); ap.add_argument('--tile-w', type=int, default=270); ap.add_argument('--cols', type=int, default=4); ap.add_argument('--per', type=int, default=12); ap.add_argument('--hook-s', type=float, default=10.0, help='seconds at the start sampled every 1 s')
    a = ap.parse_args()
    P = probe(a.video); fmt = P['format']
    v = next(s for s in P['streams'] if s['codec_type'] == 'video'); au = next((s for s in P['streams'] if s['codec_type'] == 'audio'), None)
    R = []  # (id, check, value, verdict)
    def row(i, c, val, ok, flag='FLAG'): R.append((i, c, val, 'PASS' if ok else flag))
    dur = fnum(fmt.get('duration')); size = os.path.getsize(a.video) / 2**20
    row('TE-1', 'Size 1080x1920 (9:16)', '%sx%s' % (v['width'], v['height']), (v['width'], v['height']) == (1080, 1920))
    fps = frac(v.get('r_frame_rate')); avg = frac(v.get('avg_frame_rate'))
    row('TE-2', 'Constant frame rate (r = avg)', 'r=%s avg=%.4f' % (v.get('r_frame_rate'), avg or 0), bool(fps and avg and abs(fps - avg) < 0.01))
    row('TE-3', 'H.264 High, yuv420p', '%s %s %s' % (v['codec_name'], v.get('profile'), v.get('pix_fmt')), v['codec_name'] == 'h264' and v.get('profile') == 'High' and v.get('pix_fmt') == 'yuv420p')
    tags = '%s/%s/%s/%s' % (v.get('color_primaries'), v.get('color_transfer'), v.get('color_space'), v.get('color_range'))
    row('TE-4', 'Colour tags BT.709 (primaries/transfer/matrix), limited range', tags, v.get('color_primaries') == 'bt709' and v.get('color_transfer') == 'bt709' and v.get('color_space') == 'bt709' and v.get('color_range') == 'tv')
    row('TE-5', 'AAC-LC 48 kHz', '%s %s %s Hz %s ch' % (au and au['codec_name'], au and au.get('profile'), au and au.get('sample_rate'), au and au.get('channels')), bool(au and au['codec_name'] == 'aac' and au.get('sample_rate') == '48000'))
    row('TE-6', 'Duration in the brief range (s)', '%.1f (%g to %g)' % (dur, a.min_s, a.max_s), a.min_s <= dur <= a.max_s)
    mkv = 'matroska' in (fmt.get('format_name') or '') or a.video.lower().endswith('.mkv')
    if mkv:     # Matroska keeps each stream's length in its DURATION tag; without it there is nothing to compare
        vd, ad = tag_seconds(v), tag_seconds(au) if au else None
        if vd is None or (au and ad is None): R.append(('TE-7', 'Audio and video lengths agree (<= 0.1 s)', 'no DURATION tag', 'INFO'))
        else: row('TE-7', 'Audio and video lengths agree (<= 0.1 s)', 'v=%.2f a=%s' % (vd, '%.2f' % ad if ad is not None else '-'), ad is not None and abs(vd - ad) <= 0.1)
    else:
        vd = fnum(v.get('duration'), dur); ad = fnum(au.get('duration'), dur) if au else None
        row('TE-7', 'Audio and video lengths agree (<= 0.1 s)', 'v=%.2f a=%s' % (vd, '%.2f' % ad if ad else '-'), ad is not None and abs(vd - ad) <= 0.1)
    row('TE-8', 'Size <= 50 MiB (D-028)', '%.1f MiB, %.2f Mbit/s' % (size, (fnum(fmt.get('bit_rate'), 0)) / 1e6), size <= 50)
    if mkv: R.append(('TE-9', 'Fast start (moov before mdat)', 'N/A - Matroska', 'INFO'))
    else: mf = moov_first(a.video); row('TE-9', 'Fast start (moov before mdat)', str(mf), mf is True)
    c2 = open(a.video, 'rb').read().count(b'c2pa'); row('TE-10', 'No C2PA signature (CH-9)', str(c2), c2 == 0)
    L = loudness(a.video)
    row('AU-1', 'Integrated loudness (LUFS) target %.0f +/- %.1f' % (a.target_lufs, a.tol), str(L['I']), L['I'] is not None and abs(L['I'] - a.target_lufs) <= a.tol)
    row('AU-2', 'True peak <= -1.0 dBTP (R 128)', str(L['TP']), L['TP'] is not None and L['TP'] <= -1.0)
    row('AU-3', 'Loudness range (LU), info', str(L['LRA']), True); R[-1] = (R[-1][0], R[-1][1], R[-1][2], 'INFO')
    sl = silence(a.video); lead = [e for s0, e in sl if s0 < 0.1 and e is not None]
    onset = lead[0] if lead else 0.0
    row('AU-5', 'First speech starts <= 0.5 s (AX-1)', '%.2f s' % onset, onset <= 0.5, 'REVIEW')
    row('AU-4', 'No silence >= 0.8 s inside the speech (list: start-end s)', ', '.join('%.1f-%s' % (s, '%.1f' % e if e else 'end') for s, e in sl) or 'none', not [s for s in sl if s[1] and s[0] > 0.1 and s[1] < dur - 0.1], 'REVIEW')
    bl = black(a.video); row('VI-1', 'No black frames >= 0.1 s', str(bl) or 'none', not bl)
    fz = freeze(a.video); row('VI-2', 'No frozen picture >= 1.5 s (the end card may freeze on purpose)', str([(round(s, 1), d and round(d, 1)) for s, d in fz]) or 'none', not fz, 'REVIEW')
    ys, yd = luma_series(a.video); sw, bad = flash_screen(ys, fps or 30); M = motion_report(yd, fps or 30)
    row('VI-3', 'Flash screening: no >3 opposing luma swings in 1 s (not a WCAG test)', 'frames=%d swings=%d windows=%s' % (len(ys), len(sw), bad or 'none'), len(ys) > 0 and not bad)
    sh_ = M['shots']; ms = sorted(sh_)
    row('MO-8', 'Cuts and shot length (s): count, shortest, median (cadence, AX-3)', '%d cuts, min %.1f, median %.1f' % (len(M['cuts']), ms[0] if ms else 0, ms[len(ms) // 2] if ms else 0), True); R[-1] = R[-1][:3] + ('INFO',)
    row('MO-9', 'Motion per second (mean luma change): median, p95, busiest seconds', '%.2f, %.2f, %s' % (M['med'], M['p95'], M['top']), True); R[-1] = R[-1][:3] + ('INFO',)
    row('MO-0', 'Motion data read (frames with YDIF)', str(len(yd)), len(yd) > 0)
    row('MO-10', 'Longest near-static run (s): start s, length s (a hold is fine on a key detail, a dead picture is not)', '%d s, %d s' % M['still'], M['still'][1] < 6, 'REVIEW')
    if a.srt:
        cues = parse_srt(a.srt); fast, long_, many, short, ov = srt_report(cues)
        row('TX-1', 'Subtitle reading speed <= 20 cps (SRC-195); this is the source SRT, the burned text is split further', 'cues=%d over=%s' % (len(cues), fast or 'none'), not fast, 'REVIEW')
        row('TX-2', 'Subtitle line <= 42 chars, <= 2 lines', 'long=%s lines>2=%s' % (long_ or 'none', many or 'none'), not long_ and not many, 'REVIEW')
        row('TX-3', 'Cue >= 0.8 s, no overlap', 'short=%s overlap=%s' % (short or 'none', ov or 'none'), not short and not ov, 'REVIEW')
        row('TX-4', 'Last cue ends before the video ends', '%.1f vs %.1f' % (cues[-1][1], dur), cues[-1][1] <= dur + 0.05)
    if a.times:
        times = [float(x) for x in a.times.split(',')]
    else:
        times = set(float(i) for i in range(int(min(a.hook_s, dur))))            # the hook: every second
        times |= set(i * a.step for i in range(int(dur / a.step) + 1) if i * a.step < dur)  # then every --step s
        times |= set(min(dur - 0.05, c + 0.2) for c in M['cuts'])                # just after every detected cut
        times = sorted(times)
    sheets = sheet(a.video, a.out, times, a.tile_w, a.cols, a.per)
    print('# Probe of %s\n\n- sha256 (first 12): `%s`\n- duration: %.2f s, size: %.1f MiB\n' % (os.path.basename(a.video), sha12(a.video), dur, size))
    print('| ID | Check | Measured | Verdict |\n| :--- | :--- | :--- | :--- |')
    for i, c, val, vd_ in R: print('| %s | %s | %s | %s |' % (i, c, val.replace('|', '/'), vd_))
    print('\nContact sheets (look at every one): ' + ', '.join(sheets))
    seen = sorted(set(times) | set((x[0] + x[1]) / 2 for x in (cues if a.srt else [])))
    gaps = [(round(x, 1), round(y, 1)) for x, y in zip([0.0] + seen, seen + [dur]) if y - x > 3.0]
    print('Sampling: %d frames looked at (%d on contact sheets, %d on the storyboard); longest gap %.1f s; stretches over 3 s with no frame: %s' % (len(seen), len(times), len(seen) - len(times) if a.srt else 0, max([y - x for x, y in zip([0.0] + seen, seen + [dur])] or [0]), gaps or 'none'))
    print('Per-frame checks that need no sampling: black, freeze, silence, flash, motion (every frame). The text-on-face check of the video\'s segments.py (`check`) is not run here: record "run" or "not run" in the report.')
    if a.srt:
        sb = storyboard(a.video, cues, a.out)
        print('Storyboard sheets, one tile per subtitle cue with its sentence (judge picture against words, AX-6): ' + ', '.join(sb))
    print('FLAG = outside the threshold; REVIEW = needs a human look; INFO = reported only.')

if __name__ == '__main__':
    main()
