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
SCREEN.orient_from_wide = True         # AX-12 object-type rule: panoramic painting with 300+ small figures must zoom from wide
TOP = PRINT.crop((0, 0, IW, 1520))     # upper screen (procession, watchers)
CREDIT_REAL = 'Real museum photograph · The Cleveland Museum of Art'

# camera boxes (print pixels)
HATS = (870, 960, 760); HATS_LOW = (870, 1106, 760)   # heads high in the lower half, clear of the subtitles
PRIESTS_BOX = (2490, 720, 760)
SHIP_LOW, SHIP_MAST = (900, 2350, 1500), (900, 1900, 1500)
WIN_A, WIN_B, BALCONY = (1330, 700, 620), (1490, 700, 620), (1800, 260, 800)
WIN_CLOSE = (1420, 700, 560)
# spotlights (R.spot): the detail the voice names stays lit, the rest of the picture dims (owner, v4 review)
SPOT_HATS = (650, 860, 1100, 1160)        # wide brims and puffed-out trousers of the procession
SPOT_PRIESTS = (2300, 570, 2570, 880)     # black-robed priests on the porch
SPOT_WINDOWS = (1250, 630, 1720, 770)     # Japanese faces at the two windows
LEFT_ORIG = (1000, 900, 1500)

WIDE = R.wide(SCREEN)                  # both screens, fitted to the frame width
def wide(t): return R.wide(SCREEN, 0.04 * R.ease(t / 12))   # the same with a slow 4 % push-in
def whole(t): return R.rgba(R.move(SCREEN, [(0, WIDE), (12, wide(12))], t))
def go(keys, t): return R.rgba(R.move(SCREEN, keys, t))

def sc1(vo, d):
    def f(t):   # the whole pair, still, for the whole question: the viewer searches; the answer (zoom) comes in SC-2 (owner, v5)
        fr = R.rgba(R.move(SCREEN, [(0, WIDE)], t))
        R.put(fr, R.text("FIND THE 'SOUTHERN BARBARIANS'", 'title', cy=140), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(CREDIT_REAL, 'credit'), R.fade(t, 0.0, 3.0)); return fr
    return f
def sc2(vo, d):
    m = R.marks(vo, d); tp = R.at(vo, d, 'priests in black'); tw = R.at(vo, d, 'Wide brims')
    K1 = [(0, WIDE), (0.2, WIDE), (2.0, HATS)]               # "Here they are": the zoom is the answer to SC-1
    K2 = [(0, WIDE), (0.5, WIDE), (2.3, PRIESTS_BOX)]       # the priests are across the street: cut to the whole pair, zoom in
    R.sound('whoosh', 0.1, 2.0); R.sound('chime', tw); R.sound('whoosh', tp + 0.4, 2.0); R.sound('chime', tp + 2.3)
    def f(t):
        fr = go(K1, t) if t < tp else go(K2, t - tp)
        R.spot(fr, SPOT_HATS, R.fade(t, tw, tp, 0.4)); R.spot(fr, SPOT_PRIESTS, R.fade(t, tp + 2.3, d - 0.6, 0.4))
        R.put(fr, R.text('PORTUGUESE', 'title', cy=R.TITLE_LOW_CY), R.fade(t, m[2], d + 1)); return fr
    return f
def sc3(vo, d):
    K = [(0, WIDE), (0.6, WIDE), (2.8, SHIP_LOW), (4.0, SHIP_LOW), (d, SHIP_MAST)]   # cut to the whole pair, zoom to the ship, tilt up the mast
    R.sound('whoosh', 0.5, 2.4); R.sound('sea', 1.5, d - 1.5)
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
    sw = 760; sh = int(sw * 146.7 / 337.2); x0 = 50; base = 860 + sh // 2   # one screen drawn to its real proportions
    small = TOP.resize((sw, sh), Image.LANCZOS)
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); a = R.ease(t / 0.6)
        fr.paste(small, (x0, base - sh)); dr = ImageDraw.Draw(fr)
        ph = int(sh * 170 / 146.7); figure(dr, x0 + sw + 120, base, ph, R.ease((t - 1.0) / 0.6)); R.mark((x0 + sw + 60, base - ph, x0 + sw + 180, base), 'scale figure')
        dr.line([(x0, base + 30), (x0 + sw, base + 30)], fill=R.GOLD + (int(255 * a),), width=4)
        R.put(fr, R.text('EACH SCREEN: 3.37 METRES WIDE', 'title'), R.fade(t, 0.3, t300))
        R.put(fr, R.text('300+ FIGURES (CANON)', 'title'), R.fade(t, t300, d + 1))
        lab = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); ImageDraw.Draw(lab).text((x0 + sw + 120, base + 60), 'FIGURE ≈ 1.7 M,\nFOR SCALE', font=ImageFont.truetype(R.REG(), 36), fill=(255, 255, 255, 230), anchor='ma', align='center')
        R.put(fr, lab, R.fade(t, 1.0, d + 1)); return fr
    return f
def sc4(vo, d):
    tw, tb = R.at(vo, d, 'Japanese faces'), R.at(vo, d, 'people on balconies'); END = (1800, 300, 1150)   # wide enough that the window faces stay above the subtitles all the way up
    R.sound('whoosh', 0.7, tw - 0.6); R.sound('chime', tw + 0.2)
    K = [(0, WIDE), (0.8, WIDE), (tw, WIN_A), (tb - 1.0, WIN_B), (tb + 1.4, END)]   # from the whole pair (after the drawing of SC-10); window to balcony is one straight move
    def f(t): return R.spot(go(K, t), SPOT_WINDOWS, R.fade(t, tw + 0.2, tb - 0.4, 0.4))   # no title: the faces are the picture
    return f
def sc9(vo, d):
    half = R.H // 2
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,))
        fr.paste(R.move(SCREEN, [(0, (1420, 760, 1100)), (2.0, WIN_CLOSE)], t, w=R.W, h=half), (0, 0))   # each half zooms gently in from a wider view of its part
        fr.paste(R.move(SCREEN, [(0, (870, 1106, 1000)), (2.0, HATS_LOW)], t, w=R.W, h=half, oy=half), (0, half))
        ImageDraw.Draw(fr).rectangle([0, half - 3, R.W, half + 3], fill=(255, 255, 255, 230))
        R.put(fr, R.text('THE WATCHERS', 'title', cy=110), R.fade(t, 1.4, d + 1))
        R.put(fr, R.text('THE ARRIVALS', 'title', cy=half + 50), R.fade(t, 1.4, d + 1)); return fr
    return f
def sc5(vo, d):
    def f(t):
        fr = whole(t); R.put(fr, R.text('IT BECAME A FASHION', 'title', cy=140), R.fade(t, 0.3, d + 1))   # above the credit line at y 250
        R.put(fr, R.text('V&A · SHERMAN E. LEE, 1961', 'credit'), R.fade(t, 0.3, d + 1)); return fr
    return f
def sc6(vo, d):
    t41 = R.at(vo, d, 'From 1641'); c = R.Clip(os.path.join(VID, 'clips', 'VA-04_map-dejima.mp4'))
    tb = R.at(vo, d, 'were barred'); K = [(0, WIDE), (0.3, WIDE), (2.6, SHIP_LOW)]
    R.sound('whoosh', 0.2, 2.5); R.sound('sea', 0.8, t41 - 0.8, db=-3)   # in to the Portuguese ship of SC-3: the visitors who are shut out
    def f(t):
        if t < t41:
            fr = R.move(SCREEN, K, t); g = R.ease((t - tb) / 1.2)   # the colour drains as the ban is read (owner v3: a blurred backdrop left the frame empty for 6 s)
            if g > 0: fr = ImageEnhance.Brightness(ImageEnhance.Color(fr).enhance(1 - 0.85 * g)).enhance(1 - 0.3 * g)
            fr = R.rgba(fr); R.put(fr, R.text('FROM 1639: PORTUGUESE BARRED', 'title'), R.fade(t, 1.6, t41))   # after the faces have left the title band; the year is read at 2.1 s
        else:
            fr = R.rgba(c.next()); R.put(fr, R.text('FROM 1641: THE ONLY EUROPEAN TRADERS, THE DUTCH, AT DEJIMA', 'title'), R.fade(t, t41 + 0.2, d + 1))
        return fr
    return f
def sc7(vo, d):
    def f(t):   # 'these screens': the pair as one object, after the map; no third zoom to a ship (SC-3, SC-6)
        fr = whole(t)
        R.put(fr, R.text('NAGASAKI COLLECTOR → … → TOKYO → CLEVELAND, 1960', 'title', cy=230), R.fade(t, 0.3, d + 1)); return fr   # above the pair
    return f
def sc8(vo, d):
    t_copy = R.at(vo, d, 'In 2025'); half = R.W // 2
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,))
        fr.paste(R.move(SCREEN, [(0, (IW / 2, IH / 2, IH)), (2.0, LEFT_ORIG)], t, w=half, h=R.H), (0, 0)); dr = ImageDraw.Draw(fr)   # from the full height of the pair
        a = R.ease((t - t_copy) / 0.6)
        if a > 0:
            dr.rectangle([half + 60, 520, R.W - 60, 1200], outline=R.GOLD + (int(255 * a),), width=6); R.mark((half + 54, 514, R.W - 54, 1206), 'copy frame')
        dr.rectangle([half - 3, 0, half + 3, R.H], fill=(255, 255, 255, 230))
        R.put(fr, R.text('ORIGINAL · CLEVELAND', 'title', 40, half - 20, cy=R.TITLE_CY), R.fade(t, 2.0, d + 1))   # after the zoom-in: on the way the faces cross the title band
        R.put(fr, R.text('COPY · NAGASAKI · 2025', 'title', half + 20, R.W - 40, cy=R.TITLE_CY), R.fade(t, t_copy, d + 1))   # the long word overflowed the half frame
        lab = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); ImageDraw.Draw(lab).text(((half + R.W) / 2, 860), 'HIGH-RESOLUTION\nCOPY', font=ImageFont.truetype(R.REG(), 36), fill=R.GOLD + (255,), anchor='mm', align='center')
        R.put(fr, lab, R.fade(t, t_copy + 0.3, d + 1)); return fr
    return f
CARD = ['ARRIVAL OF THE "SOUTHERN BARBARIANS"', 'Japan, c. 1600 · pair of six-panel folding screens', 'Ink, colour and gold on paper · each 146.7 × 337.2 cm', 'The Cleveland Museum of Art · 1960.193', 'Narration: AI voice']
def card_layer():
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([90, 1080, R.W - 90, 1560], fill=(18, 22, 26, 225), outline=R.GOLD + (255,), width=3)
    y = 1130
    for i, ln in enumerate(CARD):
        f = ImageFont.truetype(R.BOLD() if i == 0 else R.REG(), 40 if i == 0 else 32)
        d.text((R.W / 2, y), ln, font=f, fill=(R.GOLD if i == 0 else R.WHITE) + (255,), anchor='mt'); y += 70 if i == 0 else 56
    return L
def sc11(vo, d):
    CL = card_layer(); t_card = d - 3.0; tw = R.at(vo, d, 'look for the people watching'); tf = R.at(vo, d, 'Those faces in the windows')
    K = [(0, WIDE), (0.6, WIDE), (tw + 1.4, WIN_CLOSE)]   # in to the watchers; the card cuts back to the whole pair
    R.sound('whoosh', 0.5, tw + 1.0); R.sound('chime', tf)
    def f(t):
        fr = go(K, t) if t < t_card else whole(t - t_card)
        R.spot(fr, SPOT_WINDOWS, R.fade(t, tf, t_card, 0.4))
        R.put(fr, CL, R.fade(t, t_card, d + 1)); return fr
    return f

SEGMENTS = {1: (7, sc1, 'sc1.mp4'), 2: (10, sc2, 'sc2.mp4'), 3: (13, sc3, 'sc3.mp4'),
            10: (9, sc10, 'sc10.mp4'), 4: (11, sc4, 'sc4.mp4'), 9: (8, sc9, 'sc9.mp4'),
            5: (9, sc5, 'sc5.mp4'), 6: (16, sc6, 'sc6.mp4'), 7: (10, sc7, 'sc7.mp4'),
            8: (13, sc8, 'sc8.mp4'), 11: (13, sc11, 'sc11.mp4')}
if __name__ == '__main__':
    R.run(VID, SEGMENTS, sys.argv[1], sys.argv[2:])
