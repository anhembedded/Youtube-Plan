#!/usr/bin/env python3
"""Edit of AMN-8 video 06, "Khám thờ Đức Phật đội vương miện / Altarpiece with Buddha Enthroned" (Cleveland 1942.149):
CC0 photographs from The Cleveland Museum of Art, a CC0 Angkor Wat panorama, and a Natural Earth map.

Usage (from the repository root):
  python3 .agents/skills/produce-video/examples/amn8-06/segments.py <out_dir> \
    [check | stills N.. | N.. | full] [srt=<srt> voice=<mp3> final=<name.mp4> tail=4]
  (Vietnamese cut: VI=1; or use .agents/skills/produce-video/scripts/build.py with --lang en|vi --segments <this file>.)
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Image.MAX_IMAGE_PIXELS = None
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/crowned-buddha-altarpiece-2026'
VI = bool(os.environ.get('VI'))
def tr(en, vi): return vi if VI else en

IMG = lambda n: Image.open(os.path.join(VID, 'images', n)).convert('RGB')
BUDDHA = IMG('VA-01_buddha-altarpiece-1942.149-print.jpg')    # 2479 x 3400
MATHURA = IMG('VA-04_shakyamuni-1970.63-print.jpg')         # 2720 x 3400
ANGKOR = IMG('VA-06_angkor-wat-cc0.jpg')                    # 13136 x 3904
MAP = IMG('VA-03_map-angkor-bienhoa.jpg')                   # 1080 x 1920

# Protect sacred face and crown (CS-007): no text or graphics may touch this box
BUDDHA.protect = [(1060, 1530, 1420, 1960)]
MATHURA.protect = [(1120, 320, 1620, 950)]

SRC_01 = tr('Image: The Cleveland Museum of Art · 1942.149', 'Ảnh: Bảo tàng Nghệ thuật Cleveland · 1942.149')
SRC_04 = tr('Image: The Cleveland Museum of Art · 1970.63', 'Ảnh: Bảo tàng Nghệ thuật Cleveland · 1970.63')
SRC_06 = tr('Photo: KhalidAlzeyoudi (CC0)', 'Ảnh: KhalidAlzeyoudi (CC0)')
SRC_MAP = tr('Map: Natural Earth', 'Bản đồ: Natural Earth')
TITLE_Y = 380
NOTE_Y = 1270

# Camera boxes on BUDDHA (2479 x 3400)
B_WIDE = R.wide(BUDDHA)                     # (1239.5, 1470.5, 4407)
B_HEAD = (1240, 1750, 1400)                 # head, crown, necklace
B_FACE = (1240, 1750, 1200)                 # close on face and crown
B_LEAF = (1240, 650, 900)                   # Bodhi leaves at top of arch
B_HANDS = (1240, 2450, 1100)                # hands in lap holding lotus bud
B_BASE = (1240, 2850, 1300)                 # throne pedestal and patina

# Camera boxes on MATHURA (2720 x 3400)
M_WIDE = R.wide(MATHURA)
M_HEAD = (1370, 700, 1500)

# Camera boxes on ANGKOR panorama (13136 x 3904)
# Crop top 55% (ancient stone towers only, no modern courtyard tourists)
A_TOWER1 = (4500, 1100, 2000)
A_TOWER2 = (8200, 1100, 2000)

MAP_BOX = R.wide(MAP)

def go(img, keys, t): return R.rgba(R.move(img, keys, t))

def sc1(vo, d):
    K = [(0, B_WIDE), (2.5, B_HEAD), (d, B_HEAD)]
    R.sound('bowl', 0.2, 3.5)
    def f(t):
        fr = go(BUDDHA, K, t)
        R.put(fr, R.text(tr('WHY WEAR A CROWN?', 'VÌ SAO ĐỘI VƯƠNG MIỆN?'), 'title', cy=TITLE_Y), R.fade(t, 1.2, d + 1))
        R.put(fr, R.text(tr('Real museum photograph · The Cleveland Museum of Art · 1942.149',
                            'Ảnh bảo tàng thật · Bảo tàng Nghệ thuật Cleveland · 1942.149'), 'credit'), R.fade(t, 0.2, d + 1))
        return fr
    return f

def sc2(vo, d):
    t_robe = R.at(vo, d, tr('historical Buddha', 'Đức Phật lịch sử'))
    K = [(0, M_WIDE), (t_robe - 0.2, M_HEAD), (d, M_HEAD)]
    R.sound('whoosh', 0.2, 1.2)
    def f(t):
        fr = go(MATHURA, K, t)
        R.put(fr, R.text(SRC_04, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('NORTHERN INDIA · C. 120 CE · NO CROWN', 'MIỀN BẮC ẤN ĐỘ · KHOẢNG NĂM 120 SCN · KHÔNG VƯƠNG MIỆN'), 'note', cy=NOTE_Y, size=38), R.fade(t, t_robe, d + 1))
        return fr
    return f

def sc3(vo, d):
    K = [(0, B_HEAD), (2.0, B_WIDE), (d, B_WIDE)]
    R.sound('whoosh', 0.1, 1.2)
    def f(t):
        fr = go(BUDDHA, K, t)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('OVERALL HEIGHT: 26.8 CM', 'CHIỀU CAO TỔNG THỂ: 26,8 CM'), 'note', cy=NOTE_Y, size=40), R.fade(t, 1.5, d + 1))
        return fr
    return f

def sc4(vo, d):
    t_lap = R.at(vo, d, tr('In his lap', 'Trong lòng tượng'))
    R.sound('bowl', 0.2, 3.5); R.sound('chime', max(0.5, t_lap - 0.2))
    def f(t):
        fr = R.crossfade(lambda tt: go(BUDDHA, [(0, B_LEAF), (t_lap, B_LEAF)], tt),
                         lambda tt: go(BUDDHA, [(t_lap - 0.4, B_HANDS), (d, B_HANDS)], tt),
                         t, t_lap - 0.4, 0.5)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('BODHI TREE', 'CÂY BỒ ĐỀ'), 'note', cy=NOTE_Y, size=40), R.fade(t, 0.4, t_lap - 0.5, 0.3))
        R.put(fr, R.text(tr('INTERPRETED AS A LOTUS BUD', 'ĐƯỢC LÝ GIẢI LÀ NỤ SEN'), 'note', cy=NOTE_Y, size=38), R.fade(t, t_lap, d + 1, 0.3))
        return fr
    return f

def sc5(vo, d):
    t_sp = R.at(vo, d, tr('spiritual sovereignty', 'quyền uy tinh thần'))
    K = [(0, B_HEAD), (2.0, B_FACE), (d, B_FACE)]
    R.sound('bowl', 0.2, 3.5)
    def f(t):
        fr = go(BUDDHA, K, t)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('TRANSCENDENT BUDDHA', 'ĐỨC PHẬT CÕI BÁO THÂN'), 'note', cy=NOTE_Y, size=40), R.fade(t, 0.4, t_sp - 0.3))
        R.put(fr, R.text(tr('SPIRITUAL SOVEREIGNTY', 'QUYỀN UY TINH THẦN'), 'note', cy=NOTE_Y, size=40), R.fade(t, t_sp, d + 1))
        return fr
    return f

def sc6(vo, d):
    t_jay = R.at(vo, d, tr('Jayavarman', 'Jayavarman'))
    t_tan = R.at(vo, d, tr('Tantric Buddhism', 'Phật giáo Mật tông'))
    Ka1 = [(0, A_TOWER1), (t_tan - 0.4, A_TOWER2)]
    Kb = [(t_tan - 0.5, B_WIDE), (d, B_HEAD)]
    R.sound('whoosh', 0.2, 1.5); R.sound('bowl', t_tan, 3.5)
    def f(t):
        fr = R.crossfade(lambda tt: go(ANGKOR, Ka1, tt), lambda tt: go(BUDDHA, Kb, tt), t, t_tan - 0.4, 0.6)
        if t < t_tan - 0.4:
            R.put(fr, R.text(SRC_06, 'credit'), R.fade(t, 0.2, t_tan - 0.5))
            R.put(fr, R.text(tr('MID-1100s · SURYAVARMAN II (VISHNU)', 'GIỮA TK 12 · SURYAVARMAN II (VISHNU)'), 'note', cy=NOTE_Y, size=38), R.fade(t, 0.4, t_jay - 0.3))
            R.put(fr, R.text(tr('LATE-1100s · JAYAVARMAN VII (BUDDHISM)', 'CUỐI TK 12 · JAYAVARMAN VII (PHẬT GIÁO)'), 'note', cy=NOTE_Y, size=38), R.fade(t, t_jay, t_tan - 0.5))
        else:
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, t_tan, d + 1))
            R.put(fr, R.text(tr('TANTRIC BUDDHIST ROOTS', 'MẬT TÔNG TRONG THẾ GIỚI KHMER'), 'note', cy=NOTE_Y, size=38), R.fade(t, t_tan + 0.2, d + 1))
        return fr
    return f

def sc7(vo, d):
    t_rec = R.at(vo, d, tr('Paris collection', 'Paris'))
    Km = [(0, MAP_BOX), (t_rec, MAP_BOX)]
    Kb = [(t_rec - 0.4, B_WIDE), (d, B_WIDE)]
    R.sound('tick', 0.5); R.sound('whoosh', max(0.5, t_rec - 0.3), 1.2)
    def f(t):
        fr = R.crossfade(lambda tt: go(MAP, Km, tt), lambda tt: go(BUDDHA, Kb, tt), t, t_rec - 0.4, 0.6)
        if t < t_rec - 0.4:
            R.put(fr, R.text(SRC_MAP, 'credit'), R.fade(t, 0.2, t_rec - 0.5))
            R.put(fr, R.text(tr('KHMER ART · FOUND IN SOUTHERN VIETNAM', 'NGHỆ THUẬT KHMER · TÌM THẤY TẠI NAM BỘ, VIỆT NAM'), 'note', cy=NOTE_Y, size=36), R.fade(t, 0.4, t_rec - 0.5))
        else:
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, t_rec, d + 1))
            R.put(fr, R.text(tr('BIÊN HÒA (C. 1898 / 1919) → PARIS → CLEVELAND (1942)', 'BIÊN HÒA (KHOẢNG 1898 / 1919) → PARIS → CLEVELAND (1942)'), 'note', cy=NOTE_Y, size=34), R.fade(t, t_rec + 0.2, d + 1))
        return fr
    return f

def _end_card():
    """CH-9 / D-033 / CH-13: Two-layer object card + channel promise + follow line."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([70, 360, 1010, 1260], radius=20, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    rows = ([('ALTARPIECE WITH BUDDHA ENTHRONED', R.BOLD(), 48, R.GOLD),
             ('Bronze sculpture · H 26.8 cm', R.BOLD(), 40, R.WHITE),
             ('Angkor Wat period, mid-1100s', R.REG(), 40, R.CARD),
             ('Found near modern Ho Chi Minh City, Vietnam', R.REG(), 38, R.CARD),
             ('The Cleveland Museum of Art · 1942.149', R.REG(), 40, R.CARD),
             ('Image: CC0 Public Domain · Card: original graphic', R.REG(), 38, R.CARD), None,
             ('Research & editorial: Objects of Asia team', R.REG(), 40, R.GOLD),
             ('Narration: AI voice', R.REG(), 40, R.CARD), None,
             ('Follow Objects of Asia', R.BOLD(), 46, R.WHITE), None,
             ('We would rather leave a question', R.REG(), 40, R.CARD),
             ('unanswered than give an answer', R.REG(), 40, R.CARD),
             ('the evidence cannot support.', R.REG(), 40, R.CARD)] if not VI else
            [('KHÁM THỜ ĐỨC PHẬT NGỰ TRÊN NGAI', R.BOLD(), 48, R.GOLD),
             ('Tượng đồng · Cao 26,8 cm', R.BOLD(), 40, R.WHITE),
             ('Thời kỳ Angkor Wat, giữa thế kỷ 12', R.REG(), 40, R.CARD),
             ('Tìm thấy gần TP. Hồ Chí Minh, Việt Nam', R.REG(), 38, R.CARD),
             ('The Cleveland Museum of Art · 1942.149', R.REG(), 40, R.CARD),
             ('Ảnh: CC0 miền công cộng · Thẻ: đồ họa tự làm', R.REG(), 38, R.CARD), None,
             ('Nghiên cứu & biên tập: Objects of Asia', R.REG(), 40, R.GOLD),
             ('Giọng đọc: AI', R.REG(), 40, R.CARD), None,
             ('Follow Objects of Asia', R.BOLD(), 46, R.WHITE), None,
             ('Thà để ngỏ một câu hỏi còn hơn', R.REG(), 40, R.CARD),
             ('đưa ra câu trả lời mà bằng chứng', R.REG(), 40, R.CARD),
             ('không bảo vệ được.', R.REG(), 40, R.CARD)])
    y = 390
    for r in rows:
        if r is None: dr.line([(150, y + 6), (930, y + 6)], fill=R.CARD_LINE + (180,), width=2); y += 24; continue
        txt, fn, size, col = r; dr.text((540, y), txt, font=ImageFont.truetype(fn, size), fill=col + (255,), anchor='mt'); y += size + 18
    return L
END_CARD = _end_card()

def sc8(vo, d):
    t_card = d - 4.0
    K = [(0, B_WIDE), (d, B_WIDE)]
    R.sound('card', max(0.5, t_card - 0.1)); R.sound('linger', t_card, 4.0)
    def f(t):
        fr = R.crossfade(lambda tt: go(BUDDHA, K, tt), lambda tt: END_CARD.copy(), t, t_card - 0.3, 0.5)
        if t < t_card - 0.3:
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, t_card - 0.2))
        return fr
    return f

SEGMENTS = {
    1: (8, sc1, 'sc1.mp4'),
    2: (12, sc2, 'sc2.mp4'),
    3: (10, sc3, 'sc3.mp4'),
    4: (12, sc4, 'sc4.mp4'),
    5: (14, sc5, 'sc5.mp4'),
    6: (24, sc6, 'sc6.mp4'),
    7: (13, sc7, 'sc7.mp4'),
    8: (25, sc8, 'sc8.mp4'),
}

if __name__ == '__main__':
    R.run(os.path.join(VID, 'vi') if VI else VID, SEGMENTS, sys.argv[1], sys.argv[2:])
