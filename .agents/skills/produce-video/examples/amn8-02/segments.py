#!/usr/bin/env python3
"""Edit of AMN-8 video 02, Arrival of the "Southern Barbarians" (Cleveland 1960.193).
Second worked example: one very large image, scenes in a play order that differs from the SC numbers
(SC-1, 2, 3, 10, 4, 9, 5, 6, 7, 8, 11): SEGMENTS is written in play order, and render_lib follows the
row order of the script table, not the SC number.

Usage (from the repository root):
  HIRES=<6800 px JPEG of the CC0 full TIFF> FONTS=<Be Vietnam Pro folder> \
  python3 .agents/skills/produce-video/examples/amn8-02/segments.py <out_dir> [check | stills N.. | N.. | full] \
    [srt=<VA-09 srt> voice=<VA-03 mp3> final=<name.mp4> tail=3]
Camera boxes are (focal x, focal y, crop height) in pixels of the print JPEG (3400 x 3098).
Orientation (owner, v1 and v2 reviews): every close-up is reached by a zoom in from the whole pair (WIDE), never by
a cut; to go to a distant detail, cut back to the whole pair and zoom in again (no zooming back out: dizzying).
R.move() scales about a fixed point, so the picture travels in straight lines. `check` fails on a cut to a close-up.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/namban-screen-2026'
PRINT = Image.open(os.path.join(VID, 'images', 'VA-01_screens-1960.193-print.jpg')).convert('RGB')
IW, IH = PRINT.size
# Faces the narration points at: no title, credit or subtitle may cover them (CS-007, PB-19).
WINDOWS = (1250, 610, 1600, 780)      # Japanese watchers at the windows, upper screen, centre
PRIESTS = (2340, 560, 2640, 720)      # heads of the black-robed group on the porch, upper screen, right
PROCESSION = (640, 820, 1120, 980)    # heads of the procession with wide brims, upper screen, left
SCREEN = PRINT
if os.environ.get('HIRES'):
    Image.MAX_IMAGE_PIXELS = None
    SCREEN = Image.open(os.environ['HIRES']).convert('RGB'); SCREEN.box_scale = SCREEN.size[0] / IW
SCREEN.protect = [WINDOWS, PRIESTS, PROCESSION]
SCREEN.orient_from_wide = True         # AX-12 Transition Model: multi-panel panoramic painting with 300+ small figures
SCREEN.planes = [(0, 1520), (1570, 3098)]   # physical panels: Upper Screen (street/watchers) vs Lower Screen (ship/harbour)
TOP = PRINT.crop((0, 0, IW, 1520))     # upper screen (procession, watchers)
CREDIT_REAL = 'Real museum photograph · The Cleveland Museum of Art'

# camera boxes (print pixels) — separated by plane (Upper Screen y: 0..1520 vs Lower Screen y: 1570..3098)
UPPER_WIDE_A, UPPER_WIDE_B = (1050, 720, 1400), (1380, 720, 1400)   # single-screen establishing view of the street; C = right of the procession faces so zooms to the windows never drag them through the subtitles
UPPER_WIDE_C = (1500, 720, 1340)   # single-screen establishing view of the street (4.3x larger than WIDE)
MEETING_FRAME = (1140, 840, 1680)  # dual-group frame: shows both Arrivals (left) & Watchers (right) simultaneously in one vertical view
LOWER_WIDE = (950, 2320, 1460)                                      # single-screen establishing view of the ship on the lower screen
HATS = (870, 960, 760); HATS_LOW = (870, 1106, 760)                 # heads high in the lower half, clear of the subtitles
PRIESTS_BOX = (2490, 720, 760)
SHIP_LOW, SHIP_MAST = (900, 2320, 1220), (880, 2060, 1080)          # stays inside Lower Screen (y >= 1570), never crossing the seam
WIN_A, WIN_B, BALCONY = (1330, 700, 620), (1490, 700, 620), (1800, 260, 800)
WIN_CLOSE = (1420, 700, 560)
# spotlights (R.spot): the detail the voice names stays lit, the rest of the picture dims (owner, v4 review)
SPOT_HATS = (650, 860, 1100, 1160)        # wide brims and puffed-out trousers of the procession
SPOT_PRIESTS = (2300, 570, 2570, 880)     # black-robed priests on the porch
SPOT_WINDOWS = (1250, 630, 1720, 770)     # Japanese faces at the two windows
GOLD_A, GOLD_B = (1980, 2150, 700), (2040, 2150, 660)   # field of applied gold with no figures, lower screen (SC-8: 'finished it with gold')
TOP_CY = 400                              # titles over the whole pair: below the platforms' top bar, above the picture

WIDE = R.wide(SCREEN)                  # both screens, fitted to the frame width
def wide(t): return R.wide(SCREEN, 0.03 * R.ease(t / 10))   # calm push-in, 3 % over 10 s (Motion Budget, AX-12)
def whole(t): return R.rgba(R.move(SCREEN, [(0, WIDE), (10, wide(10))], t))
def go(keys, t): return R.rgba(R.move(SCREEN, keys, t))

# Zoom 150% panoramic framing & glide (mobile-first / eliminates dead black bars):
# At ch = 4029 px, painting fills 77 % of frame height (instead of 51 % in WIDE),
# providing a slow, continuous panorama glide across the screens so the viewer can enjoy the painting.
CH_150 = int(WIDE[2] / 1.5)   # 4029 px crop height
def glide_150(t, dur=10.0, start_x=1250, end_x=2150):
    k = [(0, (start_x, 1550, CH_150)), (dur, (end_x, 1550, CH_150))]
    return R.rgba(R.move(SCREEN, k, t))

# Mobile-first intro framing (AX-1 / hook retention): Zoom 200% (ch = 3000, 100% full frame),
# balancing wide context (street procession + spectators + lower ship deck) with clear human figures.
INTRO_START = (1100, 1200, 3000)
INTRO_END   = (1450, 1200, 3000)

def sc1(vo, d):
    def f(t):   # Visual purpose: immediate clear search on the street; calm glide across the crowd; credit fits cleanly inside safe zone
        fr = R.rgba(R.move(SCREEN, [(0, INTRO_START), (d, INTRO_END)], t))
        R.put(fr, R.text("FIND THE 'SOUTHERN BARBARIANS'", 'title', cy=300), 1.0)
        R.put(fr, R.text(CREDIT_REAL, 'credit'), R.fade(t, 0.0, 3.0)); return fr
    return f
def sc2(vo, d):
    tp = R.at(vo, d, 'priests in black'); tw = R.at(vo, d, 'Wide brims'); tP = R.at(vo, d, "They're almost"); tm = R.at(vo, d, 'and the priests with them')
    t_pan0 = max(tp - 1.1, 1.2 + 2.2); t_pan1 = t_pan0 + 2.0   # smooth zoom to HATS in 1.2s, hold HATS >= 2.2 s, then pan to PRIESTS
    K = [(0, INTRO_END), (1.2, HATS), (t_pan0, HATS), (t_pan1, PRIESTS_BOX), (d, PRIESTS_BOX)]
    R.sound('whoosh', 0.15, 1.5); R.sound('chime', tw - 0.4); R.sound('whoosh', t_pan0 + 0.1, 1.4); R.sound('chime', tP - 0.4)
    def f(t):
        fr = go(K, t)
        R.spot(fr, SPOT_HATS, R.fade(t, tw - 0.2, t_pan0 + 0.2, 0.4)); R.spot(fr, SPOT_PRIESTS, R.fade(t, t_pan1, d - 0.6, 0.4))
        R.put(fr, R.text('ALMOST CERTAINLY PORTUGUESE', 'title', cy=R.TITLE_LOW_CY), R.fade(t, tP, tm)); return fr
    return f
def sc3(vo, d):
    # Starts on LOWER_WIDE (lower screen only), zooms into the hull, then tilts up the mast without crossing the seam at y=1520
    K = [(0, LOWER_WIDE), (0.6, LOWER_WIDE), (2.6, SHIP_LOW), (4.4, SHIP_LOW), (d - 1.5, SHIP_MAST), (d, SHIP_MAST)]
    R.sound('whoosh', 0.6, 1.8); R.sound('sea', 1.2, d - 1.2)
    def f(t):
        fr = go(K, t)
        R.put(fr, R.text("NANBAN: 'SOUTHERN BARBARIANS'", 'title'), R.fade(t, R.at(vo, d, 'The Japanese word'), d + 1)); return fr
    return f
def figure(dr, x, base, h, a):
    """A plain standing figure, h pixels tall (illustrative scale, VA-07)."""
    c = (235, 228, 210, int(235 * a)); hd = h * 0.13
    dr.ellipse([x - hd / 2, base - h, x + hd / 2, base - h + hd], fill=c)
    dr.rounded_rectangle([x - h * 0.11, base - h + hd * 1.1, x + h * 0.11, base - h * 0.45], radius=int(h * 0.05), fill=c)
    dr.rectangle([x - h * 0.09, base - h * 0.47, x - h * 0.015, base], fill=c); dr.rectangle([x + h * 0.015, base - h * 0.47, x + h * 0.09, base], fill=c)
def sc10(vo, d):
    t300 = R.at(vo, d, 'with more than three hundred')
    sw = 640; sh = int(sw * 146.7 / 337.2); x0 = 110; base = 880 + sh // 2   # one screen drawn to exact geometric ratio (W=3.372m, H=1.467m)
    small = TOP.resize((sw, sh), Image.LANCZOS)
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); a = R.ease(t / 0.6)
        fr.paste(small, (x0, base - sh)); dr = ImageDraw.Draw(fr)
        ph = int(sh * 170 / 146.7); fx = x0 + sw + 115; figure(dr, fx, base, ph, R.ease((t - 0.8) / 0.6)); R.mark((fx - 60, base - ph, fx + 60, base), 'scale figure')
        col = R.GOLD + (int(255 * a),)
        # Width dimension line below screen (3.372 m) and Height dimension line on left (1.467 m)
        dr.line([(x0, base + 28), (x0 + sw, base + 28)], fill=col, width=4)
        dr.line([(x0 - 24, base - sh), (x0 - 24, base)], fill=col, width=4)
        dr.line([(x0 - 32, base - sh), (x0 - 16, base - sh)], fill=col, width=4); dr.line([(x0 - 32, base), (x0 - 16, base)], fill=col, width=4)
        R.put(fr, R.text('EACH SCREEN: 3.37 M × 1.47 M', 'title'), R.fade(t, 0.2, t300))
        R.put(fr, R.text('300+ FIGURES (CANON)', 'title'), R.fade(t, t300, d + 1))
        lab = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lab); f_dim = ImageFont.truetype(R.REG(), 34)
        dl.text((x0 + sw / 2, base + 46), 'WIDTH: 3.372 M · HEIGHT: 1.467 M', font=f_dim, fill=(222, 180, 90, 240), anchor='mt')
        dl.text((fx, base + 46), 'PERSON ≈ 1.7 M', font=f_dim, fill=(255, 255, 255, 235), anchor='mt')
        dl.text((fx, base + 90), 'FOR SCALE', font=f_dim, fill=(255, 255, 255, 235), anchor='mt')
        R.put(fr, lab, R.fade(t, 0.6, d + 1)); return fr
    return f
def sc4(vo, d):
    tw, tb = R.at(vo, d, 'Japanese faces'), R.at(vo, d, 'people on balconies'); END = (1800, 300, 1150)
    R.sound('whoosh', 0.1, 1.8); R.sound('chime', tw - 0.4)
    # Starts zooming smoothly from t=0.0s into the watchers' approach frame, arriving gently at tw+0.4s (4.3s duration, no sudden rush)
    WIN_APPROACH = (1380, 700, 780)
    t_arr = tw + 0.4
    K = [(0, UPPER_WIDE_C), (t_arr, WIN_A), (tb - 0.6, WIN_B), (tb + 1.6, END), (d, END)]
    def f(t): return R.spot(go(K, t), SPOT_WINDOWS, R.fade(t, tw - 0.1, tb - 0.3, 0.4))
    return f
def sc9(vo, d):   # Hinge scene at 52s: both Arrivals (left) & Watchers (right) captured in ONE simultaneous vertical frame
    ta, tw_ = R.at(vo, d, 'the people arriving'), R.at(vo, d, 'and the people watching')
    # Gentle 2% push-in across the full 7.9s scene without panning away from either group
    MEETING_END = (1140, 840, 1640)
    K = [(0, MEETING_FRAME), (d, MEETING_END)]
    R.sound('tick', 0.0); R.sound('chime', ta - 0.4); R.sound('chime', tw_ - 0.4)
    def f(t):
        fr = go(K, t)
        L = dict(dim=0.52, pad=40, soft=48)
        R.spot(fr, SPOT_HATS, R.fade(t, ta - 0.4, tw_ - 0.1, 0.35), **L)
        R.spot(fr, SPOT_WINDOWS, R.fade(t, tw_ - 0.1, tw_ + 2.5, 0.45), **L)
        R.put(fr, R.text('THE ARRIVALS', 'title', cy=TOP_CY), R.fade(t, ta - 0.4, tw_ - 0.1, 0.25))
        R.put(fr, R.text('THE WATCHERS', 'title', cy=TOP_CY), R.fade(t, tw_ - 0.1, d + 1, 0.25)); return fr
    return f
def sc5(vo, d):   # 'dressed in Portuguese style': zooms in early from UPPER_WIDE_B, holds HATS for 4.2 s, then crossfades smoothly to 150% glide
    ts, ta = R.at(vo, d, 'Some Japanese dressed'), R.at(vo, d, 'and artists painted')
    t_arr = ts + 0.3; t_xf = d - 2.2   # arrives at HATS at ~2.8 s and holds until 7.0 s (4.2 s hold!) before a 0.5 s crossfade
    K = [(0, UPPER_WIDE_B), (0.6, UPPER_WIDE_B), (t_arr, HATS), (d, HATS)]
    R.sound('tick', 0.0); R.sound('whoosh', 0.6, 1.6)
    def f(t):
        def _close(tt):
            im = go(K, tt); R.spot(im, SPOT_HATS, R.fade(tt, t_arr - 0.1, t_xf, 0.4)); return im
        def _glide(tt):
            return glide_150(tt, d - t_xf, start_x=1300, end_x=1800)
        fr = R.crossfade(_close, _glide, t, t_xf, 0.5)
        R.put(fr, R.text('IT BECAME A FASHION', 'title', cy=TOP_CY), R.fade(t, 0.2, 1.2))
        R.put(fr, R.text('THE STYLE: WIDE HATS, PUFFED TROUSERS', 'title', cy=TOP_CY), R.fade(t, t_arr - 0.1, t_xf))
        R.put(fr, R.text('V&A · SHERMAN E. LEE, 1961', 'credit'), R.fade(t, 0.3, d + 1)); return fr
    return f
def sc6(vo, d):
    t41 = R.at(vo, d, 'From 1641'); c = R.Clip(os.path.join(VID, 'clips', 'VA-04_map-dejima.mp4'))
    tb = R.at(vo, d, 'were barred'); K = [(0, LOWER_WIDE), (0.3, LOWER_WIDE), (2.4, SHIP_LOW), (t41, SHIP_LOW)]
    R.sound('whoosh', 0.3, 1.6); R.sound('sea', 0.6, t41 - 0.6, db=-3); R.sound('tick', t41)
    def f(t):
        if t < t41:
            fr = R.move(SCREEN, K, t); g = R.ease((t - tb) / 1.0)
            # Museum restraint: preserve authentic pigments; apply only a subtle 22 % brightness dim under the 1639 historical card
            if g > 0: fr = ImageEnhance.Brightness(fr).enhance(1 - 0.22 * g)
            fr = R.rgba(fr); R.put(fr, R.text('FROM 1639: PORTUGUESE BARRED', 'title'), R.fade(t, 1.4, t41))
        else:
            fr = R.rgba(c.next()); R.put(fr, R.text('FROM 1641: THE ONLY EUROPEAN TRADERS, THE DUTCH, AT DEJIMA', 'title'), R.fade(t, t41 + 0.2, d + 1))
        return fr
    return f
def sc7(vo, d):
    def f(t):   # Motion budget: calm 150% panoramic glide across the screens (no dead black bars) while reading the 300-year provenance chain
        fr = glide_150(t, d, start_x=1200, end_x=2200)
        R.put(fr, R.text('NAGASAKI COLLECTOR → … → TOKYO → CLEVELAND, 1960', 'title', cy=230), R.fade(t, 0.3, d + 1)); return fr
    return f
def sc8(vo, d):   # Three beats with smooth crossfades; disclosure caption sits cleanly in the top-right credit slot during the 2025 copy beats
    t25, tk, tn = R.at(vo, d, 'In 2025'), R.at(vo, d, 'Kyoto craftsmen'), R.at(vo, d, 'and it went to Nagasaki')
    K_orig = [(0, UPPER_WIDE_A), (tk + 0.5, UPPER_WIDE_B)]
    K_gold = [(0, GOLD_A), (tn - tk + 0.5, GOLD_B)]
    R.sound('tick', 0.0); R.sound('tick', t25); R.sound('whoosh', tk, 1.2); R.sound('tick', tn)
    def f(t):
        def _nagasaki_glide(tt):
            return glide_150(tt, d - tn, start_x=1850, end_x=1450)
        if t < tn:
            fr = R.crossfade(lambda tt: go(K_orig, tt), lambda tt: go(K_gold, tt - tk), t, tk, 0.45)
        else:
            fr = R.crossfade(lambda tt: go(K_gold, tt - tk), _nagasaki_glide, t, tn, 0.45)
        R.put(fr, R.text('ORIGINAL · CLEVELAND', 'title', cy=TOP_CY), R.fade(t, 0.2, t25))
        R.put(fr, R.text('2025: A HIGH-RESOLUTION COPY', 'title', cy=TOP_CY), R.fade(t, t25, tk))
        R.put(fr, R.text('GILDED IN KYOTO', 'title', cy=TOP_CY), R.fade(t, tk + 0.2, tn))
        R.put(fr, R.text('THE COPY → NAGASAKI', 'title', cy=230), R.fade(t, tn + 0.2, d + 1))
        R.put(fr, R.text('Shown here: the c. 1600 original in Cleveland', 'credit'), R.fade(t, t25, d + 1)); return fr
    return f
CARD = ['ARRIVAL OF THE "SOUTHERN BARBARIANS"', 'Japan, c. 1600 · The Cleveland Museum of Art, 1960.193', 'Narration: AI voice']
def card_layer():
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([70, 880, R.W - 70, 1260], fill=(18, 22, 26, 235), outline=R.GOLD + (255,), width=3)
    y = 925
    for i, ln in enumerate(CARD):
        size = 46 if i == 0 else 40; f = ImageFont.truetype(R.BOLD() if i == 0 else R.REG(), size)
        while i == 0 and d.textlength(ln, font=f) > R.W - 200: size -= 2; f = ImageFont.truetype(R.BOLD(), size)
        for part in ([ln] if d.textlength(ln, font=f) <= R.W - 200 else ln.split(' · ', 1)):
            d.text((R.W / 2, y), part, font=f, fill=(R.GOLD if i == 0 else R.WHITE) + (255,), anchor='mt'); y += 64
        y += 24
    return L
def sc11(vo, d):
    CL = card_layer(); t_card = d - 4.0; tw = R.at(vo, d, 'look for the people watching'); tf = R.at(vo, d, 'Those faces in the windows')
    K = [(0, UPPER_WIDE_C), (0.5, UPPER_WIDE_C), (tw + 0.4, WIN_CLOSE), (d, WIN_CLOSE)]
    R.sound('tick', 0.0); R.sound('whoosh', 0.5, 1.5); R.sound('chime', tf - 0.4); R.sound('tick', t_card)
    def f(t):
        def _win(tt):
            im = go(K, tt); R.spot(im, SPOT_WINDOWS, R.fade(tt, tf, t_card, 0.4)); return im
        def _card_bg(tt):
            return glide_150(tt, 4.0, start_x=1500, end_x=1700)
        fr = R.crossfade(_win, _card_bg, t, t_card, 0.5)
        R.put(fr, CL, R.fade(t, t_card + 0.5, d + 1)); return fr
    return f

SEGMENTS = {1: (7, sc1, 'sc1.mp4'), 2: (10, sc2, 'sc2.mp4'), 3: (13, sc3, 'sc3.mp4'),
            10: (9, sc10, 'sc10.mp4'), 4: (11, sc4, 'sc4.mp4'), 9: (8, sc9, 'sc9.mp4'),
            5: (9, sc5, 'sc5.mp4'), 6: (16, sc6, 'sc6.mp4'), 7: (10, sc7, 'sc7.mp4'),
            8: (13, sc8, 'sc8.mp4'), 11: (13, sc11, 'sc11.mp4')}
if __name__ == '__main__':
    R.run(VID, SEGMENTS, sys.argv[1], sys.argv[2:])
