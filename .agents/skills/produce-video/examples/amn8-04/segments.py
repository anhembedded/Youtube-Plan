#!/usr/bin/env python3
"""Edit of AMN-8 video 04, Hokusai "South Wind, Clear Sky" (Red Fuji), Cleveland 1930.189.
Fourth worked example: one landscape woodblock print (3:2) in a vertical frame, two context photos of real
Edo-period print blocks (D-047), a drawn scale graphic and an end card.

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> python3 .agents/skills/produce-video/examples/amn8-04/segments.py <out_dir> \
    [check | stills N.. | N.. | full] [srt=<srt> voice=<mp3> final=<name.mp4> tail=4]
Camera boxes are (focal x, focal y, crop height) in pixels of the 3400 x 2329 print JPEG.
Orientation (owner, video 02 reviews): a close-up is reached by a zoom in from a medium view, never by a cut, and
the camera never zooms back out to the whole: the wide view is a cut (an establishing frame) or a cross-dissolve.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/hokusai-red-fuji-2026'
PRINT = Image.open(os.path.join(VID, 'images', 'VA-01_red-fuji-print.jpg')).convert('RGB')
BLOCK_A = Image.open(os.path.join(VID, 'images', 'VA-07_print-block-1917.835.jpg')).convert('RGB')
BLOCK_B = Image.open(os.path.join(VID, 'images', 'VA-08_print-block-1917.836.jpg')).convert('RGB')
IW, IH = PRINT.size
PRINT.orient_from_wide = True          # AX-12: close-ups (< 22 % of the width) must be reached by a move or a cross-dissolve
CREDIT_REAL = 'Real museum photograph · The Cleveland Museum of Art'
NOTE_BLOCK = ('PRINT BLOCK · JAPAN, 1700s', 'NOT THE RED FUJI BLOCK')   # D-047: a context picture is labelled, never taken for the object

TITLE_Y = 380                          # two-line titles stay clear of the top-right credit line (y 195) and of the print
WIDE = R.wide(PRINT)
def wide(push): return R.wide(PRINT, push)
M1 = (2450, 1000, 2400)                # medium view of the mountain (40 % of the print width), no empty band under the print
G1 = (2500, 1350, 1300)                # grain of the red body, about 1.5x enlargement of the print JPEG
G2A, G2B = (2250, 1550, 1400), (2250, 1550, 1200)    # grain with the oval knots, inside the red body (about 1.6x enlargement at the end)
SNOW, SLOPE = (2450, 900, 2200), (2450, 1550, 2200)  # pan from the snow streaks down the red slope
SPOT_RED = (1650, 950, 3300, 2000)     # the red slope (R.spot, print pixels)
BLK_WIDE = R.wide(BLOCK_B); BLK_WIDE_A = R.wide(BLOCK_A)

def go(img, keys, t): return R.rgba(R.move(img, keys, t))

def sc1(vo, d):
    K = [(0, M1), (2.6, G1), (d, G1)]       # grain in view by 2.6 s, then held (>= 2.5 s)
    R.sound('whoosh', 0.2, 1.8)
    def f(t):
        fr = go(PRINT, K, t)
        R.put(fr, R.text('LOOK AT THE RED', 'title', cy=R.TITLE_LOW_CY), R.fade(t, 0.15, d + 1))   # low band: the summit sits in the upper band at the start
        R.put(fr, R.text(CREDIT_REAL, 'credit'), R.fade(t, 0.0, 3.0)); return fr
    return f

def sc2(vo, d):
    t_dye = R.at(vo, d, 'along with the red dye')
    K = [(0, WIDE), (d, wide(0.04))]
    R.sound('whoosh', 0.1, 1.4); R.sound('chime', max(0.5, t_dye - 0.4))
    def f(t):
        fr = go(PRINT, K, t); R.spot(fr, SPOT_RED, R.fade(t, t_dye - 0.2, d - 0.3, 0.4))
        R.put(fr, R.text('RED FUJI · HOKUSAI', 'title', cy=TITLE_Y), R.fade(t, 0.2, d + 1)); return fr
    return f

def sc3(vo, d):
    tc, tp = R.at(vo, d, 'A carver'), R.at(vo, d, 'A printer')
    Kp = [(0, WIDE), (d, wide(0.04))]; Kb = [(0, BLK_WIDE), (d, R.wide(BLOCK_B, 0.05))]
    pr = lambda tt: go(PRINT, Kp, tt); bl = lambda tt: go(BLOCK_B, Kb, tt)
    R.sound('tick', 0.3); R.sound('tick', tc - 0.1); R.sound('tick', tp - 0.1)
    def f(t):
        fr = R.crossfade(lambda tt: R.crossfade(pr, bl, tt, tc - 0.2, 0.45), pr, t, tp - 0.2, 0.45)
        R.put(fr, R.text('ARTIST', 'title', cy=TITLE_Y), R.fade(t, 0.2, tc))
        R.put(fr, R.text('ARTIST → CARVER', 'title', cy=TITLE_Y), R.fade(t, tc, tp))
        R.put(fr, R.text('ARTIST → CARVER → PRINTER', 'title', cy=TITLE_Y), R.fade(t, tp, d + 1))
        nb = R.fade(t, tc + 0.1, tp - 0.1)
        R.put(fr, R.text(NOTE_BLOCK[0], 'note', cy=1215, size=40), nb); R.put(fr, R.text(NOTE_BLOCK[1], 'note', cy=1268, size=40), nb); return fr
    return f

def sc4(vo, d):
    tv, tl = R.at(vo, d, 'says the Victoria'), R.at(vo, d, 'And the Library')
    Kb = [(0, BLK_WIDE_A), (tl, R.wide(BLOCK_A, 0.05))]; Km = [(tl - 0.2, G2A), (d, G2B)]
    bl = lambda tt: go(BLOCK_A, Kb, tt); mc = lambda tt: go(PRINT, Km, tt)
    R.sound('tick', 0.2); R.sound('whoosh', tl - 0.2, 1.4)
    def f(t):
        fr = R.crossfade(bl, mc, t, tl - 0.2, 0.45)
        R.put(fr, R.text('CHERRY WOOD', 'title', cy=TITLE_Y), R.fade(t, 0.2, tl - 0.1))
        R.put(fr, R.text('GRAIN: OFTEN PART OF THE DESIGN', 'title', cy=TITLE_Y), R.fade(t, tl + 0.2, d + 1))
        R.put(fr, R.text('V&A', 'credit'), R.fade(t, tv - 0.1, tl - 0.3))
        R.put(fr, R.text('Library of Congress', 'credit'), R.fade(t, tl + 0.4, d + 1))
        nb = R.fade(t, 0.3, tl - 0.3)
        R.put(fr, R.text(NOTE_BLOCK[0], 'note', cy=1215, size=40), nb); R.put(fr, R.text(NOTE_BLOCK[1], 'note', cy=1268, size=40), nb); return fr
    return f

def sc5(vo, d):
    """The whole print drawn to scale: width 37.5 cm, height 25.6 cm (SRC-291), both shown (AX-12)."""
    t_h = R.at(vo, d, 'You could hold')
    sw = 780; sh = int(sw * 25.6 / 37.5); x0 = 150; top = 560; base = top + sh
    small = PRINT.resize((sw, sh), Image.LANCZOS)
    R.sound('tick', 0.3); R.sound('tick', 1.6)
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); a = R.ease(t / 0.6)
        fr.paste(small, (x0, top)); dr = ImageDraw.Draw(fr); col = R.GOLD + (int(255 * a),)
        dr.line([(x0, base + 30), (x0 + sw, base + 30)], fill=col, width=4)
        dr.line([(x0, base + 22), (x0, base + 38)], fill=col, width=4); dr.line([(x0 + sw, base + 22), (x0 + sw, base + 38)], fill=col, width=4)
        dr.line([(x0 - 30, top), (x0 - 30, base)], fill=col, width=4)
        dr.line([(x0 - 38, top), (x0 - 22, top)], fill=col, width=4); dr.line([(x0 - 38, base), (x0 - 22, base)], fill=col, width=4)
        lab = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lab); f_dim = ImageFont.truetype(R.BOLD(), 38)
        dl.text((x0 + sw / 2, base + 52), '37.5 CM', font=f_dim, fill=(222, 180, 90, 245), anchor='mt')
        rot = Image.new('RGBA', (300, 60), (0, 0, 0, 0)); ImageDraw.Draw(rot).text((150, 30), '25.6 CM', font=f_dim, fill=(222, 180, 90, 245), anchor='mm')
        rot = rot.rotate(90, expand=True); lab.alpha_composite(rot, (x0 - 100, int(top + sh / 2 - rot.height / 2)))
        R.put(fr, lab, R.fade(t, 0.5, d + 1))
        k = 1 + 0.04 * R.ease(t / d)       # a slow 4 % push on the drawing, so the card is never a dead picture (RE-6)
        fr = fr.resize((int(R.W * k), int(R.H * k)), Image.LANCZOS); l, tp = (fr.width - R.W) // 2, (fr.height - R.H) // 2 + 60
        fr = fr.crop((l, tp, l + R.W, tp + R.H))
        R.put(fr, R.text('THE WHOLE PRINT', 'title', cy=TITLE_Y), R.fade(t, 0.2, d + 1)); return fr
    return f

def sc6(vo, d):
    t_hue = R.at(vo, d, 'takes on a reddish')
    K = [(0, SNOW), (d - 1.0, SLOPE), (d, SLOPE)]
    R.sound('chime', max(0.5, t_hue - 0.4))
    def f(t):
        fr = go(PRINT, K, t); R.spot(fr, SPOT_RED, R.fade(t, t_hue - 0.2, d - 0.3, 0.4))
        R.put(fr, R.text("WHY 'RED'?", 'title'), R.fade(t, 0.2, d + 1)); return fr
    return f

def sc7(vo, d):
    t_fp = R.at(vo, d, 'A woodblock print can carry')
    K1 = [(0, M1), (3.0, G1), (t_fp, G1)]; K2 = [(t_fp - 0.4, WIDE), (d, wide(0.03))]
    R.sound('whoosh', 0.2, 1.8); R.sound('chime', t_fp - 0.5)
    def f(t):
        fr = R.crossfade(lambda tt: go(PRINT, K1, tt), lambda tt: go(PRINT, K2, tt), t, t_fp - 0.3, 0.6)
        R.put(fr, R.text('THE WOOD LEFT ITS MARK', 'title', cy=TITLE_Y), R.fade(t, 0.2, d + 1)); return fr
    return f

def _end_card():
    """CH-9 / D-033: the real object card, the photo sources and the AI voice, said apart; text at least 40 px."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([70, 560, 1010, 1290], radius=20, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    rows = [('SOUTH WIND, CLEAR SKY', R.BOLD(), 52, R.GOLD), ('(RED FUJI)', R.BOLD(), 44, R.GOLD),
            ('Hokusai · Japan, early 1830s', R.BOLD(), 40, R.WHITE), ('Colour woodblock · 25.6 × 37.5 cm', R.REG(), 40, R.CARD),
            ('The Cleveland Museum of Art, 1930.189', R.REG(), 40, R.CARD), None,
            ('Photos: Cleveland, CC0 (print and', R.BOLD(), 40, R.WHITE), ('two Edo print blocks)', R.BOLD(), 40, R.WHITE),
            ('Script & fact-check: Objects of Asia team', R.REG(), 40, R.GOLD),
            ('Narration: AI voice', R.REG(), 40, R.CARD)]
    y = 610
    for r in rows:
        if r is None: dr.line([(150, y + 10), (930, y + 10)], fill=R.CARD_LINE + (180,), width=2); y += 36; continue
        txt, fn, size, col = r; dr.text((540, y), txt, font=ImageFont.truetype(fn, size), fill=col + (255,), anchor='mt'); y += size + 24
    return L
END_CARD = _end_card()

def sc8(vo, d):
    t_card = d - 4.0; t_sp = R.at(vo, d, 'Spot some grain')
    K = [(0, WIDE), (d, wide(0.03))]
    R.sound('linger', max(0.5, t_card - 0.1), 3.9)
    def f(t):
        return R.crossfade(lambda tt: go(PRINT, K, tt), lambda tt: END_CARD.copy(), t, t_card - 0.3, 0.5)
    return f

SEGMENTS = {1: (7, sc1, 'sc1.mp4'), 2: (11, sc2, 'sc2.mp4'), 3: (11, sc3, 'sc3.mp4'), 4: (14, sc4, 'sc4.mp4'),
            5: (11, sc5, 'sc5.mp4'), 6: (11, sc6, 'sc6.mp4'), 7: (15, sc7, 'sc7.mp4'), 8: (14, sc8, 'sc8.mp4')}
if __name__ == '__main__':
    R.run(VID, SEGMENTS, sys.argv[1], sys.argv[2:])
