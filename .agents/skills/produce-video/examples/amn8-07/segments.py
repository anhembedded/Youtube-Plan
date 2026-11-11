#!/usr/bin/env python3
"""Edit of AMN-8 video 07, "A handle that outlived its bronze" (Short Sword, Met 2000.139): Public Domain photographs from The Metropolitan
Museum of Art, a Natural Earth map and an end card. First "light Artifact Showdown" (D-064, CH-14): one comparison scene (SC-7) that puts
the sword beside a Chinese sword of the Met (12.37.145) in two tiles of one size at one scale (pixels per centimetre), with labels of the same kind.

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> python3 .agents/skills/produce-video/examples/amn8-07/segments.py <out_dir> \
    [check | stills N.. | N.. | full] [srt=<srt> voice=<mp3> final=<name.mp4> tail=4]
  (Vietnamese cut: VI=1; or use .agents/skills/produce-video/scripts/build.py with --lang en|vi --segments <this file>.)
Camera boxes are (focal x, focal y, crop height) in pixels of VA-01 (4000 x 2627) and of the archive photograph VA-02 (1676 x 1248).
Rules kept here (S-2 §1b, PB-24, PB-27, PB-28, PB-35, CH-9 item 7): every picture carries its source line in its own scene; the two swords of SC-7
are shown with the same time, the same tile size, the same pixels per centimetre and the same kind of label, and no text ranks them
(CH-14 SH-1, SH-3); no music, no weapon sounds (PB-28); the map has no borders or sea names (D-022).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
Image.MAX_IMAGE_PIXELS = None
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-son-short-sword-2026'
VI = bool(os.environ.get('VI'))                # VI=1: the Vietnamese cut (on-screen text in Vietnamese; script and subtitles from vi/, D-048)
def tr(en, vi): return vi if VI else en
IMG = lambda n: Image.open(os.path.join(VID, 'images', n)).convert('RGB')
SW = IMG('VA-01_dong-son-short-sword-2000.139-1.jpg')            # 4000 x 2627, handle on the left, blade on the right
OLD = IMG('VA-02_dong-son-short-sword-2000.139-2.jpg')           # 1676 x 1248, black and white archive photograph of the same sword
CN = IMG('VA-06_chinese-sword-met-25653-1.jpg')                  # 4000 x 2250, Chinese sword, Met 12.37.145
MAP = IMG('VA-03_map-thanh-hoa_vi.jpg' if VI else 'VA-03_map-thanh-hoa.jpg')   # Natural Earth coast and land; the Thanh Hoa line is drawn only against Vietnamese provinces (D-022: no national border)
MAP_W = IMG('VA-03_map-thanh-hoa_wide_vi.jpg' if VI else 'VA-03_map-thanh-hoa_wide.jpg')
DRUM = IMG('VA-08_dong-son-miniature-drum-met-2000.284.57.jpg')   # 3402 x 2560, another Dong Son bronze of the Met (2000.284.57)
for _i in (SW, OLD, CN, DRUM): _i.orient_from_wide = True
SW.bg = (140, 137, 138)       # the frame around a wide view takes the colour of the photograph's own backdrop (owner, 2026-11-11)
OLD.bg = (243, 243, 243)

SRC_01 = tr('Image: The Metropolitan Museum of Art · 2000.139', 'Ảnh: The Metropolitan Museum of Art · 2000.139')
SRC_02 = tr('Image: The Metropolitan Museum of Art · 2000.139 (archive photo)', 'Ảnh: The Metropolitan Museum of Art · 2000.139 (ảnh tư liệu)')
SRC_08 = tr('Image: The Metropolitan Museum of Art · 2000.284.57', 'Ảnh: The Metropolitan Museum of Art · 2000.284.57')
SRC_06 = tr('Image: The Metropolitan Museum of Art · 12.37.145', 'Ảnh: The Metropolitan Museum of Art · 12.37.145')
TITLE_Y = 380

# camera boxes on SW (the handle with its circles is at the left end; the guard is near x 1500; the blade runs to x 3860)
H_WIDE = (900, 1430, 1900)                  # the whole handle and the guard
H_CLOSE = (560, 1420, 1100)                 # the circles at the end of the handle
H_CLOSE2 = (620, 1420, 900)
B_TIP = (3100, 1380, 1700)                  # the rusted blade
B_MID = (1900, 1480, 1700)
def go(img, keys, t): return R.rgba(R.move(img, keys, t))
_SCRIM = {}
def _scrim(fr, k=0.55):
    """A soft dark gradient behind the source line (top) and the subtitles (bottom) on bright photographs, so that the white text stays legible (CH-9 item 7, TX-7)."""
    if k not in _SCRIM:
        g = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
        for y in range(0, 330): d_.line([(0, y), (R.W, y)], fill=(14, 18, 22, int(255 * k * (1 - y / 330.0) ** 1.4)))
        for y in range(1180, 1700): d_.line([(0, y), (R.W, y)], fill=(14, 18, 22, int(255 * k * min(1.0, (y - 1180) / 160.0) * (1 - (y - 1180) / 520.0) ** 1.0)))
        _SCRIM[k] = g
    fr.alpha_composite(_SCRIM[k]); return fr

def sc1(vo, d):
    """The whole sword first (owner, 2026-11-11: the viewer must see which object it is), held for the first sentence, then the camera goes in to the handle."""
    t_l = R.at(vo, d, tr('Look at the handle', 'Hãy nhìn vào chuôi'))
    K = [(0, R.wide(SW)), (t_l - 0.3, R.wide(SW, 0.05)), (t_l + 1.7, H_WIDE), (t_l + 3.2, H_CLOSE), (d, H_CLOSE2)]
    R.sound('whoosh', t_l - 0.1, 1.6)
    def f(t):
        fr = go(SW, K, t)
        R.put(fr, R.text(tr('LOOK AT THE HANDLE', 'NHÌN VÀO CHUÔI'), 'title', cy=TITLE_Y), R.fade(t, t_l, d + 1))
        R.put(fr, R.text(tr('Real museum photograph · The Metropolitan Museum of Art · 2000.139',
                            'Ảnh bảo tàng thật · The Metropolitan Museum of Art · 2000.139'), 'credit'), R.fade(t, 0.2, d + 1))   # CH-9: one source line, first seconds
        return fr
    return f

def sc2(vo, d):
    t_h = R.at(vo, d, tr('Its slender handle', 'Chuôi thon'))
    Ka = [(0, B_TIP), (t_h, B_MID)]; Kb = [(t_h - 0.4, H_WIDE), (d, (800, 1440, 1500))]                  # shot 1: the blade; shot 2: the handle (a cut every few seconds, owner 2026-11-11)
    R.sound('tick', 0.4); R.sound('tick', t_h)
    def f(t):
        fr = R.crossfade(lambda tt: go(SW, Ka, tt), lambda tt: go(SW, Kb, tt), t, t_h - 0.3, 0.5)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('IRON BLADE', 'LƯỠI SẮT'), 'note', cy=1215, size=44), R.fade(t, 0.4, t_h - 0.1))
        R.put(fr, R.text(tr('BRONZE HANDLE', 'CHUÔI ĐỒNG'), 'note', cy=1215, size=44), R.fade(t, t_h, d + 1)); return fr
    return f

D_WIDE, D_BAND, D_BAND2 = (1000, 1250, 2300), (1750, 1680, 1000), (1000, 950, 1000)   # the miniature drum: whole, the lower band of linked circles, the upper band
def sc3(vo, d):
    t_o = R.at(vo, d, tr('appears on other', 'còn xuất hiện trên'))
    t_u = R.at(vo, d, tr('in the museum', 'theo lời bảo tàng'))
    K = [(0, (1450, 420, 900)), (t_o - 0.2, (1390, 330, 600))]; Kd = [(t_o - 0.4, D_WIDE), (t_o + 1.2, D_BAND), (t_u - 0.3, D_BAND2)]; K2 = [(t_u - 0.4, H_CLOSE2), (d, H_CLOSE)]   # shot 1: the handle end in the archive photograph (a different look from the colour photograph just before)
    R.sound('chime', max(0.5, t_u - 0.2)); R.sound('whoosh', t_o - 0.3, 1.0)
    def f(t):
        a = lambda tt: go(OLD, K, tt); b = lambda tt: go(DRUM, Kd, tt); c = lambda tt: go(SW, K2, tt)
        fr = R.crossfade(lambda tt: R.crossfade(a, b, tt, t_o - 0.3, 0.5), c, t, t_u - 0.4, 0.5)
        _scrim(fr, 0.5)
        R.put(fr, R.text(SRC_02, 'credit'), R.fade(t, 0.2, t_o - 0.6, 0.2))                 # the source line follows the picture: never two at once
        R.put(fr, R.text(SRC_08, 'credit'), R.fade(t, t_o - 0.1, t_u - 0.5, 0.2))
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, t_u - 0.2, d + 1, 0.2))
        R.put(fr, R.text(tr('THE MET: “LINKED SPIRAL MOTIFS”', 'MET: “HOA VĂN XOẮN ỐC NỐI NHAU”'), 'note', cy=1215, size=40), R.fade(t, 0.4, t_o - 0.4))
        R.put(fr, R.text(tr('ANOTHER DONG SON BRONZE · THE MET', 'MỘT ĐỒ ĐỒNG ĐÔNG SƠN KHÁC · MET'), 'note', cy=1215, size=40), R.fade(t, t_o - 0.2, t_u - 0.4))
        R.put(fr, R.text(tr('THE MET: “UP TO THIS POINT, UNPRECEDENTED”', 'MET: “CHO ĐẾN NAY, CHƯA TỪNG CÓ TIỀN LỆ”'), 'note', cy=1215, size=40), R.fade(t, t_u, d + 1)); return fr
    return f

def sc4(vo, d):
    t_s = R.at(vo, d, tr('This sword is said', 'Thanh kiếm này được cho là'))
    Kw = [(0, R.wide(MAP_W)), (t_s, R.wide(MAP_W, 0.05))]; Km = [(t_s - 0.6, R.wide(MAP)), (d, R.wide(MAP, 0.05))]
    R.sound('whoosh', 0.1, 1.2); R.sound('tick', t_s)
    def f(t):
        fr = R.crossfade(lambda tt: go(MAP_W, Kw, tt), lambda tt: go(MAP, Km, tt), t, t_s - 0.5, 0.7)
        R.put(fr, R.text(tr('Map: Natural Earth', 'Bản đồ: Natural Earth'), 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('SAID TO COME FROM: THANH HOA', 'ĐƯỢC CHO LÀ TỪ THANH HÓA'), 'note', cy=1215, size=40), R.fade(t, t_s, d + 1))
        R.put(fr, R.text(tr('(THE MET)', '(THEO MET)'), 'note', cy=1268, size=40), R.fade(t, t_s, d + 1)); return fr
    return f

def sc5(vo, d):
    t_n = R.at(vo, d, tr('nineteenth century', 'thế kỷ mười chín'))
    Ka = [(0, (1380, 420, 900)), (t_n - 0.5, (1100, 560, 900))]; Kb = [(t_n - 0.7, R.wide(OLD)), (d, R.wide(OLD, 0.05))]   # shot 1: the handle; shot 2: the whole sword while the 19th century is named
    R.sound('tick', 0.4); R.sound('whoosh', t_n - 0.4, 1.0)
    def f(t):
        fr = R.crossfade(lambda tt: go(OLD, Ka, tt), lambda tt: go(OLD, Kb, tt), t, t_n - 0.6, 0.6)
        _scrim(fr, 0.6)
        R.put(fr, R.text(SRC_02, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('ARCHIVE PHOTO OF THIS SWORD · THE MET', 'ẢNH TƯ LIỆU CỦA CHÍNH THANH KIẾM NÀY · MET'), 'note', cy=1215, size=40), R.fade(t, 0.4, t_n - 0.6))
        R.put(fr, R.text(tr('SIMILAR SWORDS STILL USED IN THE 1800s (NOT SHOWN)', 'KIẾM TƯƠNG TỰ VẪN ĐƯỢC DÙNG THẾ KỶ 19 (KHÔNG CÓ ẢNH)'), 'note', cy=1215, size=40), R.fade(t, t_n - 0.5, d + 1)); return fr
    return f

def _timeline(t, d):
    """VA-11: an original graphic: this sword (ca. 5th–2nd c. BCE) and "similar swords still in use" (19th c.), joined by one line; dates are the Met's, no scale is implied."""
    fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); dr = ImageDraw.Draw(fr); a = R.ease(t / 0.4)
    x, y0, y1 = 300, 560, 1150; col = R.GOLD + (int(255 * a),)
    n = R.ease((t - 0.3) / 1.5); yy = y0 + (y1 - y0) * n
    dr.line([(x, y0), (x, yy)], fill=col, width=8)
    for yv, lit in ((y0, 1.0), (y1, R.ease((t - 1.5) / 0.5))):
        dr.ellipse([x - 22, yv - 22, x + 22, yv + 22], fill=R.GOLD + (int(255 * a * lit),))
    f1, f2 = ImageFont.truetype(R.BOLD(), 48), ImageFont.truetype(R.REG(), 40)
    dr.text((x + 60, y0 - 34), tr('ca. 5th–2nd c. BCE', 'khoảng TK 5–2 TCN'), font=f1, fill=R.WHITE + (int(255 * a),), anchor='lm')
    dr.text((x + 60, y0 + 24), tr('THIS SWORD (THE MET)', 'THANH KIẾM NÀY (MET)'), font=f2, fill=R.CARD + (int(255 * a),), anchor='lm')
    b = R.ease((t - 1.5) / 0.5)
    dr.text((x + 60, y1 - 34), tr('19th century', 'thế kỷ 19'), font=f1, fill=R.WHITE + (int(255 * b),), anchor='lm')
    dr.text((x + 60, y1 + 24), tr('SIMILAR SWORDS STILL IN USE', 'KIẾM TƯƠNG TỰ VẪN ĐƯỢC DÙNG'), font=f2, fill=R.CARD + (int(255 * b),), anchor='lm')
    dr.text((x + 60, y1 + 70), tr('(THE MET, NOT SHOWN)', '(THEO MET, KHÔNG CÓ ẢNH)'), font=f2, fill=R.CARD + (int(255 * b),), anchor='lm')
    c = R.ease((t - 1.9) / 0.5)
    dr.text((x + 90, (y0 + y1) // 2 - 30), tr('2,000+', '2.000+'), font=ImageFont.truetype(R.BOLD(), 92), fill=R.GOLD + (int(255 * c),), anchor='lm')
    dr.text((x + 90, (y0 + y1) // 2 + 50), tr('YEARS (THE MET)', 'NĂM (THEO MET)'), font=f2, fill=R.WHITE + (int(255 * c),), anchor='lm')
    return fr

def _push(fr, u, k0=0.04):
    k = 1 + k0 * R.ease(u); im = fr.resize((int(R.W * k), int(R.H * k)), Image.LANCZOS); l, tp = (im.width - R.W) // 2, (im.height - R.H) // 2
    return im.crop((l, tp, l + R.W, tp + R.H))

def sc6(vo, d):
    t_g = max(2.4, d * 0.3)
    K = [(0, R.wide(SW)), (t_g, R.wide(SW, 0.05))]
    R.sound('chime', 0.4); R.sound('tick', t_g + 0.6); R.sound('tick', t_g + 1.8)
    def f(t):
        fr = R.crossfade(lambda tt: go(SW, K, tt), lambda tt: _push(_timeline(max(0.0, tt - t_g), d), (tt - t_g) / max(1.0, d - t_g)), t, t_g - 0.3, 0.6)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, t_g - 0.2))
        R.put(fr, R.text(tr('Original graphic · dates: The Metropolitan Museum of Art', 'Đồ họa tự làm · niên đại: The Metropolitan Museum of Art'), 'credit'), R.fade(t, t_g, d + 1))
        return fr
    return f

# SC-7: two tiles of the same size, the same pixels per centimetre, each photograph untouched (the object is never cut out or retouched; only the
# flat museum backdrop is extended to the tile, SH-3). Native scale: the sword of VA-01 spans 3680 px for 61 cm, the sword of VA-06 spans 3540 px for 46.7 cm.
TILE_W, TILE_H = 1000, 330
S1 = TILE_W / 3850.0                                           # tile pixels per source pixel of VA-01
S6 = S1 * (3680 / 61.0) / (3540 / 46.7)                        # the same tile pixels per centimetre for VA-06
def _tile(img, s, cx, cy, bg):      # 40 px of the museum backdrop on each side, so the photograph can drift inside its window
    t = Image.new('RGB', (TILE_W + 80, TILE_H), bg); sc_ = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    t.paste(sc_, (int(TILE_W / 2 + 40 - cx * s), int(TILE_H / 2 - cy * s))); return t.convert('RGBA')
T_SW = _tile(SW, S1, 2030, 1405, (145, 142, 144))
T_CN = _tile(CN, S6, 1930, 1125, (237, 236, 235))
def _compare(t, d, a):
    """Both photographs drift by the same distance in opposite directions (equal motion for both, SH-3); visible from the first frame."""
    fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); u = R.ease(t / max(1.0, d)); dx = int(36 * (u - 0.5) * 2)
    lay = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); x0 = (R.W - TILE_W) // 2
    for tile, y, sgn in ((T_SW, 470, -1), (T_CN, 935, 1)):
        lay.alpha_composite(tile.crop((40 + sgn * dx, 0, 40 + sgn * dx + TILE_W, tile.height)), (x0, y))
    R.put(fr, lay, a); return fr

def sc7(vo, d):
    t_q = R.at(vo, d, tr('If you had to', 'Nếu chỉ được'))
    R.sound('whoosh', 0.2, 1.4); R.sound('tick', 1.6)
    def f(t):
        fr = _compare(t, d, 1.0)
        a = R.fade(t, 1.6, d + 1)                                           # both swords, both labels and both source lines appear together (SH-3)
        R.put(fr, R.text(tr('THE MET · VIETNAMESE · ca. 5th–2nd c. BCE · L 61 cm', 'MET · VIỆT NAM · khoảng TK 5–2 TCN · DÀI 61 cm'), 'note', cy=430, size=40), a)
        R.put(fr, R.text(SRC_01, 'note', cy=830, size=40), a)
        R.put(fr, R.text(tr('THE MET · CHINESE · 5th–4th c. BCE · L 46.7 cm', 'MET · TRUNG QUỐC · TK 5–4 TCN · DÀI 46,7 cm'), 'note', cy=900, size=40), a)
        R.put(fr, R.text(SRC_06, 'note', cy=1295, size=40), a); return fr
    return f

def _end_card():
    """CH-9 / D-033 / CH-13: the object's record, the sources of the picture and of the words, the follow line and the commitment of the channel."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([70, 360, 1010, 1260], radius=20, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    rows = ([('SHORT SWORD', R.BOLD(), 52, R.GOLD), ('Bronze, iron · L 61 cm', R.BOLD(), 40, R.WHITE),
             ('Vietnamese, ca. 5th–2nd century BCE', R.REG(), 40, R.CARD), ('The Metropolitan Museum of Art · 2000.139', R.REG(), 40, R.CARD),
             ('Image: Public Domain · Card: original graphic', R.REG(), 40, R.CARD), None,
             ('Script & fact-check: Objects of Asia team', R.REG(), 40, R.GOLD), ('Narration: AI voice', R.REG(), 40, R.CARD), None,
             ('Follow Objects of Asia', R.BOLD(), 46, R.WHITE), None,
             ('We would rather leave a question', R.REG(), 40, R.CARD), ('unanswered than give an answer', R.REG(), 40, R.CARD), ('the evidence cannot support.', R.REG(), 40, R.CARD)] if not VI else
            [('ĐOẢN KIẾM', R.BOLD(), 52, R.GOLD), ('Đồng, sắt · dài 61 cm', R.BOLD(), 40, R.WHITE),
             ('Việt Nam, khoảng TK 5–2 TCN', R.REG(), 40, R.CARD), ('The Metropolitan Museum of Art · 2000.139', R.REG(), 40, R.CARD),
             ('Ảnh: miền công cộng · Thẻ: đồ họa tự làm', R.REG(), 40, R.CARD), None,
             ('Kịch bản & kiểm chứng: Objects of Asia', R.REG(), 40, R.GOLD), ('Giọng đọc: AI', R.REG(), 40, R.CARD), None,
             ('Follow Objects of Asia', R.BOLD(), 46, R.WHITE), None,
             ('Thà để ngỏ một câu hỏi còn hơn', R.REG(), 40, R.CARD), ('đưa ra câu trả lời mà bằng chứng', R.REG(), 40, R.CARD), ('không bảo vệ được.', R.REG(), 40, R.CARD)])
    y = 400
    for r in rows:
        if r is None: dr.line([(150, y + 6), (930, y + 6)], fill=R.CARD_LINE + (180,), width=2); y += 26; continue
        txt, fn, size, col = r; dr.text((540, y), txt, font=ImageFont.truetype(fn, size), fill=col + (255,), anchor='mt'); y += size + 20
    return L
END_CARD = _end_card()

def sc8(vo, d):
    t_card = d - 4.0
    K = [(0, R.wide(SW)), (d, R.wide(SW, 0.05))]
    R.sound('card', max(0.5, t_card - 0.1)); R.sound('linger', t_card, 4.0)    # CH-11 (owner, 2026-11-11): SFX-07 under the last 4 s of every AMN-8 video
    def f(t):
        fr = R.crossfade(lambda tt: go(SW, K, tt), lambda tt: END_CARD.copy(), t, t_card - 0.3, 0.5)
        if t < t_card - 0.3: R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, t_card - 0.2))
        return fr
    return f

SEGMENTS = {1: (8, sc1, 'sc1.mp4'), 2: (12, sc2, 'sc2.mp4'), 3: (14, sc3, 'sc3.mp4'), 4: (13, sc4, 'sc4.mp4'), 5: (14, sc5, 'sc5.mp4'),
            6: (11, sc6, 'sc6.mp4'), 7: (14, sc7, 'sc7.mp4'), 8: (12, sc8, 'sc8.mp4')}
if __name__ == '__main__':
    R.run(os.path.join(VID, 'vi') if VI else VID, SEGMENTS, sys.argv[1], sys.argv[2:])
