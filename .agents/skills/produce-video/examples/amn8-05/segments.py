#!/usr/bin/env python3
"""Edit of AMN-8 video 05, "Một cái hầm ở Đức Phổ": two US Army Signal Corps photographs of 1967 (National Archives, public domain,
D-051), a newspaper card, a drawn scale graphic and an end card. Fifth worked example: archive photographs, not a museum object.

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> python3 .agents/skills/produce-video/examples/amn8-05/segments.py <out_dir> \
    [check | stills N.. | N.. | full] [srt=<srt> voice=<mp3> final=<name.mp4> tail=4]
Camera boxes are (focal x, focal y, crop height) in pixels of the cropped scan VA-01 (2880 x 2870, the black scan border cut off)
and of the full-size VA-02 (4022 x 6000; the picture loaded is half size and carries box_scale 0.5).
Scenes follow the scene table of S2_facts-and-script.md; SC-4 was removed in bản 0.6 (its ID is kept, there is no scene).
Rules kept here: a close-up is reached by a zoom from a medium view (AX-12); no text over a face; the soldier's name tape in VA-02
is blurred (PB-29); no music, no gunfire (PB-28); the newspaper card has no American photograph behind it (S-2 §10 round 8).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Image.MAX_IMAGE_PIXELS = None
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/duc-pho-tunnel-1967'
VI = bool(os.environ.get('VI'))                # VI=1: the Vietnamese cut (on-screen text in Vietnamese; script and subtitles from vi/, D-048)
def tr(en, vi): return vi if VI else en
HOLE = Image.open(os.path.join(VID, 'images', 'VA-01_NARA-530613_tunnel-lowering.tiff')).convert('RGB').crop((60, 60, 2940, 2930))
HOLE.orient_from_wide = True
HOLE.protect = [(520, 1040, 820, 1320),     # seated soldier, face
                (860, 820, 1160, 1060),     # soldier with smoke, face
                (800, 1300, 1260, 1630),    # soldier bending over the hole, helmet
                (2080, 580, 2480, 920)]     # standing soldier, head
_T = Image.open(os.path.join(VID, 'images', 'VA-02_NARA-17331470_trail-patrol.jpg')).convert('RGB').reduce(2)
_t = (1050 // 2, 1780 // 2, 1700 // 2, 1950 // 2)                       # name tape, ribbon and "U.S. ARMY" tape (PB-29): softened, feathered edge
_m = Image.new('L', (_t[2] - _t[0], _t[3] - _t[1]), 0); ImageDraw.Draw(_m).ellipse([6, 4, _m.width - 6, _m.height - 4], fill=255); _m = _m.filter(ImageFilter.GaussianBlur(10))
_T.paste(_T.crop(_t).filter(ImageFilter.GaussianBlur(14)), _t[:2], _m)
TRAIL = _T; TRAIL.box_scale = 0.5; TRAIL.orient_from_wide = True
TRAIL.protect = [(1000, 750, 1700, 1480),   # leading soldier, helmet and face
                 (2300, 750, 3000, 1500)]   # two soldiers behind
MAP = Image.open(os.path.join(VID, 'images', 'VA-09_map-duc-pho.jpg')).convert('RGB')   # Natural Earth coast and land only (D-022): Củ Chi and Đức Phổ
CREDIT = tr('US Army photograph · National Archives', 'Ảnh quân đội Mỹ · National Archives')

TITLE_Y = 380
WIDE = R.wide(HOLE)
def wide(push): return R.wide(HOLE, push)
M0 = (700, 2300, 1700)                      # medium view of the hole and the soldiers at its edge
G1 = (540, 2400, 1000)                      # the hole and the man in it, about 3 x enlargement of the scan
SPOT_HOLE = (80, 2000, 900, 2820)           # R.spot: the hole (crop pixels)
VIEW_A, VIEW_B = (1000, 1435, 2870), (1200, 1435, 2640)   # vertical establishing view of VA-01 (a square scan: the whole height, 56 % of the width)
T1, T2 = (2011, 2600, 4600), (2011, 3900, 3600)   # VA-02: the three soldiers and the path, then a slow move down the path

def go(img, keys, t): return R.rgba(R.move(img, keys, t))

def sc1(vo, d):
    t_who = R.at(vo, d, tr('Who dug', 'Ai đã đào'))
    K = [(0, M0), (2.6, G1), (d, G1)]       # the hole is in view by 2.6 s, then held
    R.sound('whoosh', 0.2, 1.6)
    def f(t):
        fr = go(HOLE, K, t)
        R.put(fr, R.text(tr('NOT CỦ CHI', 'KHÔNG PHẢI CỦ CHI'), 'title', cy=TITLE_Y), R.fade(t, 1.4, t_who - 0.1))
        R.put(fr, R.text(tr('WHO DUG THIS?', 'AI ĐÀO CÁI HỐ NÀY?'), 'title', cy=TITLE_Y), R.fade(t, max(t_who, 1.4), d + 1))
        R.put(fr, R.text(CREDIT, 'credit'), R.fade(t, 1.4, 4.4)); return fr   # CH-9: the source line in the first seconds, after the zoom has left the faces
    return f

def sc2(vo, d):
    t_l = R.at(vo, d, tr('lowered into', 'được hạ xuống'))
    t_m, t_b = R.at(vo, d, tr('today a coastal', 'Ngày nay')), R.at(vo, d, tr('The National Archives caption', 'Chú thích trong kho'))
    K = [(0, VIEW_A), (d, VIEW_B)]; Km = [(t_m - 0.2, R.wide(MAP)), (t_b + 0.5, R.wide(MAP, 0.04))]
    R.sound('whoosh', 0.1, 1.2); R.sound('sea', t_m - 0.1, t_b - t_m + 0.6)   # waves under the coast map (CH-11)
    R.sound('chime', max(0.5, t_l - 0.4))                                       # the pause before the spotlight on the hole
    def f(t):
        ph = lambda tt: go(HOLE, K, tt); mp = lambda tt: go(MAP, Km, tt)
        fr = R.crossfade(lambda tt: R.crossfade(ph, mp, tt, t_m - 0.2, 0.5), ph, t, t_b, 0.5)
        if t < t_m - 0.2 or t > t_b + 0.5: R.spot(fr, SPOT_HOLE, R.fade(t, t_l - 0.2, d - 0.3, 0.4))
        R.put(fr, R.text(tr('DUC PHO, 24 APRIL 1967', 'ĐỨC PHỔ, 24/4/1967'), 'title', cy=TITLE_Y), R.fade(t, 0.2, t_m - 0.3))   # off before the map; the zoomed photo has faces under it later
        R.put(fr, R.text('US National Archives · NAID 530613', 'credit'), R.fade(t, t_b + 0.3, d + 1))   # which archive: named while its caption is read
        R.put(fr, R.text(tr('TODAY: DUC PHO WARD,', 'NGÀY NAY: PHƯỜNG ĐỨC PHỔ,'), 'note', cy=1215, size=40), R.fade(t, t_m, t_b + 0.3))
        R.put(fr, R.text(tr('QUẢNG NGÃI PROVINCE, CENTRAL VIETNAM', 'TỈNH QUẢNG NGÃI, MIỀN TRUNG'), 'note', cy=1268, size=40), R.fade(t, t_m, t_b + 0.3)); return fr
    return f

def _news_card():
    """The newspaper card of S-2 SC-3: dark neutral archive card, no photograph (the card must not read as a picture of the tunnel)."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([70, 440, 1010, 1330], radius=20, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    rows = ([('A TUNNEL IN ONE COMMUNE', R.BOLD(), 46, R.GOLD), ('OF DUC PHO DISTRICT', R.BOLD(), 46, R.GOLD), ('(2019 BOUNDARY)', R.REG(), 40, R.CARD), None,
             ('Sài Gòn Giải Phóng', R.BOLD(), 48, R.WHITE), ('Vietnamese newspaper · 6 March 2019', R.REG(), 40, R.CARD),
             ('\"Địa đạo giữa rừng thiêng\"', R.REG(), 40, R.CARD),
             ('Sầu Đâu forest, Phổ Minh commune', R.REG(), 40, R.CARD), None,
             ('Commune tunnel works: 1945–1950', R.BOLD(), 40, R.WHITE), ('(commune party history, as quoted)', R.REG(), 40, R.CARD), None,
             ('NO SOURCE LINKS IT TO THE PHOTO', R.BOLD(), 40, R.GOLD)] if not VI else
            [('MỘT ĐƯỜNG HẦM Ở MỘT XÃ', R.BOLD(), 46, R.GOLD), ('CỦA HUYỆN ĐỨC PHỔ', R.BOLD(), 46, R.GOLD), ('(ĐỊA GIỚI 2019)', R.REG(), 40, R.CARD), None,
             ('Sài Gòn Giải Phóng', R.BOLD(), 48, R.WHITE), ('Báo Việt Nam · 6/3/2019', R.REG(), 40, R.CARD),
             ('\"Địa đạo giữa rừng thiêng\"', R.REG(), 40, R.CARD),
             ('Rừng Sầu Đâu, xã Phổ Minh', R.REG(), 40, R.CARD), None,
             ('Công sự hầm của xã: 1945–1950', R.BOLD(), 40, R.WHITE), ('(lịch sử Đảng bộ xã, báo trích lại)', R.REG(), 40, R.CARD), None,
             ('KHÔNG NGUỒN NÀO NỐI VỚI BỨC ẢNH', R.BOLD(), 40, R.GOLD)])
    y = 480
    for r in rows:
        if r is None: dr.line([(150, y + 8), (930, y + 8)], fill=R.CARD_LINE + (180,), width=2); y += 26; continue
        txt, fn, size, col = r; dr.text((540, y), txt, font=ImageFont.truetype(fn, size), fill=col + (255,), anchor='mt'); y += size + 22
    return L
NEWS_CARD = _news_card()

def sc3(vo, d):
    t_c = R.at(vo, d, tr("Here's a different kind", 'Có một nguồn khác'))
    Kp = [(0, VIEW_A), (d, VIEW_B)]
    R.sound('tick', max(0.5, t_c - 0.1))                                        # a card appears (CH-11: tick, not the closing chord)
    def card(tt):                                   # a slow 4 % push, so the card is never a dead picture (RE-6)
        k = 1 + 0.04 * R.ease((tt - t_c) / max(1.0, d - t_c)); im = NEWS_CARD.resize((int(R.W * k), int(R.H * k)), Image.LANCZOS)
        l, tp = (im.width - R.W) // 2, (im.height - R.H) // 2
        return im.crop((l, tp, l + R.W, tp + R.H))
    def f(t):
        return R.crossfade(lambda tt: go(HOLE, Kp, tt), card, t, t_c - 0.2, 0.5)
    return f

def sc5(vo, d):
    """VA-05: the entrance of the newspaper's tunnel (60 to 80 cm) beside a person 1.7 m tall, drawn to one scale. An illustration."""
    sc_ = 400                                      # pixels per metre
    ph = int(1.7 * sc_); x_p = 290; base = 1190; top = base - ph          # head below the title (y 380)
    cx_c, cy_c = 800, 920
    R.sound('tick', 0.3)
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); a = R.ease(t / 0.6); dr = ImageDraw.Draw(fr); col = R.GOLD + (int(255 * a),)
        body = R.CARD + (255,)
        dr.ellipse([x_p - 38, top, x_p + 38, top + 76], fill=body)                               # head
        dr.rounded_rectangle([x_p - 66, top + 90, x_p + 66, top + 380], radius=24, fill=body)    # body
        dr.rectangle([x_p - 60, top + 370, x_p - 6, base], fill=body); dr.rectangle([x_p + 6, top + 370, x_p + 60, base], fill=body)  # legs
        dr.line([(x_p + 150, top), (x_p + 150, base)], fill=col, width=4)                       # height line
        dr.line([(x_p + 138, top), (x_p + 162, top)], fill=col, width=4); dr.line([(x_p + 138, base), (x_p + 162, base)], fill=col, width=4)
        for dm, w_ in ((0.80, 5), (0.60, 5)):                                                  # the two ends of the newspaper's range
            r_ = dm * sc_ / 2; dr.ellipse([cx_c - r_, cy_c - r_, cx_c + r_, cy_c + r_], outline=col, width=w_)
        lab = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lab); fnt = ImageFont.truetype(R.BOLD(), 42)
        dl.text((cx_c, cy_c + 0.40 * sc_ + 30), tr('60–80 CM', '60–80 CM'), font=fnt, fill=(222, 180, 90, 245), anchor='mt')
        dl.text((x_p + 190, (top + base) // 2), tr('1.7 M', '1,7 M'), font=fnt, fill=(222, 180, 90, 245), anchor='lm')
        R.put(fr, lab, R.fade(t, 0.5, d + 1))
        k = 1 + 0.04 * R.ease(t / d)
        fr = fr.resize((int(R.W * k), int(R.H * k)), Image.LANCZOS); l, tp = (fr.width - R.W) // 2, (fr.height - R.H) // 2 + 40
        fr = fr.crop((l, tp, l + R.W, tp + R.H))
        R.put(fr, R.text(tr('Sài Gòn Giải Phóng · 6 March 2019', 'Sài Gòn Giải Phóng · 6/3/2019'), 'credit'), R.fade(t, 0.3, d + 1))
        R.put(fr, R.text(tr('THE ENTRANCE, 2019', 'CỬA HẦM, NĂM 2019'), 'title', cy=TITLE_Y), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('ILLUSTRATION · NEWSPAPER ESTIMATE', 'MINH HỌA · ƯỚC TÍNH CỦA BÁO'), 'note', cy=1285, size=40), R.fade(t, 0.8, d + 1)); return fr
    return f

def sc6(vo, d):
    K = [(0, T1), (d - 0.5, T2), (d, T2)]
    R.sound('tick', 0.3)
    def f(t):
        fr = go(TRAIL, K, t)
        R.put(fr, R.text('US National Archives · NAID 17331470', 'credit'), R.fade(t, 4.8, d + 1))   # after the camera has moved below the faces
        R.put(fr, R.text(tr('NARA CAPTION · 26 OCT 1967', 'CHÚ THÍCH CỦA NARA · 26/10/1967'), 'note', cy=1215, size=40), R.fade(t, 0.6, d + 1))
        R.put(fr, R.text(tr('SOLDIER RE-IDENTIFIED LATER', 'NGƯỜI LÍNH SAU ĐÓ ĐƯỢC XÁC ĐỊNH LẠI'), 'note', cy=1268, size=40), R.fade(t, 0.6, d + 1)); return fr
    return f

def sc7(vo, d):
    t_n = R.at(vo, d, tr('None of them', 'Chẳng tài liệu nào'))
    K1 = [(0, M0), (3.0, G1), (t_n, G1)]; K2 = [(t_n - 0.4, VIEW_A), (d, VIEW_B)]
    R.sound('whoosh', 0.2, 1.6); R.sound('chime', max(0.5, t_n - 0.5)); R.sound('whoosh', t_n - 0.3, 1.0)   # the answer, then the wide view
    def f(t):
        fr = R.crossfade(lambda tt: go(HOLE, K1, tt), lambda tt: go(HOLE, K2, tt), t, t_n - 0.3, 0.6)
        R.put(fr, R.text(tr('NO SINGLE RECORD IS THE WHOLE PLACE', 'KHÔNG TÀI LIỆU NÀO KỂ HẾT MỘT NƠI'), 'title', cy=1230), R.fade(t, 1.4, d + 1)); return fr   # title after the zoom has left the faces
    return f

def _end_card():
    """CH-9 / D-033: the sources of the pictures and the words, said apart; text at least 40 px."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([70, 540, 1010, 1310], radius=20, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    rows = ([('DUC PHO, 1967', R.BOLD(), 52, R.GOLD), ('Two US Army Signal Corps photographs', R.BOLD(), 40, R.WHITE),
             ('US National Archives (College Park, Maryland)', R.REG(), 40, R.CARD), ('NAID 530613 · NAID 17331470', R.REG(), 40, R.CARD), None,
             ('Newspaper: Sài Gòn Giải Phóng,', R.BOLD(), 40, R.WHITE), ('6 March 2019', R.BOLD(), 40, R.WHITE), None,
             ('Script & fact-check: Objects of Asia team', R.REG(), 40, R.GOLD), ('Narration: AI voice', R.REG(), 40, R.CARD)] if not VI else
            [('ĐỨC PHỔ, 1967', R.BOLD(), 52, R.GOLD), ('Hai ảnh của Binh chủng Thông tin Lục quân Mỹ', R.BOLD(), 40, R.WHITE),
             ('US National Archives (College Park, Maryland)', R.REG(), 40, R.CARD), ('NAID 530613 · NAID 17331470', R.REG(), 40, R.CARD), None,
             ('Báo: Sài Gòn Giải Phóng,', R.BOLD(), 40, R.WHITE), ('6/3/2019', R.BOLD(), 40, R.WHITE), None,
             ('Kịch bản & kiểm chứng: Objects of Asia', R.REG(), 40, R.GOLD), ('Giọng đọc: AI', R.REG(), 40, R.CARD)])
    y = 590
    for r in rows:
        if r is None: dr.line([(150, y + 8), (930, y + 8)], fill=R.CARD_LINE + (180,), width=2); y += 32; continue
        txt, fn, size, col = r; dr.text((540, y), txt, font=ImageFont.truetype(fn, size), fill=col + (255,), anchor='mt'); y += size + 24
    return L
END_CARD = _end_card()

def sc8(vo, d):
    t_card = d - 4.0
    K = [(0, VIEW_A), (d, VIEW_B)]
    R.sound('card', max(0.5, t_card - 0.1)); R.sound('linger', t_card, 4.0)    # CH-11 (owner, 2026-11-11): SFX-07 under the last 4 s of every AMN-8 video
    def f(t):
        return R.crossfade(lambda tt: go(HOLE, K, tt), lambda tt: END_CARD.copy(), t, t_card - 0.3, 0.5)
    return f

SEGMENTS = {1: (7, sc1, 'sc1.mp4'), 2: (14, sc2, 'sc2.mp4'), 3: (16, sc3, 'sc3.mp4'), 5: (10, sc5, 'sc5.mp4'),
            6: (14, sc6, 'sc6.mp4'), 7: (13, sc7, 'sc7.mp4'), 8: (10, sc8, 'sc8.mp4')}
if __name__ == '__main__':
    R.run(os.path.join(VID, 'vi') if VI else VID, SEGMENTS, sys.argv[1], sys.argv[2:])
