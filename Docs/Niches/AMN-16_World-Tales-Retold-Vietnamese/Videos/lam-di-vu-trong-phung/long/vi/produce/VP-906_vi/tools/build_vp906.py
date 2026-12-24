#!/usr/bin/env python3
"""DEPRECATED legacy renderer — do not render VP-906 with this file.

Owner rejected the Python/PIL build and its skin texture (temporal noise +
strong grade + magnified face crops) on 2026-12-24. VP-906 renders with
vidkit native cinematic layers; see ../PC-RENDER-CHECKLIST.md. This file is
kept only to diff against the approved-look prototype.

VP-906 cinematic renderer for Lam Di (owner-approved presentation, 2026-12-24).

Reads produce/VP-906_vi/timeline.json (cinematic transform on VP-905 main
b575d6b: PC dialogue/voice/BGM/SFX/ending BGM-39 60s are canonical) and renders
full-bleed per-beat camera, foreground parallax, living light, dissolve/
fade-black, minimal chapter typography, soft subtitles. No new images.

Usage (from produce/VP-906_vi, assets assembled per PC-RENDER-CHECKLIST.md):
  python tools/build_vp906.py --check-assets
  python tools/build_vp906.py --width 854 --height 480 --fps 10 --out build/preview.mp4
  python tools/build_vp906.py --width 1920 --height 1080 --fps 30 --out build/final.mp4

Audio resolves from --assets first, then repo fallbacks: voice ->
long/vi/voice/rev5, sfx -> long/vi/sfx, bgm -> Docs/Resources/Audio/BGM.
Pictures resolve from --assets, then ../VP-905_vi/assets (Drive-assembled).
vidkit now expresses the full cinematic stack natively; this renderer is
deprecated and must not be the preview/final path.
"""
import argparse, json, math, os, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops, ImageEnhance

HERE = Path(__file__).resolve()
PROJECT = HERE.parent.parent                      # produce/VP-906_vi
VI = PROJECT.parents[1]                           # long/vi
REPO = VI.parents[6]                              # repository root
ap = argparse.ArgumentParser()
ap.add_argument('--width', type=int, default=1920)
ap.add_argument('--height', type=int, default=1080)
ap.add_argument('--fps', type=int, default=30)
ap.add_argument('--timeline', default=str(PROJECT / 'timeline.json'))
ap.add_argument('--assets', default=str(PROJECT / 'assets'))
ap.add_argument('--out', default=str(PROJECT / 'build' / 'lam-di-cinematic-vp906-final.mp4'))
ap.add_argument('--skip-video', action='store_true')
ap.add_argument('--check-assets', action='store_true', help='list missing asset files and exit')
args = ap.parse_args()
W, H, FPS = args.width, args.height, args.fps
S = W / 854.0                                     # scale vs proven 854x480 preview
CW = max(1280, round(W * 4 / 3)); CH = round(CW * 9 / 16)
ASSETS = Path(args.assets)
OUT = Path(args.out); OUT.parent.mkdir(parents=True, exist_ok=True)

tl = json.load(open(args.timeline, encoding='utf-8'))
tracks = {tr['kind']: tr['clips'] for tr in tl['tracks']}
pics = tl['pictures']
TOTAL = max(c['end'] for c in tracks['video'])

def resolve_picture(pic):
    rel = pics[pic]['file']
    for base in (ASSETS, PROJECT.parent / 'VP-905_vi' / 'assets'):
        p = base / rel.removeprefix('assets/')
        if p.exists(): return p
        p = base / rel
        if p.exists(): return p
    return None

def resolve_audio(rel):
    name = os.path.basename(rel); kind = rel.split('/')[1]
    cands = [ASSETS / rel.removeprefix('assets/'), ASSETS / rel,
             PROJECT.parent / 'VP-905_vi' / rel]
    if kind == 'voice': cands += [VI / 'voice' / 'rev5' / name, VI / 'voice' / name]
    elif kind == 'sfx': cands += [VI / 'sfx' / name]
    elif kind == 'bgm': cands += [REPO / 'Docs' / 'Resources' / 'Audio' / 'BGM' / name]
    for p in cands:
        if p.exists(): return p
    return None

if args.check_assets:
    used = {c['layer']['picture'] for c in tracks['video']}
    used |= {c['layer']['picture'] for c in tracks['overlay'] if c['layer'].get('picture')}
    miss_p = [(pid, pics[pid]['file']) for pid in sorted(used) if resolve_picture(pid) is None]
    miss_a = []
    for kind in ('voice', 'bgm', 'sfx'):
        for c in tracks[kind]:
            rel = c.get('audio') or c.get('sound')
            if rel and resolve_audio(rel) is None: miss_a.append((c['id'], rel))
    print(f'used pictures {len(used)}, missing {len(miss_p)}')
    for m in miss_p: print('  MISSING PIC', *m)
    print(f'audio clips {sum(len(tracks[k]) for k in ("voice","bgm","sfx"))}, missing {len(miss_a)}')
    for m in miss_a: print('  MISSING AUDIO', *m)
    sys.exit(1 if (miss_p or miss_a) else 0)

beats = []
for c in tracks['video']:
    lay = c['layer']; cam = lay['camera']; tr = c.get('transition', {})
    beats.append(dict(id=c['id'], start=c['start'], end=c['end'], pic=lay['picture'],
                      focal=lay.get('focal', [0.5, 0.38]), move=cam['move'],
                      z0=cam['zoom_from'], z1=cam['zoom_to'],
                      px=cam.get('pan_x', 0.0), py=cam.get('pan_y', 0.0),
                      fg=lay.get('foreground', 'none'), flicker=lay.get('flicker', False),
                      trans=tr.get('fx', 'dissolve'), tdur=tr.get('seconds', 0.35)))
print('VP-906 beats', len(beats), 'total', TOTAL)

# ---------- image cache ----------
cache = {}
def load_pic(pic):
    if pic in cache: return cache[pic]
    if len(cache) > 48: cache.clear()
    path = resolve_picture(pic)
    if path is None: raise FileNotFoundError(f"picture {pic} {pics[pic]['file']} not found under {ASSETS} (assemble Drive assets first, see PC-RENDER-CHECKLIST.md)")
    im = Image.open(path).convert('RGB')
    # cover to CWxCH, focal-aware vertical crop
    s = max(CW / im.width, CH / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - CW) // 2; y = int((im.height - CH) * 0.38)
    im = im.crop((x, y, x + CW, y + CH))
    cache[pic] = im
    return im

def smooth(u): return u * u * (3 - 2 * u)

def render_beat(b, t):
    dur = max(b['end'] - b['start'], 0.01)
    u = smooth(min(max((t - b['start']) / dur, 0), 1))
    z = b['z0'] + (b['z1'] - b['z0']) * u
    im = load_pic(b['pic'])
    cw, ch = CW / z, CH / z
    cx = b['focal'][0] * CW + b['px'] * CW * (u - 0.5)
    cy = b['focal'][1] * CH + b['py'] * CH * (u - 0.5)
    x0 = min(max(cx - cw / 2, 0), CW - cw); y0 = min(max(cy - ch / 2, 0), CH - ch)
    return im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.BILINEAR)

# foreground sprites
def make_fg(kind):
    rng = np.random.default_rng(hash(kind) % 9999)
    ov = Image.new('RGBA', (W + round(160 * S), H + round(80 * S)), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if kind in ('warm-bokeh', 'candle-bokeh'):
        for _ in range(26):
            x, y, r = rng.uniform(0, W + 160 * S), rng.uniform(0, H + 80 * S), rng.uniform(8, 42) * S
            a = int(rng.uniform(14, 46)); col = (255, 176, 92, a) if kind == 'warm-bokeh' else (255, 205, 130, a)
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        ov = ov.filter(ImageFilter.GaussianBlur(9 * S))
    elif kind in ('dust', 'sun-dust'):
        for _ in range(90):
            x, y, r = rng.uniform(0, W + 160 * S), rng.uniform(0, H + 80 * S), rng.uniform(0.8, 2.6) * S
            col = (255, 232, 190, int(rng.uniform(26, 80))) if kind == 'sun-dust' else (240, 230, 210, int(rng.uniform(14, 44)))
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
        ov = ov.filter(ImageFilter.GaussianBlur(1.2))
    elif kind == 'rain':
        for _ in range(150):
            x, y, ln = rng.uniform(0, W + 160 * S), rng.uniform(0, H + 80 * S), rng.uniform(14, 34) * S
            d.line([x, y, x - ln * 0.22, y + ln], fill=(205, 225, 235, int(rng.uniform(30, 85))), width=max(1, round(S)))
        ov = ov.filter(ImageFilter.GaussianBlur(0.6))
    return ov
def _screen_sprite(ov):
    a = np.asarray(ov).astype(np.float32)
    rgb = (a[:, :, :3] * (a[:, :, 3:4] / 255.0) * 2.2).clip(0, 255).astype(np.uint8)
    return Image.fromarray(rgb)
FG = {k: _screen_sprite(make_fg(k)) for k in ('warm-bokeh', 'candle-bokeh', 'dust', 'sun-dust', 'rain')}

FONT_CANDIDATES = [os.environ.get('VP906_FONT', ''),
    '/usr/share/fonts/truetype/noto/NotoSerif-SemiBoldItalic.ttf',
    '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',
    'C:/Windows/Fonts/georgiai.ttf', 'C:/Windows/Fonts/timesi.ttf',
    'C:/Windows/Fonts/georgia.ttf', 'C:/Windows/Fonts/times.ttf']
def font(sz, bold=False):
    for p in FONT_CANDIDATES:
        if p and os.path.exists(p):
            try: return ImageFont.truetype(p, round(sz * S))
            except Exception: pass
    return ImageFont.load_default()

chapter_windows = [(c['start'], c['end'], c['layer']['kicker'], c['layer']['title'])
                   for c in tracks['overlay'] if c['layer'].get('fx') == 'chapter-typography']
title_window = next(((c['start'], c['end']) for c in tracks['overlay']
                     if c['layer'].get('fx') == 'title-typography'), (0, 3.6))
end_texts = [(c['start'], c['end'], c['layer']['picture']) for c in tracks['overlay'] if c['id'].startswith('END-TEXT')]
plate_cache = {}
def draw_text(frame, t):
    # title
    items = []
    ts0, ts1 = title_window
    if ts0 <= t <= ts1: items.append(('VŨ TRỌNG PHỤNG', 'LÀM ĐĨ', min((t - ts0) / 0.8, (ts1 - t) / 0.8, 1)))
    for s, e, k, title in chapter_windows:
        if s <= t <= e: items.append((k, title, min((t - s) / 0.7, (e - t) / 0.7, 1)))
    if items:
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for y in range(H - round(190 * S), H):
            a = int(150 * (y - (H - round(190 * S))) / (190 * S)); d.line([(0, y), (W, y)], fill=(8, 6, 5, a))
        k, title, fade = items[0]; fade = max(min(fade, 1), 0)
        d.text((round(64 * S), H - round(148 * S)), k, font=font(17), fill=(232, 196, 150, int(235 * fade)))
        d.line([(round(64 * S), H - round(118 * S)), (round(118 * S), H - round(118 * S))], fill=(196, 64, 48, int(235 * fade)), width=max(1, round(2 * S)))
        d.text((round(62 * S), H - round(108 * S)), title, font=font(44, bold=True), fill=(246, 238, 224, int(245 * fade)))
        frame = Image.alpha_composite(frame.convert('RGBA'), ov).convert('RGB')
    for s, e, pic in end_texts:
        if s <= t <= e:
            if pic not in plate_cache:
                plate_cache[pic] = Image.open(resolve_picture(pic)).convert('RGBA').resize((W, H), Image.LANCZOS)
            plate = plate_cache[pic].copy()
            fade = max(min((t - s) / 0.6, (e - t) / 0.6, 1), 0)
            a = plate.split()[3].point(lambda v: int(v * fade)); plate.putalpha(a)
            frame = Image.alpha_composite(frame.convert('RGBA'), plate).convert('RGB')
    return frame

# ---------- render video ----------
if not args.skip_video:
    vf = ('colorbalance=rs=0.05:gs=0.015:bs=-0.055:rm=0.025:bm=-0.025:rh=0.07:gh=0.015:bh=-0.07,'
          'eq=saturation=1.06:contrast=1.04:brightness=-0.008,vignette=PI/5.2,'
          f'noise=alls=5:allf=t,drawbox=x=0:y=0:w=iw:h={round(76 * H / 1080)}:color=black:t=fill,'
          f'drawbox=x=0:y=ih-{round(76 * H / 1080)}:w=iw:h={round(76 * H / 1080)}:color=black:t=fill,format=yuv420p')
    proc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
        '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', vf, '-c:v', 'libx264', '-preset', 'ultrafast',
        '-crf', '22', '-r', str(FPS), str(OUT.with_suffix('.video-only.mp4'))], stdin=subprocess.PIPE)
    n = int(math.ceil(TOTAL * FPS)); bi = 0; prev_frame = None; prev_beat = None
    for fi in range(n):
        t = fi / FPS
        while bi < len(beats) - 1 and t >= beats[bi]['end']:
            prev_beat = beats[bi]; prev_frame = render_beat(prev_beat, prev_beat['end'] - 0.001); bi += 1
        b = beats[bi]
        frame = render_beat(b, t)
        # transition
        if prev_frame is not None and b['tdur'] > 0 and t < b['start'] + b['tdur']:
            u = smooth((t - b['start']) / b['tdur'])
            if b['trans'] == 'dissolve':
                frame = Image.blend(prev_frame, frame, u)
            elif b['trans'] == 'fade-black':
                # prev already faded at its tail; fade in from black
                frame = Image.blend(Image.new('RGB', (W, H), (0, 0, 0)), frame, u)
        # tail fade to black before a fade-black beat
        if bi < len(beats) - 1 and beats[bi + 1]['trans'] == 'fade-black':
            td = beats[bi + 1]['tdur']
            if t > b['end'] - td:
                u = (t - (b['end'] - td)) / td
                frame = Image.blend(frame, Image.new('RGB', (W, H), (0, 0, 0)), smooth(u) * 0.92)
        # foreground parallax
        if b['fg'] != 'none':
            ov = FG[b['fg']]
            speed = (26 if b['fg'] == 'rain' else 7) * S
            ox = int((t * speed * 0.6) % (160 * S)); oy = int((t * speed) % (80 * S))
            layer = ov.crop((round(160 * S) - ox, round(80 * S) - oy, round(160 * S) - ox + W, round(80 * S) - oy + H))
            frame = ImageChops.screen(frame, layer)
        # living light flicker
        if b['flicker']:
            f = 1 + 0.022 * math.sin(t * 7.3) * math.sin(t * 2.9 + 1.7)
            frame = ImageEnhance.Brightness(frame).enhance(f)
        frame = draw_text(frame, t)
        proc.stdin.write(np.asarray(frame, dtype=np.uint8).tobytes())
        if fi % 3000 == 0: print(f'frame {fi}/{n} t={t:.0f}s', flush=True)
    proc.stdin.close(); proc.wait()
    print('video done', proc.returncode)

# ---------- audio mix ----------
SR = 22050
def decode(path):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'],
                       capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()

resolve = resolve_audio

mix = np.zeros(int(TOTAL * SR) + SR, dtype=np.float32)
def place(buf, start, gain_db=0.0, fade_in=0.0, fade_out=0.0, end=None, loop=False):
    if len(buf) == 0: return
    s = int(start * SR); e = int(end * SR) if end else s + len(buf)
    e = min(e, len(mix)); n = e - s
    if n <= 0: return
    seg = np.tile(buf, int(np.ceil(n / len(buf))))[:n] if loop else buf[:n]
    if len(seg) < n: seg = np.pad(seg, (0, n - len(seg)))
    g = 10 ** (gain_db / 20); env = np.ones(n, dtype=np.float32)
    fi, fo = int(fade_in * SR), int(fade_out * SR)
    if fi > 0: env[:fi] *= np.linspace(0, 1, fi)
    if fo > 0: env[-fo:] *= np.linspace(1, 0, fo)
    mix[s:e] += seg * g * env

voice_durs = {}
for c in tracks['voice']:
    p = resolve(c['audio'])
    if not p: raise FileNotFoundError(f"voice {c['id']} {c['audio']} not found (assemble assets or check long/vi/voice/rev5)")
    buf = decode(str(p))
    voice_durs[c['id']] = len(buf) / SR
    place(buf, c['start'], 0)
print('voice placed')
skipped = []
for c in tracks['bgm']:
    p = resolve(c['audio'] if 'audio' in c else c['sound'])
    if not p: skipped.append(c['id']); continue
    place(decode(str(p)), c['start'], gain_db=-(c.get('below_voice_db', 18) - 10),
          fade_in=c.get('fade_in', 0), fade_out=c.get('fade_out', 0), end=c['end'], loop=c.get('loop', False))
for c in tracks['sfx']:
    p = resolve(c['sound'])
    if not p: skipped.append(c['id']); continue
    place(decode(str(p)), c['start'], gain_db=c.get('gain_db', -25) + 12,
          fade_in=c.get('fade_in', 0), fade_out=c.get('fade_out', 0), end=c['end'])
print('bgm/sfx placed, skipped (missing on this machine):', skipped)
# ending audio comes from timeline clips (PC BGM-39 + SFX-80..85), no splice
peak = np.max(np.abs(mix)); print('peak', peak)
if peak > 0.89: mix *= 0.89 / peak
pcm = (np.clip(mix, -1, 1) * 32767).astype(np.int16)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-c:a', 'aac', '-b:a', '160k', str(OUT.with_suffix('.audio.m4a'))], input=pcm.tobytes(), check=True)

# ---------- SRT ----------
def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f'{h:02d}:{m:02d}:{s:02d},{ms:03d}'
cues = []
for c in tracks['voice']:
    dur = voice_durs[c['id']]; text = c['text'].strip()
    parts = re.split(r'(?<=[.!?…])\s+', text)
    chunks, cur = [], ''
    for p in parts:
        if len(cur) + len(p) > 95 and cur: chunks.append(cur); cur = p
        else: cur = (cur + ' ' + p).strip()
    if cur: chunks.append(cur)
    total_chars = sum(len(x) for x in chunks) or 1; t0 = c['start']
    for ch in chunks:
        d = dur * len(ch) / total_chars
        cues.append((t0, t0 + d, ch)); t0 += d
SRT = OUT.with_suffix('.srt')
with open(SRT, 'w', encoding='utf-8') as f:
    for i, (a, b, txt) in enumerate(cues, 1):
        f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n')
print('srt cues', len(cues))

# ---------- mux ----------
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(OUT.with_suffix('.video-only.mp4')),
                '-i', str(OUT.with_suffix('.audio.m4a')), '-i', f'{OUT}/lam-di-cinematic-vp906-preview.srt',
                '-map', '0:v', '-map', '1:a', '-map', '2:s', '-c:v', 'copy', '-c:a', 'copy',
                '-c:s', 'mov_text', '-metadata:s:s:0', 'language=vie',
                '-t', str(TOTAL), f'{OUT}/lam-di-cinematic-vp906-preview.mp4'], check=True)
print('mux done')
json.dump({'skipped_audio': skipped, 'total': TOTAL, 'cues': len(cues),
           'width': W, 'height': H, 'fps': FPS, 'timeline': args.timeline},
          open(OUT.with_suffix('.build-report.json'), 'w'), ensure_ascii=False, indent=1)
print('done', OUT)
