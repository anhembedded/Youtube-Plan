#!/usr/bin/env python3
"""Channel edit style and helpers for sample edits (animatics) of one video.

The house style here is the one written in the editor brief section 4a; change
both together. A video's own file (see examples/) defines its segments and calls
run(). Voice-over per SC-n is read from the script's section 2, so subtitles
follow the script. Timing is by share of characters, a sample only.
"""
import os, re, sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
WHITE, OUTL, GOLD, BG = (255, 255, 255), (20, 20, 20), (222, 180, 90), (18, 22, 26)
CARD, CARD_LINE, INK = (239, 232, 218), (150, 130, 100), (30, 30, 30)
SAFE_L, SAFE_R = 120, W - 120          # side safe zone
TITLE_CY, SUB_BOTTOM = 400, 1260        # title block centre, subtitle block bottom
MAX_BYTES = 5 * 1024 * 1024             # D-023: asset clips under 5 MB
FONTS = os.environ.get('FONTS', '')     # folder with BeVietnamPro-Bold.ttf and -Regular.ttf
def BOLD(): return os.path.join(FONTS, 'BeVietnamPro-Bold.ttf')
def REG(): return os.path.join(FONTS, 'BeVietnamPro-Regular.ttf')

def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def rgba(im): return im.convert('RGBA')

def cam(img, cx, cy, ch, w=W, h=H):
    """Crop a box of height ch centred on (cx, cy) in source pixels, scaled to w x h."""
    IW, IH = img.size; cw = ch * w / h
    cx = min(max(cx, cw / 2), IW - cw / 2) if cw < IW else IW / 2
    cy = min(max(cy, ch / 2), IH - ch / 2) if ch < IH else IH / 2
    return img.resize((w, h), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))

def path(keys, t):
    """keys: [(time, (cx, cy, ch)), ...]; eased in-out between keys."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease((t - t0) / (t1 - t0)) if t1 > t0 else 1
            return tuple(lerp(x, y, u) for x, y in zip(a, b))
    return keys[-1][1]

def _wrap(text, font, maxw, d):
    out, cur = [], ''
    for w_ in text.split():
        t = (cur + ' ' + w_).strip()
        if d.textlength(t.replace('→', 'MM'), font=font) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w_
    out.append(cur); return out

def _line(d, ds, xy, ln, f, fill, stroke):
    # "→" is not in Be Vietnam Pro: drawn as a shape with the same fill, outline and shadow
    x, y = xy; parts = ln.split('→')
    x -= (sum(d.textlength(p, font=f) for p in parts) + (len(parts) - 1) * f.size * 1.2) / 2
    for i, p in enumerate(parts):
        ds.text((x + 3, y + 4), p, font=f, fill=(0, 0, 0, 230), anchor='lt', stroke_width=8, stroke_fill=(0, 0, 0, 230))
        d.text((x, y), p, font=f, fill=fill + (255,), anchor='lt', stroke_width=stroke, stroke_fill=OUTL + (255,))
        x += d.textlength(p, font=f)
        if i < len(parts) - 1:
            s = f.size; ym = y + s * 0.42; x0, x1 = x + s * 0.2, x + s * 1.0
            for dd, col, wd in ((ds, (0, 0, 0, 230), int(s * 0.12) + 8), (d, fill + (255,), int(s * 0.12))):
                dd.line([(x0, ym), (x1 - s * 0.1, ym)], fill=col, width=wd)
                dd.polygon([(x1, ym), (x1 - s * 0.32, ym - s * 0.24), (x1 - s * 0.32, ym + s * 0.24)], fill=col)
            x += s * 1.2

_cache = {}
def text(txt, kind, x0=SAFE_L, x1=SAFE_R, cy=TITLE_CY):
    """kind: 'title' (Bold 90, down to 72 for one line, max 2 lines), 'sub' (Regular 54), 'credit' (Regular 30, top right)."""
    key = (txt, kind, x0, x1, cy)
    if key in _cache: return _cache[key]
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    SH = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(SH)
    if kind == 'credit':
        f = ImageFont.truetype(REG(), 30); tw = d.textlength(txt, font=f)
        ds.text((x1 - tw + 2, 252), txt, font=f, fill=(0, 0, 0, 200), stroke_width=4, stroke_fill=(0, 0, 0, 200))
        d.text((x1 - tw, 250), txt, font=f, fill=(255, 255, 255, 217))
        SH = SH.filter(ImageFilter.GaussianBlur(3)); SH.alpha_composite(L); _cache[key] = SH; return SH
    if kind == 'title':
        size = 90
        while size > 72 and d.textlength(txt, font=ImageFont.truetype(BOLD(), size)) > x1 - x0: size -= 6
        if d.textlength(txt, font=ImageFont.truetype(BOLD(), size)) > x1 - x0: size = 90
        while True:
            f = ImageFont.truetype(BOLD(), size); lines = _wrap(txt, f, x1 - x0, d)
            if len(lines) <= 2 or size <= 60: break
            size -= 6
        lh = size * 1.15; top = cy - lh * len(lines) / 2
    else:
        f = ImageFont.truetype(REG(), 54); lines = _wrap(txt, f, x1 - x0, d); lh = 54 * 1.3; top = SUB_BOTTOM - lh * len(lines)
        if len(lines) > 2: sys.exit(f'subtitle over two lines: {txt!r}')
    for i, ln in enumerate(lines): _line(d, ds, ((x0 + x1) / 2, top + i * lh), ln, f, WHITE, 2)
    SH = SH.filter(ImageFilter.GaussianBlur(6)); SH.alpha_composite(L); _cache[key] = SH; return SH

def put(fr, layer, a):
    if a <= 0: return
    if a < 1:
        layer = layer.copy(); layer.putalpha(layer.getchannel('A').point(lambda v: int(v * a)))
    fr.alpha_composite(layer)

def fade(t, t0, t1, f=0.3): return min(ease((t - t0) / f), ease((t1 - t) / f)) if t0 <= t <= t1 else 0

def read_voice(script_md):
    """Voice-over per SC number, from the script's section 2 table (heading '## 2. ...')."""
    m = re.search(r'\n## 2\. [^\n]*\n', open(script_md, encoding='utf-8').read())
    if not m: sys.exit(script_md + ': no section 2 (scene table)')
    text_ = open(script_md, encoding='utf-8').read()
    body = text_[m.end():].split('\n## ', 1)[0]
    vo = {}
    for line in body.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        m = re.match(r'SC-(\d+)', c[0]) if c else None
        if m and len(c) >= 4: vo[int(m.group(1))] = c[2]
    return vo

def sentences(t): return [s for s in re.split(r'(?<=[.?!]")\s+|(?<=[.?!])\s+(?=[A-Z0-9"])', t) if s]
def marks(vo, dur):
    """Start second of each sentence of a segment, by share of characters."""
    ss = sentences(vo); tot = sum(len(s) for s in ss); t, out = 0., []
    for s in ss: out.append(t); t += dur * len(s) / tot
    return out
def at(vo, dur, phrase): return dur * vo.index(phrase) / len(vo)

def subs(vo, dur):
    chunks, cur = [], ''
    for w_ in vo.split():
        t = (cur + ' ' + w_).strip()
        if len(t) > 44 and cur: chunks.append(cur); cur = w_; continue
        cur = t
        if w_[-1] in '.,:;?"' and len(cur) >= 20: chunks.append(cur); cur = ''
    if cur: chunks.append(cur)
    tot = sum(len(c) for c in chunks); out, t0 = [], 0.
    for c in chunks:
        t1 = t0 + dur * len(c) / tot; out.append((t0, t1, c)); t0 = t1
    return out

class Clip:
    """Read an existing clip frame by frame (e.g. a map clip under clips/)."""
    def __init__(self, path):
        self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'quiet', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL); self.last = None
    def next(self):
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombytes('RGB', (W, H), b)
        if self.last is None: sys.exit('clip gave no frame (missing file or not 1080x1920)')
        return self.last.copy()

def encode(out_path, dur, fn, maxrate='1700k'):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-c:v', 'libx264', '-crf', '23', '-maxrate', maxrate, '-bufsize', '3400k', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out_path], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)): p.stdin.write(fn(i / FPS).convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    size = os.path.getsize(out_path)
    if size >= MAX_BYTES: sys.exit(f'{out_path}: {size} bytes, over the 5 MB limit of D-023; lower maxrate')

def run(video_dir, segments, out_dir, argv):
    """segments: {sc: (seconds, factory(vo, dur) -> frame_fn(t), file name)}.
    argv: [] renders all; '3 5' renders those; 'stills 3 5' writes contact sheets; 'full' also joins all into one silent sample."""
    scripts = sorted(f for f in os.listdir(video_dir) if re.match(r'S\d+_.*\.md$', f))
    if len(scripts) != 1: sys.exit(f'{video_dir}: expected one script file S<n>_*.md, found {scripts}; pass the folder of one video')
    vo = read_voice(os.path.join(video_dir, scripts[0]))
    os.makedirs(out_dir, exist_ok=True)
    def frame_fn(sc):
        dur, mk, _ = segments[sc]; fn = mk(vo[sc], dur); S = subs(vo[sc], dur)
        def f(t):
            fr = fn(t)
            for a, b, c in S: put(fr, text(c, 'sub'), 1 if a <= t < b else 0)
            return fr
        return f
    if argv and argv[0] == 'stills':
        for sc in map(int, argv[1:]):
            dur = segments[sc][0]; f = frame_fn(sc); ts = [round((dur * k / 5 + 0.2) * FPS) for k in range(5)]
            ims = []
            for i in range(int(dur * FPS)):
                fr = f(i / FPS)
                if i in ts: ims.append(fr.convert('RGB').resize((216, 384)))
            c = Image.new('RGB', (226 * len(ims), 384), 'white')
            for i, im in enumerate(ims): c.paste(im, (i * 226, 0))
            c.save(os.path.join(out_dir, f'still-sc{sc}.jpg')); print('still', sc)
        return
    full = 'full' in argv; todo = [int(a) for a in argv if a.isdigit()] or sorted(segments)
    for sc in todo:
        encode(os.path.join(out_dir, segments[sc][2]), segments[sc][0], frame_fn(sc)); print('done', segments[sc][2], flush=True)
    if full:
        lst = os.path.join(out_dir, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{segments[s][2]}'\n" for s in sorted(segments)))
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(out_dir, 'sample-full-silent.mp4')], check=True)
        print('done sample-full-silent.mp4 (not for the repository: a whole video, D-023)')
