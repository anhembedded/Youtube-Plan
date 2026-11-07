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
GOLD = (1980, 2150, 700)                   # a field of applied gold with no figures, lower screen (review v7: no priests under 'gold') (SC-8: 'finished it with gold')
TOP_CY = 400                              # titles over the whole pair: below the platforms' top bar, above the picture
LEFT_ORIG = (1000, 900, 1500)

WIDE = R.wide(SCREEN)                  # both screens, fitted to the frame width
def wide(t): return R.wide(SCREEN, 0.06 * R.ease(t / 10))   # the same with a slow push-in, 6 % over 10 s
def whole(t): return R.rgba(R.move(SCREEN, [(0, WIDE), (10, wide(10))], t))   # every hold of the whole pair moves a little (review v6, AX-3)
def go(keys, t): return R.rgba(R.move(SCREEN, keys, t))

def sc1(vo, d):
    def f(t):   # the whole pair for the whole question, drifting in 3 %: the viewer searches; the answer (zoom) comes in SC-2 (owner, v5)
        fr = R.rgba(R.move(SCREEN, [(0, WIDE), (d, R.wide(SCREEN, 0.03))], t))
        R.put(fr, R.text("FIND THE 'SOUTHERN BARBARIANS'", 'title', cy=TOP_CY), 1.0)   # on the first frame too (thumbnail)
        R.put(fr, R.text(CREDIT_REAL, 'credit'), R.fade(t, 0.0, 3.0)); return fr
    return f
def sc2(vo, d):
    tp = R.at(vo, d, 'priests in black'); tw = R.at(vo, d, 'Wide brims'); tP = R.at(vo, d, "They're almost"); tm = R.at(vo, d, 'and the priests with them')
    t2 = tp - 0.9                                             # cut back early: the priests are on screen as they are named
    K1 = [(0, R.wide(SCREEN, 0.03)), (0.1, R.wide(SCREEN, 0.03)), (2.4, HATS)]   # "Here they are": the zoom is the answer to SC-1
    K2 = [(0, WIDE), (0.2, WIDE), (2.3, PRIESTS_BOX)]       # the priests are across the street: cut to the whole pair, zoom in
    R.sound('whoosh', 0.15, 1.5); R.sound('chime', tw - 0.4); R.sound('whoosh', t2 + 0.25, 1.4); R.sound('chime', tP - 0.4)
    def f(t):
        fr = go(K1, t) if t < t2 else go(K2, t - t2)
        R.spot(fr, SPOT_HATS, R.fade(t, tw - 0.2, t2, 0.4)); R.spot(fr, SPOT_PRIESTS, R.fade(t, t2 + 2.2, d - 0.6, 0.4))
        R.put(fr, R.text('ALMOST CERTAINLY PORTUGUESE', 'title', cy=R.TITLE_LOW_CY), R.fade(t, tP, tm)); return fr
    return f
def sc3(vo, d):
    K = [(0, WIDE), (0.6, WIDE), (2.8, SHIP_LOW), (4.0, SHIP_LOW), (d, SHIP_MAST)]   # cut to the whole pair, zoom to the ship, tilt up the mast
    R.sound('whoosh', 0.6, 1.8); R.sound('sea', 1.5, d - 1.5)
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
    sw = 680; sh = int(sw * 146.7 / 337.2); x0 = 60; base = 860 + sh // 2   # one screen drawn to its real proportions
    small = TOP.resize((sw, sh), Image.LANCZOS)
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); a = R.ease(t / 0.6)
        fr.paste(small, (x0, base - sh)); dr = ImageDraw.Draw(fr)
        ph = int(sh * 170 / 146.7); fx = x0 + sw + 110; figure(dr, fx, base, ph, R.ease((t - 1.0) / 0.6)); R.mark((fx - 60, base - ph, fx + 60, base), 'scale figure')
        dr.line([(x0, base + 30), (x0 + sw, base + 30)], fill=R.GOLD + (int(255 * a),), width=4)
        R.put(fr, R.text('EACH SCREEN: 3.37 METRES WIDE', 'title'), R.fade(t, 0.3, t300))
        R.put(fr, R.text('300+ FIGURES (CANON)', 'title'), R.fade(t, t300, d + 1))
        lab = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); ImageDraw.Draw(lab).text((fx, base + 60), 'PERSON ≈ 1.7 M\nFOR SCALE', font=ImageFont.truetype(R.REG(), 40), fill=(255, 255, 255, 235), anchor='ma', align='center')
        R.put(fr, lab, R.fade(t, 1.0, d + 1)); return fr
    return f
def sc4(vo, d):
    tw, tb = R.at(vo, d, 'Japanese faces'), R.at(vo, d, 'people on balconies'); END = (1800, 300, 1150)   # wide enough that the window faces stay above the subtitles all the way up
    R.sound('whoosh', 0.8, 1.8); R.sound('chime', tw - 0.4)
    K = [(0, WIDE), (0.8, WIDE), (tw, WIN_A), (tb - 1.0, WIN_B), (tb + 1.4, END)]   # from the whole pair (after the drawing of SC-10); window to balcony is one straight move
    def f(t): return R.spot(go(K, t), SPOT_WINDOWS, R.fade(t, tw + 0.2, tb - 0.4, 0.4))   # no title: the faces are the picture
    return f
def sc9(vo, d):   # the whole pair, then the two sides lit one after the other as they are named (review v6: no split, no cut to close-ups)
    ta, tw_, tx = R.at(vo, d, 'the people arriving'), R.at(vo, d, 'and the people watching'), R.at(vo, d, 'And the watching')
    R.sound('tick', 0.0); R.sound('chime', ta - 0.4); R.sound('chime', tw_ - 0.4)
    def f(t):
        fr = whole(t)
        L = dict(dim=0.5, pad=110, soft=70)   # small details in the whole view: a wide, gentle light (review v7)
        R.spot(fr, SPOT_HATS, R.fade(t, ta - 0.4, tw_ - 0.1, 0.35), **L); R.spot(fr, SPOT_WINDOWS, R.fade(t, tw_ - 0.1, tw_ + 1.8, 0.5), **L)
        R.put(fr, R.text('THE ARRIVALS', 'title', cy=TOP_CY), R.fade(t, ta - 0.4, tw_ - 0.1, 0.25))
        R.put(fr, R.text('THE WATCHERS', 'title', cy=TOP_CY), R.fade(t, tw_ - 0.1, d + 1, 0.25)); return fr
    return f
def sc5(vo, d):   # 'dressed in Portuguese style': the style itself, on the Portuguese of the painting, then back to the screens
    ts, ta = R.at(vo, d, 'Some Japanese dressed'), R.at(vo, d, 'and artists painted')
    K = [(0, WIDE), (ts - 0.4, WIDE), (ts + 1.9, HATS)]
    R.sound('tick', 0.0); R.sound('whoosh', ts - 0.3, 1.8)
    def f(t):
        if t < ta: fr = go(K, t); R.spot(fr, SPOT_HATS, R.fade(t, ts + 1.7, ta, 0.4))
        else: fr = whole(t - ta)
        R.put(fr, R.text('IT BECAME A FASHION', 'title', cy=TOP_CY), R.fade(t, 0.3, ts + 0.5))
        R.put(fr, R.text('THE STYLE: WIDE HATS, PUFFED TROUSERS', 'title', cy=TOP_CY), R.fade(t, ts + 1.7, ta))
        R.put(fr, R.text('V&A · SHERMAN E. LEE, 1961', 'credit'), R.fade(t, 0.3, d + 1)); return fr
    return f
def sc6(vo, d):
    t41 = R.at(vo, d, 'From 1641'); c = R.Clip(os.path.join(VID, 'clips', 'VA-04_map-dejima.mp4'))
    tb = R.at(vo, d, 'were barred'); K = [(0, WIDE), (0.3, WIDE), (2.6, SHIP_LOW)]
    R.sound('whoosh', 0.3, 1.8); R.sound('sea', 0.8, t41 - 0.8, db=-3); R.sound('tick', t41)   # in to the Portuguese ship of SC-3: the visitors who are shut out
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
def sc8(vo, d):   # three full-frame beats on the original (review v6: the empty 'copy' half is gone); no picture of the copy, so it says so
    t25, tk, tn = R.at(vo, d, 'In 2025'), R.at(vo, d, 'Kyoto craftsmen'), R.at(vo, d, 'and it went to Nagasaki')
    K = [(0, WIDE), (2.4, GOLD)]
    R.sound('tick', 0.0); R.sound('tick', t25); R.sound('whoosh', tk + 0.05, 1.8); R.sound('tick', tn)
    def f(t):
        if t < tk: fr = whole(t)
        elif t < tn: fr = go(K, t - tk)
        else: fr = whole(t - tn)
        R.put(fr, R.text('ORIGINAL · CLEVELAND', 'title', cy=TOP_CY), R.fade(t, 0.3, t25))
        R.put(fr, R.text('2025: A HIGH-RESOLUTION COPY', 'title', cy=TOP_CY), R.fade(t, t25, tk))
        R.put(fr, R.text('GILDED IN KYOTO', 'title', cy=1215), R.fade(t, tk + 0.4, tn))   # low: the zoom carries the upper-screen faces up through the top band
        R.put(fr, R.text('THE COPY → NAGASAKI', 'title', cy=TOP_CY), R.fade(t, tn, d + 1))
        R.put(fr, R.text('Shown: the original', 'note', cy=1095), R.fade(t, 0.0, d + 1)); return fr   # the whole scene: every picture here is the original, never the copy
    return f
CARD = ['ARRIVAL OF THE "SOUTHERN BARBARIANS"', 'Japan, c. 1600 · The Cleveland Museum of Art, 1960.193', 'Narration: AI voice']   # three lines a phone can read in 4 s (review v6)
def card_layer():
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rectangle([70, 880, R.W - 70, 1260], fill=(18, 22, 26, 235), outline=R.GOLD + (255,), width=3)
    y = 925
    for i, ln in enumerate(CARD):
        size = 46 if i == 0 else 40; f = ImageFont.truetype(R.BOLD() if i == 0 else R.REG(), size)
        while i == 0 and d.textlength(ln, font=f) > R.W - 200: size -= 2; f = ImageFont.truetype(R.BOLD(), size)
        for part in ([ln] if d.textlength(ln, font=f) <= R.W - 200 else ln.split(' · ', 1)):   # a long line breaks at its first ' · '
            d.text((R.W / 2, y), part, font=f, fill=(R.GOLD if i == 0 else R.WHITE) + (255,), anchor='mt'); y += 64
        y += 24
    return L
def sc11(vo, d):
    CL = card_layer(); t_card = d - 4.0; tw = R.at(vo, d, 'look for the people watching'); tf = R.at(vo, d, 'Those faces in the windows')
    K = [(0, WIDE), (0.6, WIDE), (tw + 1.4, WIN_CLOSE)]   # in to the watchers; the card cuts back to the whole pair
    R.sound('tick', 0.0); R.sound('whoosh', 0.5, 1.6); R.sound('chime', tf - 0.4); R.sound('tick', t_card)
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
