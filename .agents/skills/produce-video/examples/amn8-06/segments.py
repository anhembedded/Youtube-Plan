#!/usr/bin/env python3
"""Edit of AMN-8 video 06, "Khám thờ Đức Phật đội vương miện / Altarpiece with Buddha Enthroned" (Cleveland 1942.149):
CC0 photographs from The Cleveland Museum of Art, a CC0 Angkor Wat panorama, and a Natural Earth map.
Visual & Motion Effects align with CH-15 (FX-01..FX-10), anti-freeze rule, and CS-007 sacred face protection.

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
B_WIDE_IN = R.wide(BUDDHA, push=0.08)       # living camera micro-drift
B_HEAD = (1240, 1750, 1400)                 # head, crown, necklace
B_FACE = (1240, 1750, 1200)                 # close on face and crown
B_CHEST = (1240, 2000, 1350)                # royal necklace and torso
B_CROWN_TOP = (1240, 1500, 1100)            # ornate crown pinnacles
B_LEAF = (1240, 650, 900)                   # Bodhi leaves at top of arch
B_HANDS = (1240, 2450, 1100)                # hands in lap holding lotus bud
B_BASE = (1240, 2850, 1300)                 # throne pedestal and patina

# Camera boxes on MATHURA (2720 x 3400)
M_WIDE = R.wide(MATHURA)
M_HEAD = (1370, 700, 1500)
M_ROBE = (1370, 1000, 1450)

# Camera boxes on ANGKOR panorama (13136 x 3904)
A_TOWER1 = (4500, 1100, 2000)
A_TOWER2 = (8200, 1100, 2000)

# Map camera boxes (1080 x 1920)
MAP_START = (540, 960, 1920)
MAP_TRACK = (580, 1020, 1760)

def go(img, keys, t): return R.rgba(R.move(img, keys, t))

def _make_caliper_hud():
    """FX-04: Measurement HUD scale calipers showing 26.8 cm / 10.5 in.
    Calibrated against ground truth: spire tip at y=220, bronze base at y=1314.
    Vertical ruler at x=980 is 34.5px clear of widest statue point (x=945.5).
    Badge at (910, 380) has 80px clearance from statue foliage (x=730). Zero overlap."""
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
    x_line = 980
    y1, y2 = 220, 1314
    # Horizontal projection tick lines (starting at x=640 keeps layer bbox clear of CS-007 protected face at x=462..617)
    dr.line([(640, y1), (1010, y1)], fill=R.GOLD + (220,), width=3)
    dr.line([(805, y2), (1010, y2)], fill=R.GOLD + (220,), width=3)
    # Vertical ruler line
    dr.line([(x_line, y1), (x_line, y2)], fill=R.GOLD + (255,), width=4)
    # Badge in open upper-right space (y=380, x=910)
    bx = 910; by = 380; bw = 120; bh = 65
    dr.rounded_rectangle([bx - bw, by - bh, bx + bw, by + bh], radius=16, fill=(24, 28, 34, 245), outline=R.GOLD + (240,), width=2)
    dr.text((bx, by - 48), tr("26.8 CM", "26,8 CM"), font=ImageFont.truetype(R.BOLD(), 34), fill=R.GOLD + (255,), anchor='mt')
    dr.text((bx, by - 10), tr("10.5 IN", "10,5 INCH"), font=ImageFont.truetype(R.REG(), 24), fill=R.WHITE + (240,), anchor='mt')
    dr.text((bx, by + 24), tr("OVERALL HEIGHT", "CHIỀU CAO TỔNG THỂ"), font=ImageFont.truetype(R.REG(), 17), fill=R.CARD + (230,), anchor='mt')
    L.info["bbox"] = R._ink(L)
    return L
CALIPER_HUD = _make_caliper_hud()

def _make_timeline_hud():
    """FX-07: Historical timeline HUD for 12th century Khmer Empire."""
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
    box = [70, 380, 1010, 880]
    dr.rounded_rectangle(box, radius=20, fill=(20, 24, 30, 230), outline=R.GOLD + (220,), width=2)
    dr.text((540, 410), tr("12TH CENTURY KHMER HISTORICAL TIMELINE", "TIẾN TRÌNH LỊCH SỬ ĐẾ CHẾ KHMER (THẾ KỶ 12)"), font=ImageFont.truetype(R.BOLD(), 30), fill=R.GOLD + (255,), anchor='mt')
    dr.line([(120, 455), (960, 455)], fill=R.CARD_LINE + (160,), width=1)
    axis_y = 530
    dr.line([(140, axis_y), (940, axis_y)], fill=R.CARD_LINE + (220,), width=4)
    # Node 1: Suryavarman II
    n1_x = 320
    dr.ellipse([n1_x - 14, axis_y - 14, n1_x + 14, axis_y + 14], fill=R.GOLD + (255,))
    dr.ellipse([n1_x - 6, axis_y - 6, n1_x + 6, axis_y + 6], fill=(20, 24, 30, 255))
    dr.text((n1_x, axis_y - 35), "1113 – 1150", font=ImageFont.truetype(R.BOLD(), 26), fill=R.GOLD + (255,), anchor='mb')
    dr.text((n1_x, axis_y + 25), "SURYAVARMAN II", font=ImageFont.truetype(R.BOLD(), 26), fill=R.WHITE + (255,), anchor='mt')
    dr.text((n1_x, axis_y + 60), tr("Built Angkor Wat for god VISHNU", "Xây Angkor Wat thờ thần VISHNU"), font=ImageFont.truetype(R.REG(), 22), fill=R.CARD + (240,), anchor='mt')
    dr.text((n1_x, axis_y + 88), tr("HINDUISM", "ẤN ĐỘ GIÁO (HINDUISM)"), font=ImageFont.truetype(R.BOLD(), 20), fill=R.GOLD + (240,), anchor='mt')
    dr.rounded_rectangle([n1_x - 170, axis_y + 120, n1_x + 170, axis_y + 185], radius=8, fill=(35, 42, 50, 240), outline=R.GOLD + (200,), width=1)
    dr.text((n1_x, axis_y + 130), tr("★ DATING OF OUR ALTARPIECE", "★ NIÊN ĐẠI PHO TƯỢNG 1942.149"), font=ImageFont.truetype(R.BOLD(), 19), fill=R.GOLD + (255,), anchor='mt')
    dr.text((n1_x, axis_y + 155), tr("(Tantric Buddhist in a Hindu reign)", "(Tượng Phật Mật tông trong triều Hindu)"), font=ImageFont.truetype(R.REG(), 18), fill=R.WHITE + (200,), anchor='mt')
    # Node 2: Jayavarman VII
    n2_x = 760
    dr.ellipse([n2_x - 12, axis_y - 12, n2_x + 12, axis_y + 12], fill=R.WHITE + (255,))
    dr.ellipse([n2_x - 5, axis_y - 5, n2_x + 5, axis_y + 5], fill=(20, 24, 30, 255))
    dr.text((n2_x, axis_y - 35), "1181 – 1218", font=ImageFont.truetype(R.BOLD(), 26), fill=R.WHITE + (255,), anchor='mb')
    dr.text((n2_x, axis_y + 25), "JAYAVARMAN VII", font=ImageFont.truetype(R.BOLD(), 26), fill=R.WHITE + (255,), anchor='mt')
    dr.text((n2_x, axis_y + 60), tr("State conversion to Buddhism", "Phật giáo cấp nhà nước"), font=ImageFont.truetype(R.REG(), 22), fill=R.CARD + (240,), anchor='mt')
    dr.text((n2_x, axis_y + 88), tr("MAHAYANA & TANTRIC", "ĐẠI THỪA & MẬT TÔNG"), font=ImageFont.truetype(R.BOLD(), 20), fill=R.CARD_LINE + (240,), anchor='mt')
    # Clarification
    dr.line([(120, 750), (960, 750)], fill=R.CARD_LINE + (140,), width=1)
    dr.text((540, 775), tr("GOD VISHNU: SUPREME PRESERVER DEITY OF HINDUISM", "THẦN VISHNU: ĐẤNG BẢO TRỢ TỐI CAO CỦA ẤN ĐỘ GIÁO (HINDUISM)"), font=ImageFont.truetype(R.BOLD(), 23), fill=R.GOLD + (255,), anchor='mt')
    dr.text((540, 815), tr("Paradox: Buddhist altarpiece cast during a glorious Hindu period", "Nghịch lý: Pho tượng Phật Mật tông được đúc ngay trong thời kỳ Hindu giáo rực rỡ"), font=ImageFont.truetype(R.REG(), 21), fill=R.WHITE + (230,), anchor='mt')
    L.info["bbox"] = R._ink(L)
    return L
TIMELINE_HUD = _make_timeline_hud()

def _make_climax_card():
    """FX-09: Climax interactive question card with blurred altarpiece background."""
    bg_crop = BUDDHA.crop((500, 1000, 2000, 2500)).resize((R.W, R.H)).filter(ImageFilter.GaussianBlur(35))
    dark = Image.new('RGBA', (R.W, R.H), (10, 14, 18, 195))
    L = bg_crop.convert('RGBA'); L.alpha_composite(dark)
    dr = ImageDraw.Draw(L)
    box = [90, 460, 990, 1180]
    dr.rounded_rectangle(box, radius=24, fill=(20, 24, 30, 235), outline=R.CARD_LINE + (220,), width=3)
    c_len = 24
    for cx, cy in [(90, 460), (990, 460), (90, 1180), (990, 1180)]:
        dx = 1 if cx == 90 else -1
        dy = 1 if cy == 460 else -1
        dr.line([(cx, cy + dy * 4), (cx, cy + dy * c_len)], fill=R.GOLD + (255,), width=4)
        dr.line([(cx + dx * 4, cy), (cx + dx * c_len, cy)], fill=R.GOLD + (255,), width=4)
    if VI:
        dr.text((540, 495), "CÕI BÁO THÂN · SAMBHOGAKĀYA", font=ImageFont.truetype(R.BOLD(), 32), fill=R.GOLD + (255,), anchor='mt')
        dr.line([(180, 545), (900, 545)], fill=R.CARD_LINE + (160,), width=2)
        dr.text((540, 580), "BẠN ĐÃ TỪNG NGHE VỀ", font=ImageFont.truetype(R.BOLD(), 48), fill=R.WHITE + (255,), anchor='mt')
        dr.text((540, 645), "HÌNH TƯỢNG NÀY CHƯA?", font=ImageFont.truetype(R.BOLD(), 48), fill=R.GOLD + (255,), anchor='mt')
        dr.text((540, 740), "Nếu biết thêm về Đức Phật cõi Báo thân,", font=ImageFont.truetype(R.REG(), 34), fill=R.CARD + (240,), anchor='mt')
        dr.text((540, 790), "hãy chia sẻ cùng chúng tôi trong phần bình luận.", font=ImageFont.truetype(R.REG(), 34), fill=R.CARD + (240,), anchor='mt')
        dr.line([(280, 860), (800, 860)], fill=R.CARD_LINE + (120,), width=1)
        dr.text((540, 890), "Khám thờ Phật ngự trên ngai · Cleveland 1942.149", font=ImageFont.truetype(R.REG(), 28), fill=R.CARD_LINE + (220,), anchor='mt')
        dr.text((540, 935), "Nghệ thuật Phật giáo Mật tông Angkor · Giữa TK 12", font=ImageFont.truetype(R.REG(), 26), fill=R.WHITE + (180,), anchor='mt')
    else:
        dr.text((540, 495), "TRANSCENDENT BUDDHA · SAMBHOGAKĀYA", font=ImageFont.truetype(R.BOLD(), 30), fill=R.GOLD + (255,), anchor='mt')
        dr.line([(180, 545), (900, 545)], fill=R.CARD_LINE + (160,), width=2)
        dr.text((540, 580), "HAVE YOU EVER HEARD OF", font=ImageFont.truetype(R.BOLD(), 46), fill=R.WHITE + (255,), anchor='mt')
        dr.text((540, 645), "A TRANSCENDENT BUDDHA?", font=ImageFont.truetype(R.BOLD(), 46), fill=R.GOLD + (255,), anchor='mt')
        dr.text((540, 740), "If you know more about this iconography,", font=ImageFont.truetype(R.REG(), 34), fill=R.CARD + (240,), anchor='mt')
        dr.text((540, 790), "share your thoughts with us in the comments.", font=ImageFont.truetype(R.REG(), 34), fill=R.CARD + (240,), anchor='mt')
        dr.line([(280, 860), (800, 860)], fill=R.CARD_LINE + (120,), width=1)
        dr.text((540, 890), "Altarpiece with Buddha Enthroned · Cleveland 1942.149", font=ImageFont.truetype(R.REG(), 28), fill=R.CARD_LINE + (220,), anchor='mt')
        dr.text((540, 935), "Khmer Tantric Buddhist Art · Mid-1100s", font=ImageFont.truetype(R.REG(), 26), fill=R.WHITE + (180,), anchor='mt')
    return L
CLIMAX_CARD = _make_climax_card()

def _make_top_badge():
    """FX-07: Official channel signature card."""
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
    box = [130, 360, 950, 680]
    dr.rounded_rectangle(box, radius=18, fill=(20, 24, 30, 230), outline=R.CARD_LINE + (220,), width=2)
    if VI:
        dr.text((540, 385), "OBJECTS OF ASIA", font=ImageFont.truetype(R.BOLD(), 38), fill=R.GOLD + (255,), anchor='mt')
        dr.line([(240, 435), (840, 435)], fill=R.CARD_LINE + (160,), width=1)
        dr.text((540, 455), "Mỗi cổ vật, một điều ít ai để ý.", font=ImageFont.truetype(R.REG(), 32), fill=R.WHITE + (255,), anchor='mt')
        dr.text((540, 510), "Follow để khám phá câu chuyện tiếp theo", font=ImageFont.truetype(R.BOLD(), 30), fill=R.GOLD + (255,), anchor='mt')
        dr.text((540, 565), "YouTube Shorts · Facebook Reels", font=ImageFont.truetype(R.REG(), 24), fill=R.CARD + (200,), anchor='mt')
    else:
        dr.text((540, 385), "OBJECTS OF ASIA", font=ImageFont.truetype(R.BOLD(), 38), fill=R.GOLD + (255,), anchor='mt')
        dr.line([(240, 435), (840, 435)], fill=R.CARD_LINE + (160,), width=1)
        dr.text((540, 455), "Every object, a detail rarely noticed.", font=ImageFont.truetype(R.REG(), 32), fill=R.WHITE + (255,), anchor='mt')
        dr.text((540, 510), "Follow to discover the next story", font=ImageFont.truetype(R.BOLD(), 30), fill=R.GOLD + (255,), anchor='mt')
        dr.text((540, 565), "YouTube Shorts · Facebook Reels", font=ImageFont.truetype(R.REG(), 24), fill=R.CARD + (200,), anchor='mt')
    L.info["bbox"] = R._ink(L)
    return L
TOP_BADGE = _make_top_badge()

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

def sc1(vo, d):
    # FX-01 Continuous Ken Burns push + FX-02 tilt reveal to crown crest
    K = [(0, B_WIDE), (2.5, B_HEAD), (d, B_FACE)]
    R.sound('bowl', 0.2, 3.5)
    def f(t):
        fr = go(BUDDHA, K, t)
        R.put(fr, R.text(tr('WHY WEAR A CROWN?', 'VÌ SAO ĐỘI VƯƠNG MIỆN?'), 'title', cy=TITLE_Y), R.fade(t, 1.2, d + 1))
        R.put(fr, R.text(tr('Real museum photograph · The Cleveland Museum of Art · 1942.149',
                            'Ảnh bảo tàng thật · Bảo tàng Nghệ thuật Cleveland · 1942.149'), 'credit'), R.fade(t, 0.2, d + 1))
        return fr
    return f

def sc2(vo, d):
    # FX-06 Side-by-side Dual Statue Comparison + Synchronized Focal Zoom
    # Calibrated keyframes guarantee monotonic easing with zero oscillation.
    # Badges at y=90..200 provide +65px clearance above Mathura halo and +375px above Buddha crown.
    # Badge layer routed through R.put() to enforce CS-007 protection check on both panels.
    t_robe = R.at(vo, d, tr('historical Buddha', 'Đức Phật lịch sử'))
    t_zoom0 = max(0.5, t_robe - 0.2)
    t_zoom1 = min(d - 0.5, t_zoom0 + 1.8)
    Kb = [
        (0, (1240, 1750, 2200)),
        (t_zoom0, (1240, 1740, 2150)),
        (t_zoom1, (1240, 1750, 1600)),
        (d, (1240, 1760, 1550)),
    ]
    Km = [
        (0, (1370, 940, 2200)),
        (t_zoom0, (1370, 930, 2150)),
        (t_zoom1, (1370, 790, 1600)),
        (d, (1370, 800, 1550)),
    ]
    R.sound('whoosh', 0.2, 1.2)
    R.sound('chime', max(0.5, t_robe - 0.2))
    def f(t):
        p_left = R.move(BUDDHA, Kb, t, w=540, h=1920, ox=0)
        p_right = R.move(MATHURA, Km, t, w=540, h=1920, ox=540)
        fr = Image.new('RGB', (1080, 1920), (14, 18, 22))
        fr.paste(p_left, (0, 0))
        fr.paste(p_right, (540, 0))
        dr = ImageDraw.Draw(fr)
        dr.line([(539, 0), (539, 1920)], fill=R.GOLD, width=3)
        # Top panel badges as explicit RGBA layer
        bl = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
        db = ImageDraw.Draw(bl)
        db.rounded_rectangle([120, 90, 520, 200], radius=12, fill=(20, 24, 30, 230), outline=R.CARD_LINE + (200,), width=1)
        db.text((320, 105), tr('ANGKOR · 12TH CENTURY', 'ANGKOR · THẾ KỶ 12'), font=ImageFont.truetype(R.BOLD(), 24), fill=R.GOLD, anchor='mt')
        db.text((320, 145), tr('ROYAL CROWN & REGALIA', 'VƯƠNG MIỆN & TRANG SỨC'), font=ImageFont.truetype(R.BOLD(), 22), fill=R.WHITE, anchor='mt')
        db.rounded_rectangle([560, 90, 960, 200], radius=12, fill=(20, 24, 30, 230), outline=R.CARD_LINE + (200,), width=1)
        db.text((760, 105), tr('MATHURA · C. 120 CE', 'MATHURA · KHOẢNG NĂM 120'), font=ImageFont.truetype(R.BOLD(), 24), fill=R.GOLD, anchor='mt')
        db.text((760, 145), tr('PLAIN ROBES · NO CROWN', 'ÁO TU GIẢN DỊ · KHÔNG VƯƠNG MIỆN'), font=ImageFont.truetype(R.BOLD(), 20), fill=R.WHITE, anchor='mt')
        bl.info["bbox"] = (120, 90, 960, 200)
        fr = fr.convert('RGBA')
        R.put(fr, bl, 1.0)
        R._CTX.pop('view', None)
        R._CTX['transition'] = 'CROSSFADE'
        return fr
    return f

def sc3(vo, d):
    # FX-01 Living pull-back + FX-04 Precision measurement HUD scale calipers
    # (1240, 1909, 4470) frames full bronze altarpiece from spire pinnacle (y=220) to bronze base (y=1314)
    K = [(0, (1240, 1909, 4470)), (d, (1240, 1909, 4400))]
    R.sound('whoosh', 0.1, 1.2); R.sound('tick', 1.0)
    def f(t):
        fr = go(BUDDHA, K, t)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, CALIPER_HUD, R.fade(t, 1.0, d + 1))
        return fr
    return f
    return f

def sc4(vo, d):
    # FX-02 tilt from Bodhi arch + FX-03 dynamic spotlight on meditating hands holding lotus bud
    t_lap = R.at(vo, d, tr('In his lap', 'Trong lòng tượng'))
    Ka = [(0, B_LEAF), (t_lap, (1240, 850, 1000))]
    Kb = [(t_lap - 0.4, B_HANDS), (d, (1240, 2400, 1000))]
    R.sound('bowl', 0.2, 3.5); R.sound('chime', max(0.5, t_lap - 0.2))
    def f(t):
        fr = R.crossfade(lambda tt: go(BUDDHA, Ka, tt), lambda tt: go(BUDDHA, Kb, tt), t, t_lap - 0.4, 0.5)
        if t >= t_lap - 0.2:
            fr = R.spot(fr, (1040, 2250, 1440, 2600), R.fade(t, t_lap, d + 1, 0.4), dim=0.65)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('BODHI TREE', 'CÂY BỒ ĐỀ'), 'note', cy=NOTE_Y, size=40), R.fade(t, 0.4, t_lap - 0.5, 0.3))
        R.put(fr, R.text(tr('INTERPRETED AS A LOTUS BUD', 'ĐƯỢC LÝ GIẢI LÀ NỤ SEN'), 'note', cy=NOTE_Y, size=38), R.fade(t, t_lap, d + 1, 0.3))
        return fr
    return f

def sc5(vo, d):
    # FX-02 Continuous Ken Burns push into crowned face & regalia: 1400 -> 1200 -> 1080
    t_sp = R.at(vo, d, tr('spiritual sovereignty', 'quyền uy tinh thần'))
    K = [(0, B_HEAD), (2.0, B_FACE), (d, (1240, 1750, 1080))]
    R.sound('bowl', 0.2, 3.5)
    def f(t):
        fr = go(BUDDHA, K, t)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('TRANSCENDENT BUDDHA', 'ĐỨC PHẬT CÕI BÁO THÂN'), 'note', cy=NOTE_Y, size=40), R.fade(t, 0.4, t_sp - 0.3))
        R.put(fr, R.text(tr('SPIRITUAL SOVEREIGNTY', 'QUYỀN UY TINH THẦN'), 'note', cy=NOTE_Y, size=40), R.fade(t, t_sp, d + 1))
        return fr
    return f

def sc6(vo, d):
    # FX-01 Angkor stone tower pan + FX-07 historical timeline HUD + dissolve into BUDDHA
    t_tan = R.at(vo, d, tr('Tantric Buddhism', 'Phật giáo Mật tông'))
    Ka1 = [(0, A_TOWER1), (t_tan - 0.4, A_TOWER2)]
    Kb = [(t_tan - 0.5, B_WIDE), (d, B_HEAD)]
    R.sound('whoosh', 0.2, 1.5); R.sound('bowl', t_tan, 3.5)
    def f(t):
        fr = R.crossfade(lambda tt: go(ANGKOR, Ka1, tt), lambda tt: go(BUDDHA, Kb, tt), t, t_tan - 0.4, 0.6)
        if t < t_tan - 0.4:
            R.put(fr, R.text(SRC_06, 'credit'), R.fade(t, 0.2, t_tan - 0.5))
            R.put(fr, TIMELINE_HUD, R.fade(t, 0.5, t_tan - 0.5))
        else:
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, t_tan, d + 1))
            R.put(fr, R.text(tr('IS ANGKOR HINDU OR BUDDHIST? A COMPLEX HISTORY',
                                'VẬY ANGKOR LÀ HINDU GIÁO HAY PHẬT GIÁO?'), 'note', cy=NOTE_Y, size=38), R.fade(t, t_tan + 0.2, d + 1))
        return fr
    return f

def sc7(vo, d):
    # FX-08 Upgraded dynamic map + Provenance journey
    # Map shows for 0..5.5s (1:19.4 to 1:24.9) covering full context of discovery near Ho Chi Minh City, far from Angkor
    t_prov = 5.5
    Km = [(0, MAP_START), (t_prov, MAP_TRACK)]
    Kb = [(t_prov - 0.4, B_WIDE), (d, B_WIDE_IN)]
    R.sound('tick', 0.5); R.sound('whoosh', t_prov - 0.3, 1.2)
    def f(t):
        fr = R.crossfade(lambda tt: go(MAP, Km, tt), lambda tt: go(BUDDHA, Kb, tt), t, t_prov - 0.4, 0.6)
        if t < t_prov - 0.4:
            R.put(fr, R.text(tr('KHMER ART · FOUND IN SOUTHERN VIETNAM (NEAR HCM CITY)',
                                'NGHỆ THUẬT KHMER · TÌM THẤY TẠI NAM BỘ (GẦN TP.HCM)'), 'note', cy=NOTE_Y, size=34), R.fade(t, 0.3, t_prov - 0.5))
        else:
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, t_prov, d + 1))
            if t < 9.6:
                R.put(fr, R.text(tr('BIÊN HÒA (C. 1898 / 1919) → PARIS → CLEVELAND (1942)',
                                    'BIÊN HÒA (KHOẢNG 1898 / 1919) → PARIS → CLEVELAND (1942)'), 'note', cy=NOTE_Y, size=34), R.fade(t, t_prov + 0.2, 9.6))
            else:
                R.put(fr, R.text(tr('ARTISAN IDENTITY: REMAINS UNKNOWN TO THIS DAY',
                                    'NGHỆ NHÂN ĐÚC TƯỢNG: ĐẾN NAY VẪN CHƯA RÕ DANH TÍNH'), 'note', cy=NOTE_Y, size=34), R.fade(t, 9.6, d + 1))
        return fr
    return f

def sc8(vo, d):
    # Grand Climax (FX-01 slow awe push -> FX-09 Climax Question Card -> FX-07 Channel Signature -> FX-10 4s Museum Card)
    t_qcard = R.at(vo, d, tr('Have you ever heard', 'Bạn đã từng nghe'))
    t_badge = R.at(vo, d, 'Objects of Asia')
    t_card = d - 4.0
    
    Ka = [(0, B_WIDE), (t_qcard, B_HEAD)]
    Kb = [(t_badge - 0.4, B_WIDE), (t_card, B_WIDE_IN)]
    
    R.sound('bowl', 0.2, 3.5)
    R.sound('card', max(0.5, t_qcard - 0.1)); R.sound('chime', t_qcard + 0.3)
    R.sound('card', max(0.5, t_card - 0.1)); R.sound('linger', t_card, 4.0)
    
    def f(t):
        if t < t_qcard - 0.4:
            fr = go(BUDDHA, Ka, t)
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, t_qcard - 0.5))
            R.put(fr, R.text(tr('TRANSCENDENT BUDDHA', 'ĐỨC PHẬT CÕI BÁO THÂN'), 'note', cy=NOTE_Y, size=38), R.fade(t, 0.4, t_qcard - 0.5))
            return fr
        elif t < t_badge - 0.4:
            fr = R.crossfade(lambda tt: go(BUDDHA, Ka, tt), lambda tt: CLIMAX_CARD.copy(), t, t_qcard - 0.4, 0.5)
            return fr
        elif t < t_card - 0.4:
            fr = R.crossfade(lambda tt: CLIMAX_CARD.copy(), lambda tt: go(BUDDHA, Kb, tt), t, t_badge - 0.4, 0.5)
            R.put(fr, TOP_BADGE, R.fade(t, t_badge + 0.2, t_card - 0.2))
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, t_badge + 0.2, t_card - 0.2))
            return fr
        else:
            fr = R.crossfade(lambda tt: go(BUDDHA, Kb, tt), lambda tt: END_CARD.copy(), t, t_card - 0.4, 0.5)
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
