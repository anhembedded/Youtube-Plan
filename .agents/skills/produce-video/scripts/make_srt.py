#!/usr/bin/env python3
"""Make the subtitle file (SRT) of a video from its voice file and its script (D-028).

The words come from the script's section 2 (the voice reads them verbatim); only the
timing comes from the audio. Pauses are found with ffmpeg silencedetect; the sentence
ends are the pauses that best fit the expected position of each sentence (by share
of characters), preferring longer pauses. Inside a sentence, captions of about 44
characters are timed by share of characters.
Usage: python3 make_srt.py <video folder> <voice file> <out.srt> [--noise=-35dB] [--min=0.18] [--accept=yes]
Prints one line per sentence with its measured and expected length; a sentence off by
more than 40 % is flagged: listen to it before using the file.
"""
import os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import render_lib as R

def _duration(voice):
    if shutil.which('ffprobe'):
        out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', voice], capture_output=True, text=True).stdout.strip()
        if out:
            try: return float(out)
            except ValueError: pass
    # Wait for exact decoded duration when ffprobe is absent (e.g. Windows without full ffmpeg suite)
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', voice, '-f', 'null', '-'], capture_output=True, text=True).stderr
    ts = re.findall(r'time=(\d+):(\d+):([\d.]+)', err)
    if ts:
        h, m, s = ts[-1]
        return int(h) * 3600 + int(m) * 60 + float(s)
    m = re.search(r'Duration:\s*(\d+):(\d+):([\d.]+)', err)
    if m: return int(m.group(1)) * 3600 + int(m.group(2)) * 60 + float(m.group(3))
    sys.exit(voice + ': cannot read the duration')

def pauses(voice, noise, mind):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', voice, '-af', f'silencedetect=noise={noise}:d={mind}', '-f', 'null', '-'],
                         capture_output=True, text=True).stderr
    starts = [max(0.0, float(x)) for x in re.findall(r'silence_start: (-?[\d.]+)', err)]
    ends = [float(x) for x in re.findall(r'silence_end: (-?[\d.]+)', err)]
    total = _duration(voice)
    gaps = list(zip(starts, ends + [total] * (len(starts) - len(ends))))
    return gaps, total

def main():
    folder, voice, out = sys.argv[1:4]
    opt = dict(a[2:].split('=', 1) for a in sys.argv[4:] if a.startswith('--'))
    scripts = sorted(f for f in os.listdir(folder) if re.match(r'S\d+_.*\.md$', f))
    if len(scripts) != 1: sys.exit(f'{folder}: expected one script file S<n>_*.md, found {scripts}')
    vo = R.read_voice(os.path.join(folder, scripts[0]))
    sents = [(sc, s) for sc in vo for s in R.sentences(vo[sc])]
    gaps, total = pauses(voice, opt.get('noise', '-35dB'), float(opt.get('min', '0.18')))
    lead = gaps[0][1] if gaps and gaps[0][0] < 0.05 else 0.0          # silence at the start
    tail = gaps[-1][0] if gaps and gaps[-1][1] >= total - 0.05 else total
    inner = [g for g in gaps if g[0] > lead + 0.05 and g[1] < tail - 0.05]
    n = len(sents)
    if n < 2: sys.exit('fewer than two sentences: nothing to align')
    if len(inner) < n - 1: sys.exit(f'found {len(inner)} pauses for {n} sentences: lower --min or raise --noise')
    chars = [len(s) for _, s in sents]; cum = [sum(chars[:i + 1]) / sum(chars) for i in range(n)]
    exp = [lead + (tail - lead) * c for c in cum[:-1]]                # expected end of sentence i
    mid = [(a + b) / 2 for a, b in inner]; dur = [b - a for a, b in inner]; span = tail - lead
    def cost(i, j): return ((mid[j] - exp[i]) / (0.04 * span)) ** 2 - 3.0 * min(dur[j], 1.5)
    INF = float('inf'); M = len(inner)
    best = [[INF] * M for _ in range(n - 1)]; back = [[-1] * M for _ in range(n - 1)]
    for j in range(M): best[0][j] = cost(0, j)
    for i in range(1, n - 1):
        run, arg = INF, -1
        for j in range(M):
            if j - 1 >= 0 and best[i - 1][j - 1] < run: run, arg = best[i - 1][j - 1], j - 1
            if run < INF: best[i][j] = run + cost(i, j); back[i][j] = arg
    j = min(range(M), key=lambda k: best[n - 2][k]); pick = [j]
    for i in range(n - 2, 0, -1): j = back[i][j]; pick.append(j)
    pick.reverse()
    bounds = [lead] + [x for j in pick for x in inner[j]] + [tail]   # start, (end, start)*, end
    spans = [(bounds[2 * i], bounds[2 * i + 1]) for i in range(n)]
    lines, k, flag = [], 1, 0
    def ts(x):
        ms = int(round(x * 1000)); return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'
    for (sc, s), (a, b), c in zip(sents, spans, chars):
        e = (tail - lead) * c / sum(chars); off = (b - a) / e - 1
        mark = '  <-- listen' if abs(off) > 0.4 else ''; flag += bool(mark)
        print(f'SC-{sc} {a:6.2f}-{b:6.2f}s  {b - a:5.2f}s (expected {e:5.2f}s){mark}  {s[:50]}')
        for t0, t1, txt in R.subs(s, b - a):
            cps = len(txt) / max(t1 - t0, 0.01)
            if cps > 20: print(f'  caption at {a + t0:.2f}s reads {cps:.1f} characters per second (over 20, SRC-195)'); flag += 1
            lines.append(f'{k}\n{ts(a + t0)} --> {ts(a + t1)}\n{txt}\n'); k += 1
    if flag and 'accept' not in opt:
        sys.exit(f'{flag} sentence(s) flagged: listen to them; if the timing is right, run again with --accept=yes')
    open(out, 'w', encoding='utf-8').write('\n'.join(lines))
    print(f'wrote {out}: {k - 1} captions, {n} sentences, {flag} flagged and accepted')

if __name__ == '__main__':
    main()
