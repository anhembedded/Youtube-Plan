#!/usr/bin/env python3
"""Channel edit style and helpers for sample edits (animatics) of one video.

The house style here is the one written in the editor brief section 4a; change
both together. A video's own file (see examples/) defines its segments and calls
run(). Voice-over per SC-n is read from the script's section 2.
Timing: without a subtitle file, by share of characters (a sample only). With
srt=<file> (made by make_srt.py from the voice file: script words, audio timing),
scene lengths, sentence starts and subtitles follow the real voice; with
voice=<file> the final cut gets the voice, loudness-normalised in two passes (D-028).
An SRT from a speech-to-text tool is refused: its words differ from the script.
"""
import os, re, sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1080, 1920, 30
WHITE, OUTL, GOLD, BG = (255, 255, 255), (20, 20, 20), (222, 180, 90), (18, 22, 26)
CARD, CARD_LINE, INK = (239, 232, 218), (150, 130, 100), (30, 30, 30)
SAFE_L, SAFE_R = 120, W - 120          # side safe zone
TITLE_CY, SUB_BOTTOM, SUB_SIZE = 400, 1460, 48   # title block centre; subtitle block bottom and size (D-029)
TITLE_LOW_CY = 1240                      # lower title band, for frames where a protected face sits in the upper band
FOCUS_Y = 860                            # D-029: the focal point of a camera box lands here, between the title and the subtitles
MAX_BYTES = 50 * 1024 * 1024            # D-028: every file under 50 MiB (GitHub warns above it, SRC-186)
LOUD_I, LOUD_TP, LOUD_LRA = -14, -1.5, 11   # editor brief section 4: about -14 LUFS (a convention), true peak at or below -1 dBTP
FONTS = os.environ.get('FONTS', '')     # folder with BeVietnamPro-Bold.ttf and -Regular.ttf
if (not FONTS or not os.path.isdir(FONTS)) and os.path.isdir(os.path.join('Docs', 'Resources', 'Fonts')):
    FONTS = os.path.join('Docs', 'Resources', 'Fonts')
def BOLD(): return os.path.join(FONTS, 'BeVietnamPro-Bold.ttf')
def REG(): return os.path.join(FONTS, 'BeVietnamPro-Regular.ttf')

def ease(t): t = max(0., min(1., t)); return t * t * (3 - 2 * t)
def lerp(a, b, t): return a + (b - a) * t
def rgba(im): return im.convert('RGBA')

# Protected regions (D-029 follow-up): faces of sacred figures and other areas no text may cover.
# A video file sets img.protect = [(x0, y0, x1, y1), ...] in the source pixels the camera boxes use;
# cam() maps them into the current frame and put() records any layer that overlaps one.
_PROT, VIOLATIONS, TEXT_OVERFLOW, _CTX, _CHECK = [], [], [], {}, [False]
def _frame_start(sc, t): _PROT.clear(); _CTX.clear(); _CTX.update(sc=sc, t=t)

def rect_of(img, cx, cy, ch, w=W, h=H):
    """The crop (left, top, width) in pixels of img that a camera box (focal x, focal y, crop height) shows.
    A box smaller than the image stays inside it; a larger one (a wide view) keeps the whole image in frame."""
    k = getattr(img, 'box_scale', 1.0); cx, cy, ch = cx * k, cy * k, ch * k
    IW, IH = img.size; cw = ch * w / h
    left = min(max(cx - cw / 2, min(0, IW - cw)), max(0, IW - cw))
    top = cy - ch * (FOCUS_Y / H if h == H else 0.5)
    top = min(max(top, min(0, IH - ch)), max(0, IH - ch))
    return left, top, cw

def _plane_of(img, top, cw, w=W, h=H):
    planes = getattr(img, 'planes', None)
    if not planes or cw / img.size[0] >= 0.30: return None
    k = getattr(img, 'box_scale', 1.0); ch = cw * h / w
    cy_box = (top + ch * (FOCUS_Y / h if h == H else 0.5)) / k
    for idx, (py0, py1) in enumerate(planes):
        if py0 <= cy_box <= py1: return idx
    return -1   # focal point sits in the seam between panels

def _register(img, left, top, cw, w=W, h=H, ox=0, oy=0):
    k = getattr(img, 'box_scale', 1.0); s = w / cw
    if (w, h, ox, oy) == (W, H, 0, 0):
        _CTX['rect'] = (k, left, top, cw)                                              # for spot(), every picture
        if getattr(img, 'orient_from_wide', False):
            _CTX['view'] = (left / img.size[0], top / img.size[0], cw / img.size[0], _plane_of(img, top, cw, w, h))
    for x0, y0, x1, y1 in getattr(img, 'protect', []):
        r = (ox + (x0 * k - left) * s, oy + (y0 * k - top) * s, ox + (x1 * k - left) * s, oy + (y1 * k - top) * s)
        r = (max(r[0], ox), max(r[1], oy), min(r[2], ox + w), min(r[3], oy + h))
        if r[0] < r[2] and r[1] < r[3]: _PROT.append(r)

def protect(img, cx, cy, ch, w=W, h=H, ox=0, oy=0):
    """Register the protected boxes of img for the current frame, as cam() would show them.
    Call it inside the frame function for any picture made once outside it (e.g. a blurred background)."""
    left, top, cw = rect_of(img, cx, cy, ch, w, h); _register(img, left, top, cw, w, h, ox, oy); return left, top, cw

# Orientation & Transition Model (AX-12):
# - Channel-wide rule: every zoom/pan travels in a straight line (move()) without dizzying zoom-outs.
# - Object-type Transition Model for wide/panoramic multi-panel paintings (set img.orient_from_wide = True, optional img.planes):
#   1. Establishing framing (WIDE >= 0.90, or single-screen establishing view >= EST_MIN = 0.22 on a single valid plane) may be cut to directly.
#   2. Detail close-ups (< EST_MIN) must be reached via continuous same-plane move() (zoom/pan/tilt) or explicit crossfade().
#   3. Panning or cutting a close-up across separate physical panels (img.planes) or straddling the seam (plane == -1) is forbidden.
WIDE_MIN = 0.9          # full pair / full object width
EST_MIN = 0.22          # single-screen full-height establishing framing (ch >= 1330 px on 3400 px image)
STEP_MAX = 0.06         # per frame max zoom step: abs(log(w2 / w1))
STEP_MAX_PAN = 0.12     # per frame max pan/tilt centre shift (as share of crop width)
ORIENT, _PREV = [], [None]
def orient(sc, t):
    tr = _CTX.pop('transition', None)
    v = _CTX.pop('view', None); p = _PREV[0]; _PREV[0] = v
    if tr == 'CROSSFADE' or v is None or v[2] >= WIDE_MIN: return
    if v[3] == -1: ORIENT.append((sc, round(t, 2))); return   # close-up/medium crop straddles seam between panels
    if v[2] >= EST_MIN:
        if p is not None and p[3] is not None and v[3] is not None and p[3] != v[3]:
            import math
            dz = abs(math.log(v[2] / p[2])); dc = max(abs((v[0] + v[2] / 2) - (p[0] + p[2] / 2)), abs(v[1] - p[1])) / max(p[2], v[2])
            if dz <= STEP_MAX and dc <= STEP_MAX_PAN: ORIENT.append((sc, round(t, 2)))   # continuous pan across seam is forbidden
        return
    if p is not None:
        if p[3] is not None and v[3] is not None and p[3] != v[3]:
            ORIENT.append((sc, round(t, 2))); return          # cross-plane move/cut into a detail is forbidden
        import math
        dz = abs(math.log(v[2] / p[2])); dc = max(abs((v[0] + v[2] / 2) - (p[0] + p[2] / 2)), abs(v[1] - p[1])) / max(p[2], v[2])
        if dz <= STEP_MAX and dc <= STEP_MAX_PAN: return
    ORIENT.append((sc, round(t, 2)))

def crossfade(fn_a, fn_b, t, t0, dur=0.45):
    """Cross-dissolve from frame_fn fn_a(t) to fn_b(t) over [t0, t0 + dur], marking the transition valid for orient()."""
    if t < t0: return fn_a(t)
    if t >= t0 + dur: return fn_b(t)
    u = ease((t - t0) / dur)
    fa = rgba(fn_a(t)); _CTX.pop('view', None); fb = rgba(fn_b(t))
    assert fa.size == fb.size, 'crossfade: frames differ in size'
    _CTX['transition'] = 'CROSSFADE'
    return fb if _CHECK[0] else Image.blend(fa, fb, u)

def test_orient_rules():
    """Unit regression suite for the AX-12 Transition Model (8 test cases: TC-1..TC-8)."""
    dummy = Image.new('RGB', (3400, 3098), BG)
    dummy.orient_from_wide = True; dummy.planes = [(0, 1520), (1570, 3098)]
    W_BOX = wide(dummy); U_WIDE = (1400, 720, 1450); L_WIDE = (900, 2350, 1500)
    HATS_B = (870, 960, 760); PRIESTS_B = (2490, 720, 760); WIN_B = (1330, 700, 620)
    SHIP_D = (900, 1950, 900); GOLD_B = (1980, 2150, 700)
    def _run_keys(keys, dur=2.2):
        ORIENT.clear(); _PREV[0] = None; _CHECK[0] = True
        for i in range(int(dur * FPS)):
            _frame_start(99, i / FPS); move(dummy, keys, i / FPS); orient(99, i / FPS)
        _CHECK[0] = False; return len(ORIENT) == 0
    def _run_cut(box_a, box_b, use_xfade=False):
        ORIENT.clear(); _PREV[0] = None; _CHECK[0] = True
        _frame_start(99, 0.0); move(dummy, [(0, W_BOX), (2.0, box_a)], 0.0); orient(99, 0.0)
        for i in range(1, 61):
            t = i / FPS; _frame_start(99, t); move(dummy, [(0, W_BOX), (2.0, box_a)], t); orient(99, t)
        for i in range(61, 80):
            t = i / FPS; _frame_start(99, t)
            if use_xfade:
                crossfade(lambda tt: rgba(cam(dummy, *box_a)), lambda tt: rgba(cam(dummy, *box_b)), t, 61 / FPS, 0.45)
            else:
                cam(dummy, *box_b)
            orient(99, t)
        _CHECK[0] = False; return len(ORIENT) == 0
    cases = [
        ('TC-1 WIDE -> HATS (zoom)', _run_keys([(0, W_BOX), (2.0, HATS_B)], 2.2), True),
        ('TC-2 HATS -> PRIESTS (same-plane pan)', _run_keys([(0, W_BOX), (1.8, HATS_B), (4.0, PRIESTS_B)], 4.2), True),
        ('TC-3 UPPER_WIDE -> WINDOWS (zoom)', _run_keys([(0, U_WIDE), (1.8, WIN_B)], 2.0), True),
        ('TC-4 HATS -> WINDOWS (same-plane pan)', _run_keys([(0, U_WIDE), (1.5, HATS_B), (3.2, WIN_B)], 3.4), True),
        ('TC-5 LOWER_WIDE -> SHIP_DETAIL (zoom/tilt)', _run_keys([(0, L_WIDE), (1.8, SHIP_D)], 2.0), True),
        ('TC-6 HATS -> SHIP_DETAIL (cross-plane pan)', _run_keys([(0, W_BOX), (1.5, HATS_B), (3.5, SHIP_D)], 3.6), False),
        ('TC-7 HATS -> PRIESTS (unbuffered hard cut, same plane)', _run_cut(HATS_B, PRIESTS_B, use_xfade=False), False),
        ('TC-8 HATS -> GOLD (explicit crossfade)', _run_cut(HATS_B, GOLD_B, use_xfade=True), True),
    ]
    ORIENT.clear(); _PREV[0] = None
    failed = [name for name, actual, expected in cases if actual != expected]
    if failed: sys.exit(f'ORIENT REGRESSION SUITE FAILED: {failed}')
    print(f'orient regression suite: {len(cases)}/{len(cases)} passed')

def spot(fr, box, a, dim=0.6, pad=24, soft=36):
    """Spotlight: darken the frame outside a box of the picture (source pixels, like the camera boxes) while the
    voice names that detail; `a` (0..1) fades it in and out. The box follows the camera of the current frame."""
    if _CHECK[0] or a <= 0 or 'rect' not in _CTX: return fr
    k, left, top, cw = _CTX['rect']; s = W / cw
    r = [(box[0] * k - left) * s - pad, (box[1] * k - top) * s - pad, (box[2] * k - left) * s + pad, (box[3] * k - top) * s + pad]
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle(r, radius=soft, fill=255)
    m = m.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(soft / 4)).resize((W, H))   # soft edge, cheap
    shade = Image.new('RGBA', (W, H), (0, 0, 0, 0)); shade.putalpha(ImageChops.invert(m).point(lambda v: int(v * dim * a)))
    fr.alpha_composite(shade); return fr

# Sound effects (CH-11, Docs/Resources/Audio/SFX/README.md, D-039):
# Shared ElevenLabs SFX library stored in Docs/Resources/Audio/SFX/ (with fallback to legacy Channel/SFX/).
# Levels are dB relative to the loudness of the voice, so effects stay under the narration whatever the voice level.
SFX, _OFFSET = [], [0.0]
SFX_DIR = os.environ.get('SFX_DIR', os.path.join('Docs', 'Resources', 'Audio', 'SFX'))
SFX_DIR_LEGACY = os.path.join('Docs', 'Niches', 'AMN-8_Museum-Object-Stories', 'Channel', 'SFX')
SFX_FILES = {
    'whoosh':  'SFX-01_whoosh-soft',
    'chime':   'SFX-02_chime-spotlight',
    'sea':     'SFX-03_sea-waves',
    'tick':    'SFX-04_tick-card',
    'card':    'SFX-05_card-close',
    'ceramic': 'SFX-06_ceramic-resonance',
    'linger':  'SFX-07_wistful-linger',
    'bowl':    'SFX-08_singing-bowl',
    'singing_bowl': 'SFX-08_singing-bowl',
}
SFX_DB = {'whoosh': -19, 'chime': -20, 'sea': -27, 'tick': -22, 'card': -16, 'ceramic': -18, 'linger': -16, 'bowl': -22, 'singing_bowl': -22}
def sound(kind, t, dur=None, db=0.0):
    """Schedule a sound effect from shared Docs/Resources/Audio/SFX/ (CH-11): 'whoosh' (a camera zoom), 'chime' (a spotlight; put it
    in the pause before the phrase), 'tick' (a card or layout change), 'sea' (a bed of waves for dur s), 'card', 'ceramic',
    'linger' (SFX-07, wistful unresolved ending across the final 4s card), or 'bowl' (SFX-08, meditative singing bowl)."""
    SFX.append((kind, _OFFSET[0] + t, dur, db))

# Background music (CH-11, D-065, Docs/Resources/Audio/BGM/README.md)
BGM = []
BGM_DIR = os.environ.get('BGM_DIR', os.path.join('Docs', 'Resources', 'Audio', 'BGM'))
BGM_DIR_LEGACY = os.path.join('Docs', 'Niches', 'AMN-8_Museum-Object-Stories', 'Channel', 'BGM')
BGM_FILES = {
    'BGM-01': 'BGM-01_minimal-museum-drone',
    'BGM-02': 'BGM-02_piano-cello-history-take1',
    'BGM-03': 'BGM-03_piano-cello-history-take2',
    'BGM-04': 'BGM-04_piano-cello-history-take3',
    'BGM-05': 'BGM-05_piano-cello-history-take4',
    'BGM-06': 'BGM-06_ancient-temple-sunset-take1',
    'BGM-07': 'BGM-07_ancient-temple-sunset-take2',
}
def music(kind_or_path, db=-28.0):
    """Schedule background music from common BGM library or path (CH-11, D-065)."""
    BGM.clear(); BGM.append((kind_or_path, db))

def _load_bgm_file(kind_or_path, dur, sr, fade_in=1.0, fade_out=3.0, xfade=2.5):
    import numpy as np
    stem = BGM_FILES.get(kind_or_path, kind_or_path)
    dirs = [d for d in (BGM_DIR, BGM_DIR_LEGACY) if os.path.isdir(d)]
    path = next((os.path.join(d, stem + ext) for d in dirs for ext in ('', '.mp3', '.wav') if os.path.isfile(os.path.join(d, stem + ext))), None)
    if not path and os.path.isfile(kind_or_path): path = kind_or_path
    if not path: return None
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True)
    y = np.frombuffer(r.stdout, np.int16).astype(float) / 32768.0
    if dur:
        n_target = int(sr * dur)
        if len(y) < n_target:
            n_xfade = int(xfade * sr)
            if len(y) <= n_xfade * 2: n_xfade = len(y) // 4
            unit_step = len(y) - n_xfade
            repeats = int(np.ceil((n_target - len(y)) / unit_step)) + 1
            total_len = len(y) + repeats * unit_step
            buf = np.zeros(total_len)
            weights = np.zeros(total_len)
            w_in = np.linspace(0, 1, n_xfade)
            w_out = np.linspace(1, 0, n_xfade)
            pos = 0
            for rep in range(repeats + 1):
                w = np.ones(len(y))
                if rep > 0: w[:n_xfade] = w_in
                w[-n_xfade:] = w_out
                buf[pos:pos + len(y)] += y * w
                weights[pos:pos + len(y)] += w
                pos += unit_step
            valid = weights > 1e-6
            buf[valid] /= weights[valid]
            y = buf[:n_target]
        else:
            y = y[:n_target]
        n_fi = int(fade_in * sr)
        if n_fi > 0 and len(y) > n_fi: y[:n_fi] *= np.linspace(0, 1, n_fi)
        n_fo = int(fade_out * sr)
        if n_fo > 0 and len(y) > n_fo: y[-n_fo:] *= np.linspace(1, 0, n_fo)
    return y

_SFX_WAV_CACHE = {}
def _load_sfx_file(kind, dur, sr):
    import numpy as np
    stem = SFX_FILES.get(kind)
    if not stem: return None
    dirs = [d for d in (SFX_DIR, SFX_DIR_LEGACY) if os.path.isdir(d)]
    path = None
    for d in dirs:
        p = next((os.path.join(d, stem + ext) for ext in ('.mp3', '.wav', '.m4a', '.ogg') if os.path.isfile(os.path.join(d, stem + ext))), None)
        if p: path = p; break
    if not path: return None
    if path not in _SFX_WAV_CACHE:
        r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'], capture_output=True, check=True)
        _SFX_WAV_CACHE[path] = np.frombuffer(r.stdout, np.int16).astype(float) / 32768.0
    y = _SFX_WAV_CACHE[path].copy()
    if dur:
        n = int(sr * dur)
        if len(y) < n and kind == 'sea': y = np.tile(y, n // len(y) + 1)[:n]
        else: y = y[:n]
        fade_s = min(0.8 if kind == 'sea' else 0.15, dur / 3)
        t = np.arange(len(y)) / sr
        y *= np.minimum(1.0, np.minimum(t, (len(y) / sr) - t) / max(fade_s, 0.01))
    return y

def _synth(kind, dur, sr, rng):
    import numpy as np
    if kind in ('whoosh', 'paper'):
        n = int(sr * (dur or 1.6)); x = rng.standard_normal(n); u = np.linspace(0, 1, n)
        fc = 250 + 2200 * np.sin(np.pi * u) ** 2                      # cutoff sweeps up and back down
        a = 1 - np.exp(-2 * np.pi * fc / sr); y = np.empty(n); z = 0.0
        for i in range(n): z += a[i] * (x[i] - z); y[i] = z
        return y * np.sin(np.pi * u) ** 2
    if kind in ('chime', 'card'):
        n = int(sr * (dur or 2.2)); t = np.arange(n) / sr
        y = sum(g * np.sin(2 * np.pi * 523.25 * m * t) * np.exp(-t / (0.9 / m)) for m, g in ((1, 1.0), (2.0, 0.3), (3.01, 0.12)))
        return y * np.minimum(1, t / 0.012)
    if kind == 'tick':
        n = int(sr * 0.09); t = np.arange(n) / sr; x = rng.standard_normal(n)
        y = np.convolve(x, np.ones(6) / 6, 'same') - np.convolve(x, np.ones(40) / 40, 'same')   # band-limited click
        return (y + 0.5 * np.sin(2 * np.pi * 1800 * t)) * np.exp(-t / 0.018)
    if kind == 'ceramic':
        n = int(sr * (dur or 0.9)); t = np.arange(n) / sr
        y = sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / d_) for f, g, d_ in ((390, 0.8, 0.09), (740, 0.5, 0.06), (1180, 0.2, 0.035)))
        return y * np.minimum(1, t / 0.004)
    if kind == 'sea':
        n = int(sr * dur); w = np.cumsum(rng.standard_normal(n)); w -= np.convolve(w, np.ones(sr // 4) / (sr // 4), 'same')   # brown noise, drift removed
        t = np.arange(n) / sr; env = 0.6 + 0.4 * np.sin(2 * np.pi * 0.11 * t) ** 2
        fade = np.minimum(1, np.minimum(t, dur - t) / 1.0); return w * env * fade
    if kind == 'linger':
        d_ = dur or 4.0; n = int(sr * d_); t = np.arange(n) / sr
        y = (0.55 * np.sin(2 * np.pi * 293.66 * t) * np.exp(-t / 2.2)
             + 0.45 * np.sin(2 * np.pi * 329.63 * t) * np.exp(-t / 2.6)
             + 0.35 * np.sin(2 * np.pi * 440.00 * t) * np.exp(-t / 3.0)
             + 0.15 * np.sin(2 * np.pi * 146.83 * t) * np.exp(-t / 2.8))
        return y * np.minimum(1.0, t / 0.35) * np.exp(-np.maximum(0.0, t - d_ * 0.55) / 1.1)
    if kind in ('bowl', 'singing_bowl'):
        d_ = dur or 3.5; n = int(sr * d_); t = np.arange(n) / sr
        f0 = 216.0; beat = 1.0 + 0.15 * np.sin(2 * np.pi * 2.2 * t)
        y = (1.00 * np.sin(2 * np.pi * f0 * t) * beat * np.exp(-t / 2.6)
             + 0.55 * np.sin(2 * np.pi * (f0 * 2.76) * t) * (1.0 + 0.1 * np.sin(2 * np.pi * 3.1 * t)) * np.exp(-t / 1.8)
             + 0.25 * np.sin(2 * np.pi * (f0 * 5.40) * t) * np.exp(-t / 1.1)
             + 0.10 * np.sin(2 * np.pi * (f0 * 8.90) * t) * np.exp(-t / 0.6)
             + 0.04 * np.sin(2 * np.pi * (f0 * 13.2) * t) * np.exp(-t / 0.3))
        tap = np.exp(-t / 0.015) * np.sin(2 * np.pi * 180 * t) * 0.3
        y = (y + tap) * np.minimum(1.0, t / 0.015) * np.minimum(1.0, (d_ - t) / 0.3)
        return y / (np.max(np.abs(y)) + 1e-9)
    raise ValueError(kind)

def mix_sfx(voice_wav, out_wav, sr=48000):
    """voice + scheduled effects -> out_wav (mono). Returns the number of effects mixed."""
    import numpy as np, wave
    with wave.open(voice_wav) as f: v = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(float) / 32768
    n = max([len(v)] + [int((t0 + (d or 2.5) + 0.1) * sr) for k, t0, d, _ in SFX]); out = np.zeros(n); out[:len(v)] = v
    voiced = v[np.abs(v) > 0.02]; ref = np.sqrt(np.mean(voiced ** 2)) if len(voiced) else 0.1   # RMS of the speech, not the pauses
    rng = np.random.default_rng(7); warned = set()
    for k, t0, d, db in SFX:
        y = _load_sfx_file(k, d, sr)
        if y is None:
            if k not in warned:
                print(f'[SFX] Missing {SFX_FILES.get(k, k)}.mp3 in {SFX_DIR}; using fallback synth (see Channel/SFX/README.md)', flush=True)
                warned.add(k)
            y = _synth(k, d, sr, rng)
        y = y / (np.sqrt(np.mean(y ** 2)) + 1e-9) * ref * 10 ** ((SFX_DB[k] + db) / 20)
        i = int(t0 * sr); out[i:i + len(y)] += y[:n - i]
    if BGM:
        k_bgm, db_bgm = BGM[0]
        y_bgm = _load_bgm_file(k_bgm, len(out) / sr, sr)
        if y_bgm is not None:
            tgt_b = ref * 10 ** (db_bgm / 20)
            scale_b = tgt_b / (np.sqrt(np.mean(y_bgm ** 2)) + 1e-9)
            L = min(len(out), len(y_bgm))
            out[:L] += y_bgm[:L] * scale_b
    out = np.clip(out, -0.99, 0.99)
    with wave.open(out_wav, 'w') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr); f.writeframes((out * 32767).astype(np.int16).tobytes())
    return len(SFX)

def mark(box, what='drawn shape'):
    """Check a shape drawn directly with ImageDraw (not through put()) against the protected boxes."""
    for r in _PROT:
        if box[0] < r[2] and box[2] > r[0] and box[1] < r[3] and box[3] > r[1]:
            VIOLATIONS.append((_CTX.get('sc'), round(_CTX.get('t', 0), 2), tuple(int(v) for v in box), tuple(int(v) for v in r))); return

_PAD, _SHOW_CACHE = {}, {}
def _show(img, left, top, cw, w, h):
    """Scale the crop to w x h at sub-pixel precision. A crop reaching past the image is taken from a copy
    of the image on a margin of background colour (made once), so a zoom out of the wide view does not shake."""
    if _CHECK[0]: return Image.new('RGB', (w, h), BG)
    ck = (id(img), round(left, 3), round(top, 3), round(cw, 3), w, h)
    if ck in _SHOW_CACHE and _SHOW_CACHE[ck][0] is img: return _SHOW_CACHE[ck][1].copy()
    orig_img = img; k = 1
    while k < 8 and cw / w >= 3 * k: k *= 2            # a wide view samples a pre-reduced copy (still at least 1.5 source pixels per output pixel)
    if k > 1:
        key = (id(img), k)
        if key not in _PAD: _PAD[key] = img.reduce(k)
        img, left, top, cw = _PAD[key], left / k, top / k, cw / k
    IW, IH = img.size; chh = cw * h / w
    px, py = max(0, -left, left + cw - IW), max(0, -top, top + chh - IH)
    if px > 1e-6 or py > 1e-6:
        key = id(img); pad = _PAD.get(key)
        if not pad or pad[0] < px or pad[1] < py:
            mx, my = int(px // 256 + 1) * 256, int(py // 256 + 1) * 256
            big = Image.new('RGB', (IW + 2 * mx, IH + 2 * my), getattr(orig_img, 'bg', BG)); big.paste(img, (mx, my)); pad = _PAD[key] = (mx, my, big)   # an image may carry bg: the colour of its own backdrop (owner, video 07)
        img_src, left, top = pad[2], left + pad[0], top + pad[1]
    else: img_src = img
    res = img_src.resize((w, h), Image.LANCZOS, box=(left, top, left + cw, top + chh))
    if len(_SHOW_CACHE) >= 8: _SHOW_CACHE.clear()
    _SHOW_CACHE[ck] = (orig_img, res); return res.copy()

def cam(img, cx, cy, ch, w=W, h=H, ox=0, oy=0):
    """Crop a box of height ch around the focal point (cx, cy) in source pixels, scaled to w x h.
    The focal point lands at FOCUS_Y of a full-height frame (D-029), not at its centre, so the
    detail sits above the subtitles; the box is clamped to the image. A box larger than the image
    (see wide()) shows the whole image on the background colour.
    An image loaded at a higher resolution than the one the boxes were measured on carries
    box_scale (e.g. 1.47 for a full-size TIFF of a print JPEG); boxes are scaled by it."""
    left, top, cw = protect(img, cx, cy, ch, w, h, ox, oy); return _show(img, left, top, cw, w, h)

def move(img, keys, t, w=W, h=H, ox=0, oy=0):
    """Camera move through keys [(time, box), ...], eased in and out between keys, as a picture.
    Between two boxes of different size the crop scales about the one fixed point that maps the first
    crop onto the second, at a steady rate: every point of the picture travels in a straight line, with
    no drift and no kink where a crop meets the edge of the image (owner, video 02 v2). Same size: a pan."""
    R_ = [(tk, rect_of(img, *b, w, h)) for tk, b in keys]
    if t <= R_[0][0]: l, tp, cw = R_[0][1]
    elif t >= R_[-1][0]: l, tp, cw = R_[-1][1]
    else:
        for (t0, a), (t1, b) in zip(R_, R_[1:]):
            if t <= t1: break
        u = ease((t - t0) / (t1 - t0)) if t1 > t0 else 1; r = b[2] / a[2]
        if abs(r - 1) < 1e-4: l, tp, cw = lerp(a[0], b[0], u), lerp(a[1], b[1], u), a[2]
        else:
            fx, fy = (b[0] - r * a[0]) / (1 - r), (b[1] - r * a[1]) / (1 - r); q = r ** u
            l, tp, cw = fx + (a[0] - fx) * q, fy + (a[1] - fy) * q, a[2] * q
    _register(img, l, tp, cw, w, h, ox, oy); return _show(img, l, tp, cw, w, h)

def wide(img, push=0.0):
    """Camera box of the whole image fitted to the frame width (in box pixels), pushed in by `push` (0.04 = 4 %)."""
    k = getattr(img, 'box_scale', 1.0); IW, IH = img.size[0] / k, img.size[1] / k
    ch = IW * H / W / (1 + push); return (IW / 2, IH / 2 + ch * (FOCUS_Y / H - 0.5), ch)

def path(keys, t):
    """keys: [(time, (cx, cy, ch)), ...]; eased in-out between keys. The crop height changes geometrically,
    so a zoom keeps one speed to the eye instead of rushing at the end."""
    if t <= keys[0][0]: return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            u = ease((t - t0) / (t1 - t0)) if t1 > t0 else 1
            return (lerp(a[0], b[0], u), lerp(a[1], b[1], u), a[2] * (b[2] / a[2]) ** u)
    return keys[-1][1]

def _balance(text, font, maxw, d):
    """Two lines of about equal width, broken after punctuation when that costs little."""
    ws = text.split(); best = None
    for i in range(1, len(ws)):
        a, b = ' '.join(ws[:i]), ' '.join(ws[i:]); wa, wb = d.textlength(a, font=font), d.textlength(b, font=font)
        if max(wa, wb) > maxw: continue
        cost = abs(wa - wb) - (0.25 * maxw if ws[i - 1][-1] in ',;:—' else 0)
        if best is None or cost < best[0]: best = (cost, [a, b])
    return best[1] if best else _wrap(text, font, maxw, d)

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
def text(txt, kind, x0=SAFE_L, x1=SAFE_R, cy=TITLE_CY, size=None):
    """kind: 'title' (Bold 90, down to 72 for one line, max 2 lines), 'sub' (Regular 48), 'credit' (Regular 34 auto-shrunk to fit [x0, x1], top right), 'note' (Regular 40, centred at cy)."""
    key = (txt, kind, x0, x1, cy, size)
    if key in _cache: return _cache[key]
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    SH = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(SH)
    if kind == 'credit':
        sz = size or 34
        while sz > 22 and d.textlength(txt, font=ImageFont.truetype(REG(), sz)) > x1 - x0 - 16: sz -= 2
        f = ImageFont.truetype(REG(), sz); tw = d.textlength(txt, font=f); y_cr = 195
        ds.text((x1 - tw + 2, y_cr + 2), txt, font=f, fill=(0, 0, 0, 200), stroke_width=4, stroke_fill=(0, 0, 0, 200))
        d.text((x1 - tw, y_cr), txt, font=f, fill=(255, 255, 255, 217))
        SH = SH.filter(ImageFilter.GaussianBlur(3)); SH.alpha_composite(L); SH.info["bbox"] = _ink(SH); SH.info["is_text"] = True; _cache[key] = SH; return SH
    if kind == 'note':   # a short centred line in Regular (e.g. what the picture shows), at cy
        sz = size or 36
        while sz > 24 and d.textlength(txt, font=ImageFont.truetype(REG(), sz)) > x1 - x0 - 24: sz -= 2
        f = ImageFont.truetype(REG(), sz); lines = [txt]; lh = f.size * 1.2; top = cy - lh / 2
        for i, ln in enumerate(lines): _line(d, ds, ((x0 + x1) / 2, top + i * lh), ln, f, WHITE, 2)
        SH = SH.filter(ImageFilter.GaussianBlur(5)); SH.alpha_composite(L); SH.info["bbox"] = _ink(SH); SH.info["is_text"] = True; _cache[key] = SH; return SH
    if kind == 'title':
        size = 90
        while size > 72 and d.textlength(txt, font=ImageFont.truetype(BOLD(), size)) > x1 - x0: size -= 6
        if d.textlength(txt, font=ImageFont.truetype(BOLD(), size)) > x1 - x0: size = 90
        while True:
            f = ImageFont.truetype(BOLD(), size); lines = _wrap(txt, f, x1 - x0, d)
            if len(lines) <= 2 or size <= 60: break
            size -= 6
        lh = size * (1.54 if len(lines) > 1 and any(c.isalpha() and ord(c) > 127 for c in txt) else 1.15); top = cy - lh * len(lines) / 2
    else:
        f = ImageFont.truetype(REG(), SUB_SIZE); lines = _wrap(txt, f, x1 - x0, d); lh = SUB_SIZE * 1.3
        if len(lines) == 2: lines = _balance(txt, f, x1 - x0, d)   # no one-word orphan on the second line (review of video 02 v6)
        top = SUB_BOTTOM - lh * len(lines)
        if len(lines) > 2: sys.exit(f'subtitle over two lines: {txt!r}')
    for i, ln in enumerate(lines): _line(d, ds, ((x0 + x1) / 2, top + i * lh), ln, f, WHITE, 2)
    SH = SH.filter(ImageFilter.GaussianBlur(6)); SH.alpha_composite(L); SH.info["bbox"] = _ink(SH); SH.info["is_text"] = True; _cache[key] = SH; return SH

def _ink(layer): return layer.getchannel('A').point(lambda v: 255 if v > 32 else 0).getbbox()
def put(fr, layer, a):
    if a <= 0: return
    b = layer.info.get('bbox') if 'bbox' in layer.info else _ink(layer)   # text() layers carry their box; others are measured
    if b and a > 0.05:
        if layer.info.get('is_text') and (b[0] < SAFE_L - 24 or b[2] > SAFE_R + 24):
            TEXT_OVERFLOW.append((_CTX.get('sc'), round(_CTX.get('t', 0), 2), b))
        for r in _PROT:
            if b[0] < r[2] and b[2] > r[0] and b[1] < r[3] and b[3] > r[1]:
                VIOLATIONS.append((_CTX.get('sc'), round(_CTX.get('t', 0), 2), b, tuple(int(v) for v in r))); break
    if _CHECK[0]: return
    if a < 1:
        layer = layer.copy(); layer.putalpha(layer.getchannel('A').point(lambda v: int(v * a)))
    fr.alpha_composite(layer)

def fade(t, t0, t1, f=0.3): return min(ease((t - t0) / f), ease((t1 - t) / f)) if t0 <= t <= t1 else 0

def read_voice(script_md):
    """Voice-over per SC number, from the script's section 2 table (heading '## 2. ...'), in play order (the row order of the table, not the SC number)."""
    m = re.search(r'\n## 2\. [^\n]*\n', open(script_md, encoding='utf-8').read())
    if not m: sys.exit(script_md + ': no section 2 (scene table)')
    text_ = open(script_md, encoding='utf-8').read()
    body = text_[m.end():].split('\n## ', 1)[0]
    vo = {}
    for line in body.splitlines():
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        m = re.match(r'SC-(\d+)', c[0]) if c else None
        if m and len(c) >= 4: vo[int(m.group(1))] = re.sub(r'\s*\[[^\]]*\]\s*', ' ', c[2]).strip()
    return vo

_ABBR = r'(?<!\bMr\.)(?<!\bMrs\.)(?<!\bMs\.)(?<!\bDr\.)(?<!\bSt\.)(?<!\bNo\.)(?<!\bca\.)(?<!\bvs\.)(?<!\bc\.)(?<!\b[A-Z]\.)'
def sentences(t):
    """Sentences of a voice-over; abbreviations (Mr., Dr., St., No., ca., c., single initials) and curly quotes handled."""
    t = t.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'")
    return [s for s in re.split(r'(?<=[.?!]")\s+|' + _ABBR + r'(?<=[.?!])\s+(?=[A-ZÀÁÂÃÈÉÊÌÍÒÓÔÕÙÚĂĐĨŨƠƯẠ-Ỹ0-9"])', t) if s]
_ALIGN = {}   # voice-over text of a segment -> [(char offset of a word, second in the segment)], set from an SRT
def _time_of(vo, dur, pos):
    words = _ALIGN.get(vo)
    if not words: return dur * pos / len(vo)
    best = min(words, key=lambda w: abs(w[0] - pos)); return best[1]
def marks(vo, dur):
    """Start second of each sentence of a segment (from the SRT when given, else by share of characters)."""
    out, pos = [], 0
    for s in sentences(vo):
        i = vo.index(s, pos); out.append(_time_of(vo, dur, i)); pos = i + len(s)
    return out
def at(vo, dur, phrase): return _time_of(vo, dur, vo.index(phrase))

def parse_srt(path):
    cues = []
    for block in re.split(r'\n\s*\n', open(path, encoding='utf-8-sig').read().strip()):
        lines = block.strip().splitlines()
        m = next((re.match(r'(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)', l) for l in lines if '-->' in l), None)
        if not m: continue
        g = [int(x) for x in m.groups()]; t0 = g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000; t1 = g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000
        txt = ' '.join(l for l in lines[lines.index(next(l for l in lines if '-->' in l)) + 1:]).strip()
        if txt: cues.append((t0, t1, txt))
    if not cues: sys.exit(path + ': no subtitle cues')
    return cues

def align(vo_by_sc, cues):
    """Map script words to SRT words by position (the SRT is a transcript of the same text).
    Returns {sc: (start, end)} in seconds of the voice file and fills _ALIGN."""
    tw = []  # (second) of every SRT word, spread evenly inside its cue
    for t0, t1, txt in cues:
        ws = txt.split()
        for k in range(len(ws)): tw.append(t0 + (t1 - t0) * k / len(ws))
    sw = []  # (sc, char offset) of every script word
    for sc in vo_by_sc:  # play order = row order of the scene table
        for m in re.finditer(r'\S+', vo_by_sc[sc]): sw.append((sc, m.start()))
    norm = lambda w: re.sub(r"[^\w']", '', w.replace('\u2019', "'").lower())
    srt_words = [norm(w) for _, _, txt in cues for w in txt.split()]
    script_words = [norm(vo_by_sc[sc][p:].split(None, 1)[0]) for sc, p in sw]
    if srt_words != script_words:
        bad = next(i for i, (a, b) in enumerate(zip(srt_words + [''] * len(script_words), script_words + [''] * len(srt_words))) if a != b)
        sys.exit(f'SRT words differ from the script at word {bad} ({srt_words[bad:bad + 3]} vs {script_words[bad:bad + 3]}): make the SRT with make_srt.py')
    secs = [tw[min(len(tw) - 1, round(i * len(tw) / len(sw)))] for i in range(len(sw))]
    first = {}
    for (sc, _), s in zip(sw, secs): first.setdefault(sc, s)
    order = list(vo_by_sc); spans = {}
    for i, sc in enumerate(order):
        start = 0.0 if i == 0 else first[sc]
        end = first[order[i + 1]] if i + 1 < len(order) else cues[-1][1] + 0.6
        spans[sc] = (start, end)
    for (sc, pos), s in zip(sw, secs): _ALIGN.setdefault(vo_by_sc[sc], []).append((pos, s - spans[sc][0]))
    return spans

def subs(vo, dur):
    chunks, cur = [], ''
    for w_ in vo.split():
        t = (cur + ' ' + w_).strip()
        if len(t) > 44 and cur: chunks.append(cur); cur = w_; continue
        cur = t
        if w_[-1] in '.,:;?"' and len(cur) >= 20: chunks.append(cur); cur = ''
    if cur: chunks.append(cur)
    # Never flash a short orphan chunk (< 0.8 s, TX-3): merge or rebalance with neighbor.
    while len(chunks) >= 2:
        tot = sum(len(c) for c in chunks) or 1
        bad = next((i for i, c in enumerate(chunks) if dur * len(c) / tot < 0.8), None)
        if bad is None: break
        j = bad - 1 if bad > 0 else 0
        merged = chunks[j] + ' ' + chunks[j + 1]
        if len(merged) <= 68:
            chunks[j:j + 2] = [merged]
        else:
            ws = merged.split()
            best = min(range(1, len(ws)), key=lambda k: abs(len(' '.join(ws[:k])) - len(' '.join(ws[k:]))))
            cand = [' '.join(ws[:best]), ' '.join(ws[best:])]
            if min(len(cand[0]), len(cand[1])) * dur / tot >= 0.8:
                chunks[j:j + 2] = cand
            else:
                chunks[j:j + 2] = [merged]
    tot = sum(len(c) for c in chunks); out, t0 = [], 0.
    for c in chunks:
        t1 = t0 + dur * len(c) / tot; out.append((t0, t1, c)); t0 = t1
    return out

class Clip:
    """Read an existing clip frame by frame (e.g. a map clip under clips/)."""
    def __init__(self, path):
        self.path = path; self.p = None; self.last = None
    def next(self):
        if _CHECK[0]: return Image.new('RGB', (W, H), BG)
        if self.p is None:
            self.p = subprocess.Popen(['ffmpeg', '-loglevel', 'quiet', '-i', self.path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        b = self.p.stdout.read(W * H * 3)
        if len(b) == W * H * 3: self.last = Image.frombytes('RGB', (W, H), b)
        if self.last is None: sys.exit('clip gave no frame (missing file or not 1080x1920)')
        return self.last.copy()

QUALITY = {'sample': ('23', '1700k'), 'final': ('18', '3200k')}   # (crf, maxrate); final stays under 50 MiB for about 2 minutes
def nframes(dur): return int(round(dur * FPS))
def encode(out_path, dur, fn, quality='sample'):
    crf, maxrate = QUALITY[quality]
    thr = ['-threads', '2'] if os.environ.get('_RENDER_WORKER') else []
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
        '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
        '-c:v', 'libx264', '-profile:v', 'high', '-level', '4.1', '-g', '60', '-sc_threshold', '0', '-crf', crf, '-maxrate', maxrate, '-bufsize', str(int(maxrate[:-1]) * 2) + 'k',
        '-preset', 'slow'] + thr + ['-movflags', '+faststart', out_path], stdin=subprocess.PIPE)
    for i in range(nframes(dur)): p.stdin.write(fn(i / FPS).convert('RGB').tobytes())
    p.stdin.close(); p.wait()
    size = os.path.getsize(out_path)
    if size >= MAX_BYTES: sys.exit(f'{out_path}: {size} bytes, over the 50 MiB limit of D-028; lower maxrate')

def _cue_chunks(cues, t0, t1):
    """SRT cues inside [t0, t1), re-timed from t0; a cue over two lines is split by characters."""
    out = []
    for a, b, txt in cues:
        if b <= t0 or a >= t1: continue
        for s0, s1, c in subs(txt, b - a): out.append((a + s0 - t0, a + s1 - t0, c))
    return out

def run(video_dir, segments, out_dir, argv):
    """segments: {sc: (seconds, factory(vo, dur) -> frame_fn(t), file name)}.
    argv: [] renders all; '3 5' renders those; 'stills 3 5' writes contact sheets; 'full' also joins all into one file.
    srt=<file>: scene lengths, sentence starts and subtitles from the voice transcript (seconds in segments are ignored).
    tail=<seconds>: extra time after the last word, added to the last scene in play order (the end object card, D-033).
    voice=<file> final=<name.mp4>: join all, add the voice normalised to about -14 LUFS (AAC), write <name.mp4>."""
    scripts = sorted(f for f in os.listdir(video_dir) if re.match(r'S\d+_.*\.md$', f))
    if len(scripts) != 1: sys.exit(f'{video_dir}: expected one script file S<n>_*.md, found {scripts}; pass the folder of one video')
    vo = read_voice(os.path.join(video_dir, scripts[0]))
    os.makedirs(out_dir, exist_ok=True)
    opt = dict(a.split('=', 1) for a in argv if '=' in a); argv = [a for a in argv if '=' not in a]
    cues = parse_srt(opt['srt']) if 'srt' in opt else None
    if cues:
        spans = align({sc: vo[sc] for sc in vo if sc in segments}, cues)   # play order = row order of the scene table
        segments = {sc: (round((spans[sc][1] - spans[sc][0]) * FPS) / FPS, mk, name) for sc, (_, mk, name) in segments.items()}
        if 'tail' in opt:   # extra seconds after the last word, on the last scene (the 3-s object card, D-033)
            last = [sc for sc in vo if sc in segments][-1]; d0, mk0, n0 = segments[last]
            segments[last] = (round((d0 + float(opt['tail'])) * FPS) / FPS, mk0, n0); spans[last] = (spans[last][0], spans[last][1] + float(opt['tail']))
        print('scene seconds from SRT:', {sc: round(segments[sc][0], 2) for sc in segments})
    def frame_fn(sc):
        dur, mk, _ = segments[sc]; fn = mk(vo[sc], dur)
        S = _cue_chunks(cues, spans[sc][0], spans[sc][1]) if cues else subs(vo[sc], dur)
        def f(t):
            _frame_start(sc, t); fr = fn(t); orient(sc, t)
            for a, b, c in S: put(fr, text(c, 'sub'), 1 if a <= t < b else 0)
            return fr
        return f
    order = [sc for sc in vo if sc in segments]   # play order = row order of the scene table
    def report(whole_video):
        ok = True; seen = {}; seen_ov = {}
        for sc, t, b, r in VIOLATIONS:
            seen.setdefault(sc, []).append(t)
            if os.environ.get('DBG'): print('  violation', sc, t, b, r)
        for sc, t, b in TEXT_OVERFLOW: seen_ov.setdefault(sc, []).append((t, b))
        for sc in order:
            if sc in seen: ts = seen[sc]; print(f'TEXT ON A PROTECTED REGION: SC-{sc} at {ts[0]:.2f}-{ts[-1]:.2f} s ({len(ts)} frames)'); ok = False
            if sc in seen_ov: ts = seen_ov[sc]; print(f'TEXT OUTSIDE SAFE AREA [{SAFE_L}, {SAFE_R}]: SC-{sc} at {ts[0][0]:.2f}-{ts[-1][0]:.2f} s (bbox={ts[0][1]})'); ok = False
        if whole_video:   # a cut is only known when the scene before it was rendered too
            runs = []
            for sc, t in ORIENT:
                if runs and runs[-1][0] == sc and t - runs[-1][2] < 2.5 / FPS: runs[-1][2] = t
                else: runs.append([sc, t, t])
            for sc, t0, t1 in runs: print(f'INVALID CAMERA TRANSITION (AX-12): SC-{sc} at {t0:.2f}-{t1:.2f} s; use continuous same-plane move(), crossfade(), or an establishing frame'); ok = False
        return ok
    jobs = int(opt.get('jobs', os.cpu_count() or 1))
    def _check_seq(scenes):
        if len(scenes) == len(order): test_orient_rules()
        _CHECK[0] = True; VIOLATIONS.clear(); TEXT_OVERFLOW.clear(); ORIENT.clear(); _PREV[0] = None
        for sc in scenes:
            f = frame_fn(sc)
            for i in range(nframes(segments[sc][0])): f(i / FPS)
        _CHECK[0] = False
        return report(len(scenes) == len(order))
    def _parallel(scenes, q_env):
        import concurrent.futures
        env = dict(os.environ, _RENDER_WORKER='1', _RENDER_QUALITY=q_env)
        base = [sys.executable, sys.argv[0], out_dir] + [f'{k}={opt[k]}' for k in ('srt', 'tail') if k in opt]
        def _one(sc):
            r = subprocess.run(base + [str(sc)], env=env, capture_output=True, text=True)
            out_txt = '\n'.join(l for l in (r.stdout + '\n' + r.stderr).splitlines() if l and not l.startswith('scene seconds from SRT:'))
            if out_txt: print(out_txt, flush=True)
            return r.returncode == 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=min(len(scenes), jobs)) as ex:
            futs = [ex.submit(_one, sc) for sc in scenes]
            return all(f.result() for f in concurrent.futures.as_completed(futs))
    if argv and argv[0] == 'check':   # every frame, no encoding: fails on text over a protected region or a cut to a close-up
        pick = [int(a) for a in argv[1:]]; scenes = [s_ for s_ in order if s_ in pick] or order
        ok = _check_seq(scenes)
        print('check: ' + ('OK, no text on a protected region' + ('' if pick else ', no cut to a close-up') if ok else 'FAILED')); sys.exit(0 if ok else 1)
    if argv and argv[0] == 'stills':
        for sc in map(int, argv[1:]):
            dur = segments[sc][0]; f = frame_fn(sc); ts = [round((dur * k / 5 + 0.2) * FPS) for k in range(5)]
            ims = []
            for i in range(nframes(dur)):
                fr = f(i / FPS)
                if i in ts: ims.append(fr.convert('RGB').resize((216, 384)))
            c = Image.new('RGB', (226 * len(ims), 384), 'white')
            for i, im in enumerate(ims): c.paste(im, (i * 226, 0))
            c.save(os.path.join(out_dir, f'still-sc{sc}.jpg')); print('still', sc)
        return
    full = 'full' in argv or 'final' in opt; pick = [int(a) for a in argv if a.isdigit()]; todo = [s_ for s_ in order if s_ in pick] or order
    qual = os.environ.get('_RENDER_QUALITY') or ('final' if 'final' in opt else 'sample')
    if len(todo) > 1 and jobs > 1 and not os.environ.get('_RENDER_WORKER'):
        if not _check_seq(todo): sys.exit('fix the camera box or the text position (see above)')
        if not _parallel(todo, qual): sys.exit('parallel segment encode failed')
    else:
        for sc in todo:
            encode(os.path.join(out_dir, segments[sc][2]), segments[sc][0], frame_fn(sc), qual); print('done', segments[sc][2], flush=True)
        if not os.environ.get('_RENDER_WORKER') and not report(not pick): sys.exit('fix the camera box or the text position (see above)')
    if full:
        lst = os.path.join(out_dir, 'list.txt')
        open(lst, 'w').write(''.join(f"file '{segments[s][2]}'\n" for s in vo if s in segments))   # play order, not SC number
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', os.path.join(out_dir, 'sample-full-silent.mp4')], check=True)
        print('done sample-full-silent.mp4')
    if 'final' in opt:
        if 'voice' not in opt: sys.exit('final=<name> needs voice=<file>')
        dst = os.path.join(out_dir, opt['final'])
        SFX.clear(); off = 0.0
        for sc in order:   # collect the effects of every scene in play order (a partial render still mixes them all)
            _OFFSET[0] = off; segments[sc][1](vo[sc], segments[sc][0]); off += segments[sc][0]
        _OFFSET[0] = 0.0
        if 'bgm' in opt or 'music' in opt:
            music(opt.get('bgm') or opt.get('music'), db=float(opt.get('bgm_db', -28.0)))
        if SFX or BGM:
            vw, mw = os.path.join(out_dir, 'voice.wav'), os.path.join(out_dir, 'voice+sfx.wav')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', opt['voice'], '-ac', '1', '-ar', '48000', '-c:a', 'pcm_s16le', vw], check=True)
            print('sound effects & bgm mixed:', mix_sfx(vw, mw)); opt['voice'] = mw
        first = f'loudnorm=I={LOUD_I}:TP={LOUD_TP}:LRA={LOUD_LRA}'
        err = subprocess.run(['ffmpeg', '-hide_banner', '-i', opt['voice'], '-af', first + ':print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
        import json as _j; m = _j.loads(err[err.rindex('{'):err.rindex('}') + 1])   # pass 1: measure
        second = (first + f":measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                  f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(out_dir, 'sample-full-silent.mp4'), '-i', opt['voice'],
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', second + ',aresample=48000,apad', '-c:a', 'aac', '-b:a', '192k', '-ac', '2',
                        '-shortest', '-movflags', '+faststart', dst], check=True)   # pass 2: linear gain to the target; apad + shortest: the video sets the length, so a tail (end card) after the last word is kept
        if os.path.getsize(dst) >= MAX_BYTES: sys.exit(f'{dst}: over 50 MiB (D-028)')
        print('done', dst)
