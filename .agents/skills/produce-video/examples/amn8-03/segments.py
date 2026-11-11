#!/usr/bin/env python3
"""Edit script of AMN-8 video 03 — Covered Jar (Vietnam, 1500s-1600s, CMA 1998.285).

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> python .agents/skills/produce-video/examples/amn8-03/segments.py <out_dir> [check | stills N.. | srt=... voice=... final=<name.mp4> tail=4]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
from render_lib import *  # noqa: F401,F403
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/vietnam-covered-jar-2026'
PY = 1600
PB_WIDE = 2900  # generous bottom tabletop gradient so rect_of() never clamps top down near subtitles

def pad_studio(im, pt=PY, pb=PY):
    """Extend top and bottom edge gradients smoothly without vertical streaks (IM-4)."""
    w, h = im.size
    eh = min(40, max(8, h // 40))
    def _smooth_ext(crop_box, out_h, to_bottom):
        # Average edge vertically to 1 px, smooth horizontally to 24 px -> zero vertical streaks on rods/tables
        row = im.crop(crop_box).resize((24, 1), Image.BICUBIC).resize((w, 1), Image.BICUBIC)
        ext = row.resize((w, out_h), Image.BILINEAR)
        return ext
    canvas = Image.new('RGB', (w, h + pt + pb))
    top_ext = _smooth_ext((0, 0, w, eh), pt, False)
    bot_ext = _smooth_ext((0, h - eh, w, h), pb, True)
    canvas.paste(top_ext, (0, 0))
    canvas.paste(im, (0, pt))
    canvas.paste(bot_ext, (0, pt + h))
    # Feather 64 px along the top/bottom seams so no horizontal seam line appears
    feather = 64
    if pt > 0:
        for dy in range(feather):
            a = dy / float(feather)
            strip_im = im.crop((0, dy, w, dy + 1))
            strip_bg = top_ext.crop((0, max(0, pt - feather + dy), w, max(0, pt - feather + dy) + 1))
            canvas.paste(Image.blend(strip_bg, strip_im, a), (0, pt + dy))
    if pb > 0:
        for dy in range(feather):
            a = 1.0 - (dy + 1) / float(feather)
            strip_im = im.crop((0, h - feather + dy, w, h - feather + dy + 1))
            strip_bg = bot_ext.crop((0, min(pb - 1, dy), w, min(pb - 1, dy) + 1))
            canvas.paste(Image.blend(strip_bg, strip_im, a), (0, pt + h - feather + dy))
    return canvas

def img(n, pt=PY, pb=PY):
    im = Image.open(os.path.join(VID, 'images', n)).convert('RGB')
    return pad_studio(im, pt=pt, pb=pb) if (pt or pb) else im

JAR1 = img('VA-01_covered-jar-1998.285-print.jpg', pt=PY, pb=PB_WIDE)   # 3400 x 7239
JAR4 = img('VA-04_jar-body-1998.285.a-print.jpg', pt=PY, pb=PB_WIDE)    # 3400 x 7255
JAR5 = img('VA-05_jar-lid-1998.285.b-print.jpg', pt=PY, pb=PB_WIDE)     # 3400 x 6901
MING = img('VA-12_ming-jar-1917.13-print.jpg', pt=PY, pb=PB_WIDE)       # 2613 x 7300 (CMA 1917.13, China Ming)
CHUDAU = img('VA-13_chudau-vase-15c.jpg', pt=900, pb=900)              # 3273 x 6349 (Chu Dau kiln vase, CC0)
WRECK = img('VA-14_hoian-shipwreck-dish.jpg', pt=0, pb=0)              # 5184 x 3456 (Cu Lao Cham shipwreck, CC0)
BKK48 = img('VA-15_bangkok-1948-silom.jpg', pt=0, pb=0)                # 1111 x 791  (Bangkok street 1948, PD)

def clip(n): return R.Clip(os.path.join(VID, 'clips', n))
def p(cx, cy, ch, py=PY): return (cx, cy + py, ch)
def bx(x0, y0, x1, y1, py=PY): return (x0, y0 + py, x1, y1 + py)

# Measured pixel anchors on original print images (+ padding offsets)
J1_WIDE     = p(1700, 1770, 6044)
J1_STAT     = p(1700, 1840, 6044)   # full 3400-px width (0 side bands) lifting jar cleanly into [477..1198]
J1_MED      = p(1700, 1520, 4700)
J1_PHOENIX0 = p(1640, 1900, 2350)
J1_PHOENIX1 = p(1830, 1950, 1950)
PHOENIX_BOX = bx(1000, 1500, 2520, 2340)

M_WIDE      = p(1306, 1550, 4640)   # China Ming 1917.13 full jar + stand
M_PORC      = p(1306, 1480, 3900)   # China Ming 1917.13 porcelain body

J4_NECK     = p(1760, 935,  2050)
J4_FOOT     = p(1720, 2785, 2000)
J4_WIDE     = p(1720, 1800, 6044)
J4_UPPER    = p(1740, 1320, 3450)
NECK_BOX    = bx(1380, 730, 2140, 1140)
FOOT_BOX    = bx(920, 2650, 2520, 2930)

J5_LID0     = p(1650, 1650, 3300)
J5_LID1     = p(1650, 1650, 2780)

CD_WIDE     = p(1630, 2250, 5600, py=900)
CD_MID      = p(1630, 2400, 4400, py=900)

WR_0        = (2320, 1730, 3456)
WR_1        = (2620, 1720, 3050)

_SCRIM_CACHE = {}
def _scrim_top(fr, alpha=145):
    """Subtle top dark gradient scrim so white titles stay crisp over light museum gallery backgrounds."""
    if R._CHECK[0]: return fr
    g = _SCRIM_CACHE.get(alpha)
    if g is None:
        g = Image.new('RGBA', (R.W, 620), (14, 18, 22, 0))
        dr = ImageDraw.Draw(g)
        for y in range(620):
            a = int(alpha * max(0.0, 1.0 - (y / 620.0) ** 1.4))
            dr.line([(0, y), (R.W, y)], fill=(14, 18, 22, a))
        _SCRIM_CACHE[alpha] = g
    fr.alpha_composite(g)
    return fr

def _split_ming_vs_vn(t, d):
    """50/50 split-screen comparing Chinese Ming porcelain (1917.13) vs Vietnamese stoneware (1998.285)."""
    u = R.ease(min(1.0, max(0.0, t / d)))
    m_ch = R.lerp(6400, 5200, u)
    v_ch = R.lerp(7500, 6200, u)
    left_im = R.cam(MING, 1306, 1520 + PY, m_ch, w=540, h=R.H)
    right_im = R.cam(JAR1, 1700, 1820 + PY, v_ch, w=540, h=R.H, ox=540)
    fr = Image.new('RGBA', (R.W, R.H))
    fr.paste(left_im, (0, 0))
    fr.paste(right_im, (540, 0))
    ImageDraw.Draw(fr).rectangle([538, 0, 542, R.H], fill=R.GOLD + (235,))
    return fr

def sc1(vo, d):
    m = R.marks(vo, d)
    t_cn = m[1]
    t_lc = m[2]
    R.sound('tick', 0.12, db=4.0)
    R.sound('whoosh', max(0.2, t_cn - 0.20), db=4.0)
    R.sound('chime', t_cn + 0.15, db=3.5)
    R.sound('whoosh', max(0.2, t_lc - 0.15), db=4.5)
    def part_jar0(t):
        return R.rgba(R.move(JAR1, [(0, J1_WIDE), (t_cn, p(1700, 1720, 5200))], t))
    def part_ming(t):
        return R.rgba(R.move(MING, [(t_cn - 0.2, M_WIDE), (t_lc, M_PORC)], t))
    def part_jar1(t):
        return R.rgba(R.move(JAR1, [(t_lc - 0.2, p(1700, 1650, 5200)), (d, J1_MED)], t))
    def f(t):
        if t < t_lc - 0.25:
            fr = R.crossfade(part_jar0, part_ming, t, t_cn - 0.25, dur=0.4)
        else:
            fr = R.crossfade(part_ming, part_jar1, t, t_lc - 0.25, dur=0.4)
        R.put(fr, R.text('A BANGKOK FLEA-MARKET FIND', 'title'), R.fade(t, 0.15, t_cn - 0.2))
        R.put(fr, R.text('LOOKS LIKE CHINESE PORCELAIN?', 'title'), R.fade(t, t_cn, t_lc - 0.2))
        R.put(fr, R.text('CHINA · MING PORCELAIN (1522–66)', 'note', cy=1210, size=34), R.fade(t, t_cn + 0.1, t_lc - 0.2))
        R.put(fr, R.text('LOOK CLOSER', 'title'), R.fade(t, t_lc, d + 1))
        R.put(fr, R.text('Real museum photographs · The Cleveland Museum of Art (CC0)', 'credit'), R.fade(t, 0.0, 3.2))
        R.put(fr, R.text('Example: China, Ming dynasty (1917.13 · CC0)', 'credit'), R.fade(t, t_cn + 0.1, t_lc - 0.2))
        return fr
    return f

def sc2(vo, d):
    m = R.marks(vo, d)
    t_neck = R.at(vo, d, 'bare clay')
    t_foot = R.at(vo, d, 'iron-brown wash')
    R.sound('ceramic', 0.15, db=2.0)
    R.sound('tick', max(0.05, t_neck - 0.10), db=5.0)
    R.sound('whoosh', max(0.2, m[1] - 0.10), db=3.5)
    R.sound('chime', max(0.05, t_foot - 0.15), db=5.0)
    K = [(0, J4_NECK), (max(0.5, m[1] - 0.65), J4_NECK), (t_foot + 0.15, J4_FOOT), (d, J4_FOOT)]
    def f(t):
        fr = R.rgba(R.move(JAR4, K, t))
        sp_neck = R.fade(t, t_neck - 0.1, m[1] - 0.15, f=0.25)
        if sp_neck > 0: R.spot(fr, NECK_BOX, sp_neck, dim=0.58)
        sp_foot = R.fade(t, t_foot - 0.1, d + 1, f=0.3)
        if sp_foot > 0: R.spot(fr, FOOT_BOX, sp_foot, dim=0.58)
        R.put(fr, R.text('BARE CLAY NECK', 'title'), R.fade(t, 0.15, m[1] + 0.35))
        R.put(fr, R.text('IRON-BROWN FOOT WASH', 'title'), R.fade(t, m[1] + 0.55, d + 1))
        return fr
    return f

def sc3(vo, d):
    m = R.marks(vo, d)
    t_lid = m[2]
    R.sound('chime', 0.15, db=4.5)
    R.sound('whoosh', max(0.2, t_lid - 0.25), db=4.5)
    R.sound('tick', t_lid + 0.10, db=4.0)
    def ph_fn(t):
        fr = R.rgba(R.move(JAR1, [(0, J1_PHOENIX0), (max(1.0, t_lid), J1_PHOENIX1)], t))
        sp = R.fade(t, 0.2, t_lid - 0.2, f=0.3)
        if sp > 0: R.spot(fr, PHOENIX_BOX, sp, dim=0.52)
        return fr
    def lid_fn(t):
        return R.rgba(R.move(JAR5, [(t_lid - 0.3, J5_LID0), (d, J5_LID1)], t))
    def f(t):
        fr = R.crossfade(ph_fn, lid_fn, t, t_lid - 0.3, dur=0.45)
        R.put(fr, R.text('LOOSE COBALT BRUSHWORK', 'title'), R.fade(t, 0.15, t_lid - 0.2))
        R.put(fr, R.text('TURNED WOODEN LID', 'title'), R.fade(t, t_lid, d + 1))
        return fr
    return f

def sc4(vo, d):
    m = R.marks(vo, d)
    t_dim = m[1]
    R.sound('whoosh', 0.05, db=4.0)
    R.sound('tick', max(0.1, t_dim - 0.10), db=5.0)
    R.sound('tick', t_dim + 0.35, db=4.0)
    bg = R.cam(JAR1, *J1_STAT)
    left, top, cw = R.rect_of(JAR1, *J1_STAT)
    s = R.W / cw
    xL = (675 - left) * s
    xR = (2720 - left) * s
    yTop = (635 + PY - top) * s    # ~496 px
    yBot = (2905 + PY - top) * s   # ~1188 px
    rx = int(xR + 24)
    dy = int(yBot + 16)            # ~1204 px -> diameter label at 1218..1254 (cleanly above 1335 subs!)
    f_num = ImageFont.truetype(R.BOLD(), 40)
    f_unit = ImageFont.truetype(R.BOLD(), 34)
    def f(t):
        fr = Image.blend(R.rgba(bg), Image.new('RGBA', (R.W, R.H), R.BG + (255,)), 0.24)
        # Keep dimension rulers cleanly hidden until sentence 2 ("With its lid, it stands 23 cm tall")
        u = R.ease((t - (t_dim - 0.15)) / 0.55) if t >= t_dim - 0.15 else 0.0
        if u > 0.02:
            ov = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
            dr = ImageDraw.Draw(ov)
            col = R.GOLD + (int(240 * u),)
            ym = (yTop + yBot) / 2
            hy0 = ym - (ym - yTop) * u
            hy1 = ym + (yBot - ym) * u
            dr.line([(rx, hy0), (rx, hy1)], fill=col, width=4)
            dr.line([(rx - 14, yTop), (rx + 14, yTop)], fill=col, width=4)
            dr.line([(rx - 14, yBot), (rx + 14, yBot)], fill=col, width=4)
            bx0, by0, bx1, by1 = rx - 166, int(yTop + 16), rx - 14, int(yTop + 116)
            dr.rounded_rectangle([bx0, by0, bx1, by1], radius=10, fill=(24, 28, 34, int(230 * u)), outline=col, width=2)
            dr.text(((bx0 + bx1) / 2, by0 + 28), '23 CM', font=f_num, fill=R.WHITE + (int(255 * u),), anchor='mm')
            dr.text(((bx0 + bx1) / 2, by0 + 74), 'HIGH', font=f_unit, fill=R.GOLD + (int(255 * u),), anchor='mm')
            xm = (xL + xR) / 2
            hx0 = xm - (xm - xL) * u
            hx1 = xm + (xR - xm) * u
            dr.line([(hx0, dy), (hx1, dy)], fill=col, width=4)
            dr.line([(xL, dy - 14), (xL, dy + 14)], fill=col, width=4)
            dr.line([(xR, dy - 14), (xR, dy + 14)], fill=col, width=4)
            dr.text((xm, dy + 12), '21.8 CM DIAMETER', font=f_num, fill=R.WHITE + (int(255 * u),), anchor='mt', stroke_width=2, stroke_fill=R.OUTL + (255,))
            fr.alpha_composite(ov)
        R.put(fr, R.text('VIETNAM · 1500s–1600s', 'title'), R.fade(t, 0.15, d + 1))
        return fr
    return f

def sc5(vo, d):
    m = R.marks(vo, d)
    t_kiln = m[2]
    R.sound('tick', 0.25, db=4.5)
    R.sound('sea', m[1], dur=max(3.0, t_kiln - m[1] + 0.5), db=3.5)
    R.sound('whoosh', max(0.2, t_kiln - 0.2), db=4.0)
    R.sound('ceramic', t_kiln + 0.1, db=2.0)
    c = clip('VA-06a_map-north-vn.mp4')
    def map_fn(t):
        return R.rgba(c.next())
    def kiln_fn(t):
        fr = R.rgba(R.move(CHUDAU, [(t_kiln - 0.25, CD_WIDE), (d, CD_MID)], t))
        return _scrim_top(fr, 165)
    def f(t):
        fr = R.crossfade(map_fn, kiln_fn, t, t_kiln - 0.25, dur=0.45)
        R.put(fr, R.text('HOW DID IT REACH THAILAND?', 'title'), R.fade(t, 0.15, m[1] - 0.2))
        R.put(fr, R.text('MING RESTRICTIONS CREATED AN OPENING', 'title'), R.fade(t, m[1], d + 1))
        R.put(fr, R.text('Northern Vietnam · Kiln heartland (Natural Earth)', 'note', cy=1205), R.fade(t, 0.3, t_kiln - 0.25))
        R.put(fr, R.text('15th-century Chu Dau ware · Northern Vietnam', 'note', cy=1205), R.fade(t, t_kiln + 0.1, d + 1))
        R.put(fr, R.text('National Museum of Vietnamese History (CC0)', 'credit'), R.fade(t, t_kiln + 0.1, d + 1))
        return fr
    return f

def sc6(vo, d):
    m = R.marks(vo, d)
    t_th = R.at(vo, d, 'central Thailand')
    t_jv = R.at(vo, d, 'Java')
    t_jp = R.at(vo, d, 'Japan')
    t_cut = m[1] + 0.50
    R.sound('sea', 0.0, dur=max(3.0, d - 0.4), db=3.0)
    for ts in (t_th, t_jv, t_jp): R.sound('tick', max(0.05, ts - 0.1), db=5.0)
    R.sound('whoosh', max(0.2, t_cut - 0.2), db=4.0)
    R.sound('ceramic', t_cut + 0.15, db=2.0)
    c = clip('VA-06_map-distribution.mp4')
    def atlas_fn(t):
        return R.rgba(c.next())
    def wreck_fn(t):
        fr = R.rgba(R.move(WRECK, [(t_cut - 0.25, WR_0), (d, WR_1)], t))
        return _scrim_top(fr, 175)
    def f(t):
        fr = R.crossfade(atlas_fn, wreck_fn, t, t_cut - 0.25, dur=0.45)
        R.put(fr, R.text('FOUND IN THAILAND, JAVA & JAPAN', 'title'), R.fade(t, 0.15, t_cut - 0.2))
        R.put(fr, R.text('HOI AN SHIPWRECK CARGO', 'title'), R.fade(t, t_cut, d + 1))
        R.put(fr, R.text("ARCHAEOLOGICAL FINDS · NOT THIS JAR'S ROUTE", 'note', cy=1218, size=32), R.fade(t, 0.2, t_cut - 0.25))
        R.put(fr, R.text('Recovered off Cu Lao Cham (Hoi An) · 15th c.', 'note', cy=1205), R.fade(t, t_cut + 0.1, d + 1))
        R.put(fr, R.text('Cham Island Shipwreck artifact (CC0)', 'credit'), R.fade(t, t_cut + 0.1, d + 1))
        return fr
    return f

def sc7(vo, d):
    t_buy = R.at(vo, d, 'distant buyers')
    R.sound('whoosh', 0.05, db=4.0)
    R.sound('ceramic', 0.25, db=2.0)
    def f(t):
        fr = _split_ming_vs_vn(t, d)
        _scrim_top(fr, 145)
        R.put(fr, R.text('V&A: TRADED AS CHINESE WARES?', 'title'), R.fade(t, 0.15, d + 1))
        R.put(fr, R.text('Similar cobalt style · Different clay & brushwork', 'note', cy=525, size=30), R.fade(t, t_buy - 0.2, d + 1))
        R.put(fr, R.text('CHINA (1917.13)', 'note', 120, 520, cy=1210, size=32), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text('VIETNAM (1998.285)', 'note', 560, 960, cy=1210, size=32), R.fade(t, 0.2, d + 1))
        return fr
    return f

def _prov_card_layer(steps, t):
    """Build VA-08 Provenance Timeline rows revealed progressively."""
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(L)
    f_hdr = ImageFont.truetype(R.BOLD(), 36)
    f_sub = ImageFont.truetype(R.REG(), 30)
    y0 = 560; card_h = 190; gap = 36
    for i, (ts, main_txt, sub_txt) in enumerate(steps):
        a = R.ease((t - ts) / 0.35) if t >= ts else 0.0
        if a <= 0.02: continue
        top = y0 + i * (card_h + gap)
        dr.rounded_rectangle([140, top, 940, top + card_h], radius=16, fill=(24, 28, 34, int(225 * a)), outline=R.GOLD + (int(220 * a),), width=3)
        dr.text((R.W / 2, top + 58), main_txt, font=f_hdr, fill=R.WHITE + (int(255 * a),), anchor='mm')
        dr.text((R.W / 2, top + 122), sub_txt, font=f_sub, fill=R.GOLD + (int(245 * a),), anchor='mm')
        if i < len(steps) - 1:
            ay = top + card_h + gap / 2
            dr.polygon([(540, ay + 12), (526, ay - 8), (554, ay - 8)], fill=R.GOLD + (int(220 * a),))
    return L

def sc8(vo, d):
    m = R.marks(vo, d)
    steps = [
        (0.15, 'MADE IN VIETNAM · 1500s–1600s', 'Blue-and-white export stoneware'),
        (1.40, 'BANGKOK FLEA MARKET · BY 1950', 'Acquired by collector Gordon K. Mott'),
        (m[1], 'CLEVELAND MUSEUM OF ART · 1998', 'Entered collection as a bequest (1998.285)'),
    ]
    for ts, _, _ in steps: R.sound('tick', ts, db=5.0)
    bw_crop = BKK48.resize((int(1111 * R.H / 791), R.H), Image.LANCZOS)
    x0 = (bw_crop.width - R.W) // 2
    bg_bkk = bw_crop.crop((x0, 0, x0 + R.W, R.H)).filter(ImageFilter.GaussianBlur(4))
    bg_bkk = Image.blend(bg_bkk, Image.new('RGB', (R.W, R.H), R.BG), 0.72).convert('RGBA')

    bg_cma = R.cam(JAR1, *J1_WIDE).filter(ImageFilter.GaussianBlur(8))
    bg_cma = Image.blend(bg_cma, Image.new('RGB', (R.W, R.H), R.BG), 0.72).convert('RGBA')
    def f(t):
        fr = R.crossfade(lambda tt: bg_bkk.copy(), lambda tt: bg_cma.copy(), t, m[1] - 0.3, dur=0.5)
        fr.alpha_composite(_prov_card_layer(steps, t))
        R.put(fr, R.text('PROVENANCE TIMELINE', 'title'), R.fade(t, 0.15, d + 1))
        R.put(fr, R.text('Background: Bangkok street, 1948 (Public Domain)', 'note', cy=1230, size=30), R.fade(t, 0.25, m[1] - 0.35))
        return fr
    return f

def _end_card():
    """CH-9 / PO-1 / TX-6 / D-033 museum closing card: every text >= 40 px above y=1300."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,))
    dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([80, 480, 1000, 1210], radius=22, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    dr.text((540, 560), 'COVERED JAR', font=ImageFont.truetype(R.BOLD(), 54), fill=R.GOLD + (255,), anchor='mm')
    dr.text((540, 646), 'Vietnam, 1500s–1600s · Stoneware', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 710), 'Cleveland Museum of Art · 1998.285', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (255,), anchor='mm')
    dr.line([(140, 774), (940, 774)], fill=R.CARD_LINE + (180,), width=2)
    dr.text((540, 846), 'Facts & CC0 photos: Museum records', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 910), 'Cleveland · V&A · MIA · Hoi An', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (240,), anchor='mm')
    dr.text((540, 990), 'Script & fact-check: Objects of Asia team', font=ImageFont.truetype(R.BOLD(), 40), fill=R.GOLD + (255,), anchor='mm')
    dr.text((540, 1052), 'Narration: AI voice', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 1136), 'Sources in description & comment', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (230,), anchor='mm')
    return L

END_CARD = _end_card()

def sc9(vo, d):
    m = R.marks(vo, d)
    t_neck = R.at(vo, d, 'bare neck')
    t_foot = R.at(vo, d, 'brown-washed foot')
    t_brush = R.at(vo, d, 'brushwork')
    speech_end = max(m[1] + 2.5, d - 4.0)
    R.sound('whoosh', 0.05, db=3.5)
    R.sound('ceramic', max(0.2, t_neck - 0.1), db=2.0)
    R.sound('tick', max(0.2, t_foot - 0.1), db=4.5)
    R.sound('card', max(0.5, speech_end - 0.2), db=4.0)
    K = [(0, J4_UPPER), (speech_end, J4_WIDE)]
    def jar_fn(t):
        fr = R.rgba(R.move(JAR4, K, t))
        sn = R.fade(t, t_neck - 0.1, t_foot - 0.05, f=0.2)
        if sn > 0: R.spot(fr, NECK_BOX, sn, dim=0.50)
        sf = R.fade(t, t_foot - 0.1, t_brush - 0.05, f=0.25)
        if sf > 0: R.spot(fr, FOOT_BOX, sf, dim=0.50)
        R.put(fr, R.text('STYLE IS NOT A BIRTHPLACE', 'title'), R.fade(t, 0.15, m[1] - 0.2))
        R.put(fr, R.text('CLUES TO A DIFFERENT STORY', 'title'), R.fade(t, m[1], speech_end - 0.1))
        return fr
    def card_fn(t):
        return END_CARD.copy()
    def f(t):
        return R.crossfade(jar_fn, card_fn, t, speech_end - 0.5, dur=0.5)
    return f

SEGMENTS = {
    1: (13.90, sc1, 'sc1-hook.mp4'),
    2: (10.63, sc2, 'sc2-neck-and-foot.mp4'),
    3: (10.63, sc3, 'sc3-phoenix-and-lid.mp4'),
    4: ( 9.90, sc4, 'sc4-size-date.mp4'),
    5: (13.63, sc5, 'sc5-ming-restrictions.mp4'),
    6: (11.20, sc6, 'sc6-finds-atlas.mp4'),
    7: ( 9.43, sc7, 'sc7-va-chinese-wares.mp4'),
    8: ( 9.50, sc8, 'sc8-provenance-timeline.mp4'),
    9: (14.87, sc9, 'sc9-clues-and-card.mp4'),
}

if __name__ == '__main__':
    R.run(VID, SEGMENTS, sys.argv[1], sys.argv[2:])
