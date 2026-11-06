#!/usr/bin/env python3
"""Sample edit of AMN-8 video 01 (VA-15 to VA-23). A worked example: copy this file
for a new video and change only the images, camera boxes, titles and file names.

Usage (from the repository root):
  FONTS=<folder with Be Vietnam Pro> python3 .agents/skills/produce-video/examples/amn8-01/segments.py <out_dir> [stills N.. | N.. | full]
Camera boxes are (centre x, centre y, crop height) in source pixels of the image.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
from render_lib import *  # noqa: F401,F403
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-duong-planetary-deity-2026'
def img(n): return Image.open(os.path.join(VID, 'images', n)).convert('RGB')
STATUE = img('VA-01_statue-1935.147-print.jpg')
IW, IH = STATUE.size  # camera boxes are measured on the print JPEG
FACE_BOX = (840, 690, 1260, 1120)  # hairline to below the chin, with a margin, print pixels: no text may cover it (review 7)
STATUE.protect = [FACE_BOX]
if os.environ.get('HIRES'):  # optional full-size TIFF of the same CC0 image, for sharper close-ups (not stored: 47 MB)
    Image.MAX_IMAGE_PIXELS = None
    hi = Image.open(os.environ['HIRES']).convert('RGB'); hi.box_scale = hi.size[0] / IW; hi.protect = [FACE_BOX]; STATUE = hi
FIG167 = img('VA-02_parmentier-1918-fig167-dong-duong-I-central-tower.jpg')
FIG2 = img('VA-03_parmentier-1918-fig2-dong-duong-enclosure-walls.jpg')
def clip(n): return R.Clip(os.path.join(VID, 'clips', n))
FULL = (IW / 2, IH / 2, IH); FACE = (1050, 940, 1200); BROW = (1050, 960, 700); TORSO = (1050, 1500, 2600)
DAGGER = (1640, 1860, 820); DAGGER2 = (1640, 1860, 680); RELIEF = (1100, 2820, 900); MOUTH = (1100, 2800, 560)
CREDIT = 'Source: H. Parmentier, 1918'

def sc1(vo, d):
    b = R.marks(vo, d)[2]
    def f(t):
        fr = R.rgba(R.cam(STATUE, *R.path([(0, FULL), (d, FACE)], t)))
        R.put(fr, R.text('WHO IS HE?', 'title', cy=R.TITLE_LOW_CY), R.fade(t, 0.2, b - 0.2)); R.put(fr, R.text('1935: SHIVA', 'title', cy=R.TITLE_LOW_CY), R.fade(t, b, d + 1)); return fr  # face in the upper band
    return f
def sc2(vo, d):
    def f(t):
        if t < 2.0: return R.rgba(R.cam(STATUE, *R.path([(0, TORSO), (2, (1050, 1450, 2400))], t)))
        fr = Image.new('RGBA', (R.W, R.H)); half, close = (1050, 1500, 2500), (1050, 960, 1300); sw = t >= 3.6
        fr.paste(R.cam(STATUE, *(close if sw else half), w=540, h=R.H), (0, 0)); fr.paste(R.cam(STATUE, *(half if sw else close), w=540, h=R.H, ox=540), (540, 0))
        ImageDraw.Draw(fr).rectangle([537, 0, 543, R.H], fill=(255, 255, 255, 230))
        R.put(fr, R.text('1935', 'title', 60, 480, cy=R.TITLE_LOW_CY), R.fade(t, 2.0, d + 1)); R.put(fr, R.text('TODAY', 'title', 600, 1020, cy=R.TITLE_LOW_CY), R.fade(t, 2.0, d + 1)); return fr  # faces in the upper band
    return f
def sc3(vo, d):
    m = R.marks(vo, d); K = [(0, DAGGER), (m[1] + 1.5, DAGGER2), (m[1] + 4, BROW), (m[1] + 6, BROW), (d - 1.5, FULL), (d, FULL)]
    def f(t):
        fr = R.rgba(R.cam(STATUE, *R.path(K, t)))
        R.put(fr, R.text("1935: A GOD'S KNIFE", 'title'), R.fade(t, 0.2, m[1] - 0.1)); R.put(fr, R.text("TODAY: A PROTECTOR'S DAGGER", 'title'), R.fade(t, m[1], m[1] + 2.4))  # off before the pan brings the face into the title band
        R.put(fr, R.text('ONE OF NINE PLANETS', 'title', cy=R.TITLE_LOW_CY), R.fade(t, d - 4, d + 1)); return fr  # full figure: face in the upper band
    return f
def sc4(vo, d):
    m = R.marks(vo, d)
    def f(t):
        fr = R.rgba(R.cam(STATUE, *R.path([(0, (1100, 2760, 1500)), (2.0, RELIEF), (d, MOUTH)], t)))
        R.put(fr, R.text('1935: A FANTASTIC MONSTER', 'title'), R.fade(t, 0.5, m[1] - 0.1)); R.put(fr, R.text('TODAY: FACE OF GLORY', 'title'), R.fade(t, m[1], d + 1)); return fr
    return f
def landscape(im, t, dur, width=1300, top=560):
    """A landscape image on the dark background, panned left to right (editor brief 4a)."""
    fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); h = int(width * im.size[1] / im.size[0])
    fr.paste(im.resize((width, h), Image.LANCZOS), (int(R.lerp(0, R.W - width, R.ease(t / dur))), top)); return fr
def sc5(vo, d):
    m = R.marks(vo, d); a, b = m[1], m[2]; c = clip('VA-06_map-coast.mp4')
    def f(t):
        if t < a:
            fr = R.rgba(R.cam(FIG167, *R.path([(0, (780, 1100, 1450)), (a, (780, 700, 1450))], t)))
            R.put(fr, R.text('ĐỒNG DƯƠNG · 875', 'title'), R.fade(t, 0.2, a)); R.put(fr, R.text(CREDIT, 'credit'), 1)
        elif t < b:
            fr = landscape(FIG2, t - a, b - a); R.put(fr, R.text('EXCAVATED 1901–1902', 'title'), R.fade(t, a, b)); R.put(fr, R.text(CREDIT, 'credit'), 1)
        else:
            fr = R.rgba(c.next()); R.put(fr, R.text('TODAY: FOUNDATIONS, ONE WALL', 'title'), R.fade(t, b + 0.3, d + 1))
        return fr
    return f
def sc6(vo, d):
    c = clip('VA-08_paris-cleveland.mp4')
    def f(t):
        fr = R.rgba(c.next()); R.put(fr, R.text('1935: PAUL MALLON, PARIS → CLEVELAND', 'title'), R.fade(t, 0.3, d + 1)); return fr
    return f
def quote_layer(quote, who):
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); d = ImageDraw.Draw(L); SH = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); ds = ImageDraw.Draw(SH)
    f = ImageFont.truetype(R.BOLD(), 76); lines = R._wrap(quote, f, R.SAFE_R - R.SAFE_L, d); lh = 92; top = 560; boxes = []
    for i, ln in enumerate(lines):
        R._line(d, ds, (R.W / 2, top + i * lh), ln, f, R.WHITE, 2); tw = d.textlength(ln, font=f); boxes.append((R.W / 2 - tw / 2, R.W / 2 + tw / 2, top + i * lh + 44))
    d.text((R.W / 2, top + len(lines) * lh + 30), who, font=ImageFont.truetype(R.REG(), 42), fill=R.GOLD + (255,), anchor='mt')
    SH = SH.filter(ImageFilter.GaussianBlur(6)); SH.alpha_composite(L); return SH, boxes
def sc7(vo, d):
    m = R.marks(vo, d); b, c3 = m[2], m[3]; c = clip('VA-07_map-dong-duong.mp4')
    BGBOX = (1100, 2300, 1900)  # lap and pedestal, no face: the quote never sits on the deity's face (review 7)
    bg = R.cam(STATUE, *BGBOX).filter(ImageFilter.GaussianBlur(14)); bg = Image.blend(bg, Image.new('RGB', (R.W, R.H), R.BG), 0.55).convert('RGBA')
    Q, boxes = quote_layer('"AN UNCULTIVATED AND SLIGHTLY BARBAROUS MIND"', 'HOWARD HOLLIS, 1935')
    def f(t):
        if t < c3:
            R.protect(STATUE, *BGBOX); fr = bg.copy(); R.put(fr, Q, R.fade(t, 0.3, c3))
            if t >= b:  # strike-through, line by line, 1.5 s
                u = R.ease((t - b) / 1.5); dr = ImageDraw.Draw(fr); n = len(boxes)
                for i, (x0, x1, y) in enumerate(boxes):
                    v = max(0, min(1, u * n - i))
                    if v > 0: dr.line([(x0, y), (x0 + (x1 - x0) * v, y)], fill=R.GOLD + (255,), width=8); R.mark((x0, y - 4, x0 + (x1 - x0) * v, y + 4), 'strike-through')
        else:
            fr = R.rgba(c.next()); R.put(fr, R.text('A CHAM CLAN TODAY', 'title'), R.fade(t, c3 + 0.3, d + 1))
        return fr
    return f
def sc8(vo, d):
    # card appears with "What a museum writes"; grey bars write themselves like the lines of a museum label
    # until "When you read one"; they fade just before "who wrote it" and the two questions appear (no new words on screen)
    t_card, t_q = R.at(vo, d, 'What a museum writes'), R.at(vo, d, 'When you read one')
    tw, tn = R.at(vo, d, 'who wrote it'), R.at(vo, d, 'and when')
    bars = [0.92, 0.78, 0.86, 0.60, 0.82, 0.70, 0.45]
    def f(t):
        fr = R.rgba(R.cam(STATUE, *R.path([(0, (1500, 1500, 2700)), (d, (1500, 1400, 2500))], t))); dr = ImageDraw.Draw(fr)
        x0, y0, x1, y1 = 480, 560, 960, 980; a = R.ease((t - t_card) / 0.6)
        if a > 0:
            card = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dc = ImageDraw.Draw(card)
            dc.rectangle([x0 + 6, y0 + 8, x1 + 6, y1 + 8], fill=(0, 0, 0, int(110 * a))); dc.rectangle([x0, y0, x1, y1], fill=R.CARD + (int(245 * a),), outline=R.CARD_LINE + (int(255 * a),), width=4)
            fade_bars = 1 - R.ease((t - (tw - 0.4)) / 0.4); per = (t_q - t_card - 0.6) / len(bars)
            for k, wfrac in enumerate(bars):
                u = R.ease((t - t_card - 0.6 - k * per) / per)
                if u <= 0 or fade_bars <= 0: continue
                y = y0 + 60 + k * 50; xe = x0 + 40 + (x1 - x0 - 80) * wfrac * u
                dc.rounded_rectangle([x0 + 40, y, xe, y + 18], radius=9, fill=(150, 140, 125, int(200 * a * fade_bars)))
            fr.alpha_composite(card); R.mark((x0, y0, x1 + 6, y1 + 8), 'label card')
        fb = ImageFont.truetype(R.BOLD(), 50)
        for s_, t0, y in (('WHO WROTE IT?', tw, 700), ('WHEN?', tn, 820)):
            v = R.ease((t - t0) / 0.4)
            if v > 0: dr.text(((x0 + x1) / 2, y), s_, font=fb, fill=R.INK + (int(255 * v),), anchor='mm')
        return fr
    return f
def sc9(vo, d):
    def f(t):
        fr = R.rgba(R.cam(STATUE, *R.path([(0, FACE), (d, FULL)], t))); dr = ImageDraw.Draw(fr)
        for i in range(9):
            v = R.ease((t - 2.0 - i * 0.12) / 0.3)
            if v <= 0: continue
            x, y = 220 + i * 80, R.TITLE_LOW_CY - 115; R.mark((x - 26, y - 26, x + 26, y + 26), 'dot')
            if i == 4:
                dr.ellipse([x - 26, y - 26, x + 26, y + 26], outline=R.GOLD + (int(255 * v),), width=5)
                dr.text((x, y), '?', font=ImageFont.truetype(R.BOLD(), 40), fill=R.GOLD + (int(255 * v),), anchor='mm')
            else:
                dr.ellipse([x - 12, y - 12, x + 12, y + 12], fill=R.GOLD + (int(255 * v),))
        R.put(fr, R.text('WHICH PLANET?', 'title', cy=R.TITLE_LOW_CY), R.fade(t, 2.0, d + 1)); return fr  # below the face: the statue's head sits at the title height here
    return f

SEGMENTS = {1: (10, sc1, 'VA-18_sample-sc1.mp4'), 2: (5, sc2, 'VA-15_sample-sc2.mp4'), 3: (15, sc3, 'VA-16_sample-sc3.mp4'),
            4: (14, sc4, 'VA-17_sample-sc4.mp4'), 5: (20, sc5, 'VA-19_sample-sc5.mp4'), 6: (6, sc6, 'VA-20_sample-sc6.mp4'),
            7: (18, sc7, 'VA-21_sample-sc7.mp4'), 8: (16, sc8, 'VA-22_sample-sc8.mp4'), 9: (5, sc9, 'VA-23_sample-sc9.mp4')}
if __name__ == '__main__':
    R.run(VID, SEGMENTS, sys.argv[1], sys.argv[2:])
