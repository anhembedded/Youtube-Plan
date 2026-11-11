#!/usr/bin/env python3
"""Vietnamese track edit of AMN-8 video 02, Arrival of the 'Southern Barbarians' (D-048, vi/).

Reuses camera paths, high-resolution SCREEN (with CS-007 face protection and AX-12
planes), scale geometry, and SFX schedule from examples/amn8-02/segments.py; swaps all
on-screen texts, R.at() speech anchors, and >= 40 px end card to Vietnamese.

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> [HIRES=<6800 px JPEG>] \
  python .agents/skills/produce-video/examples/amn8-02/segments_vi.py <out_dir> [check | stills N.. | srt=... voice=... final=<name.mp4> tail=4]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
sys.path.insert(0, os.path.dirname(__file__))
import segments as S
import render_lib as R

VID_VI = os.path.join(S.VID, 'vi')
CREDIT_REAL_VI = 'Ảnh chụp bảo tàng thật · The Cleveland Museum of Art'

def sc1_vi(vo, d):
    def f(t):
        fr = R.rgba(R.move(S.SCREEN, [(0, S.INTRO_START), (d, S.INTRO_END)], t))
        R.put(fr, R.text("TÌM NGƯỜI 'MAN DI'", 'title', cy=322), 1.0)
        R.put(fr, R.text(CREDIT_REAL_VI, 'credit'), R.fade(t, 0.0, 3.0))
        return fr
    return f

def sc2_vi(vo, d):
    tp = R.at(vo, d, 'các linh mục áo đen')
    tw = R.at(vo, d, 'Mũ rộng vành')
    tP = R.at(vo, d, 'Họ gần như chắc')
    tm = R.at(vo, d, 'đi cùng là')
    t_pan0 = max(tp - 1.1, 1.2 + 2.2)
    t_pan1 = t_pan0 + 2.0
    K = [(0, S.INTRO_END), (1.2, S.HATS), (t_pan0, S.HATS), (t_pan1, S.PRIESTS_BOX), (d, S.PRIESTS_BOX)]
    R.sound('whoosh', 0.15, 1.5); R.sound('chime', tw - 0.4)
    R.sound('whoosh', t_pan0 + 0.1, 1.4); R.sound('chime', tP - 0.4)
    def f(t):
        fr = S.go(K, t)
        R.spot(fr, S.SPOT_HATS, R.fade(t, tw - 0.2, t_pan0 + 0.2, 0.4))
        R.spot(fr, S.SPOT_PRIESTS, R.fade(t, t_pan1, d - 0.6, 0.4))
        R.put(fr, R.text('GẦN NHƯ CHẮC LÀ NGƯỜI BỒ ĐÀO NHA', 'title', cy=R.TITLE_LOW_CY), R.fade(t, tP, tm))
        return fr
    return f

def sc3_vi(vo, d):
    K = [(0, S.LOWER_WIDE), (0.6, S.LOWER_WIDE), (2.6, S.SHIP_LOW), (4.4, S.SHIP_LOW), (d - 1.5, S.SHIP_MAST), (d, S.SHIP_MAST)]
    R.sound('whoosh', 0.6, 1.8); R.sound('sea', 1.2, d - 1.2)
    def f(t):
        fr = S.go(K, t)
        R.put(fr, R.text("NANBAN: 'MAN DI PHƯƠNG NAM'", 'title'), R.fade(t, R.at(vo, d, 'từ tiếng Nhật'), d + 1))
        return fr
    return f

def sc10_vi(vo, d):
    t300 = R.at(vo, d, 'hơn ba trăm')
    sw = 640; sh = int(sw * 146.7 / 337.2); x0 = 110; base = 880 + sh // 2
    small = S.TOP.resize((sw, sh), Image.LANCZOS)
    def f(t):
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,))
        a = R.ease(t / 0.6)
        fr.paste(small, (x0, base - sh)); dr = ImageDraw.Draw(fr)
        ph = int(sh * 170 / 146.7); fx = x0 + sw + 115
        S.figure(dr, fx, base, ph, R.ease((t - 0.8) / 0.6))
        R.mark((fx - 60, base - ph, fx + 60, base), 'scale figure')
        col = R.GOLD + (int(255 * a),)
        dr.line([(x0, base + 28), (x0 + sw, base + 28)], fill=col, width=4)
        dr.line([(x0 - 24, base - sh), (x0 - 24, base)], fill=col, width=4)
        dr.line([(x0 - 32, base - sh), (x0 - 16, base - sh)], fill=col, width=4)
        dr.line([(x0 - 32, base), (x0 - 16, base)], fill=col, width=4)
        R.put(fr, R.text('MỖI TẤM: RỘNG 3,37 M × CAO 1,47 M', 'title'), R.fade(t, 0.2, t300))
        R.put(fr, R.text('HƠN 300 NHÂN VẬT (CANON)', 'title'), R.fade(t, t300, d + 1))
        lab = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
        dl = ImageDraw.Draw(lab); f_dim = ImageFont.truetype(R.REG(), 32)
        dl.text((x0 + sw / 2, base + 46), 'RỘNG 3,372 M · CAO 1,467 M', font=f_dim, fill=(222, 180, 90, 240), anchor='mt')
        dl.text((fx, base + 46), 'NGƯỜI ≈ 1,7 M', font=f_dim, fill=(255, 255, 255, 235), anchor='mt')
        dl.text((fx, base + 88), 'ĐỂ SO CỠ', font=f_dim, fill=(255, 255, 255, 235), anchor='mt')
        R.put(fr, lab, R.fade(t, 0.6, d + 1))
        return fr
    return f

def sc4_vi(vo, d):
    tw, tb = R.at(vo, d, 'gương mặt Nhật'), R.at(vo, d, 'người trên ban công')
    END = (1800, 300, 1150)
    R.sound('whoosh', 0.1, 1.8); R.sound('chime', tw - 0.4)
    t_arr = tw + 0.4
    K = [(0, S.UPPER_WIDE_C), (t_arr, S.WIN_A), (tb - 0.6, S.WIN_B), (tb + 1.6, END), (d, END)]
    def f(t): return R.spot(S.go(K, t), S.SPOT_WINDOWS, R.fade(t, tw - 0.1, tb - 0.3, 0.4))
    return f

def sc9_vi(vo, d):
    ta, tw_ = R.at(vo, d, 'người đến'), R.at(vo, d, 'và người xem')
    K = [(0, S.MEETING_FRAME), (d, (1140, 840, 1640))]
    R.sound('tick', 0.0); R.sound('chime', ta - 0.4); R.sound('chime', tw_ - 0.4)
    def f(t):
        fr = S.go(K, t)
        L = dict(dim=0.52, pad=40, soft=48)
        R.spot(fr, S.SPOT_HATS, R.fade(t, ta - 0.4, tw_ - 0.1, 0.35), **L)
        R.spot(fr, S.SPOT_WINDOWS, R.fade(t, tw_ - 0.1, tw_ + 2.5, 0.45), **L)
        R.put(fr, R.text('NGƯỜI ĐẾN', 'title', cy=S.TOP_CY), R.fade(t, ta - 0.4, tw_ - 0.1, 0.25))
        R.put(fr, R.text('NGƯỜI ĐỨNG XEM', 'title', cy=S.TOP_CY), R.fade(t, tw_ - 0.1, d + 1, 0.25))
        return fr
    return f

def sc5_vi(vo, d):
    ts = R.at(vo, d, 'Nhiều người Nhật')
    t_arr = ts + 0.3; t_xf = d - 2.2
    K = [(0, S.UPPER_WIDE_B), (0.6, S.UPPER_WIDE_B), (t_arr, S.HATS), (d, S.HATS)]
    R.sound('tick', 0.0); R.sound('whoosh', 0.6, 1.6)
    def f(t):
        def _close(tt):
            im = S.go(K, tt); R.spot(im, S.SPOT_HATS, R.fade(tt, t_arr - 0.1, t_xf, 0.4)); return im
        def _glide(tt):
            return S.glide_150(tt, d - t_xf, start_x=1300, end_x=1800)
        fr = R.crossfade(_close, _glide, t, t_xf, 0.5)
        R.put(fr, R.text('TRỞ THÀNH MỐT', 'title', cy=S.TOP_CY), R.fade(t, 0.2, 1.2))
        R.put(fr, R.text('MỐT ĐỒ BỒ ĐÀO NHA', 'title', cy=380), R.fade(t, t_arr - 0.1, t_xf))
        R.put(fr, R.text('V&A · SHERMAN E. LEE, 1961', 'credit'), R.fade(t, 0.3, d + 1))
        return fr
    return f

def sc6_vi(vo, d):
    t41 = R.at(vo, d, 'một nghìn sáu trăm bốn mươi mốt')
    tb = R.at(vo, d, 'bị cấm')
    c = R.Clip(os.path.join(S.VID, 'clips', 'VA-04_map-dejima.mp4'))
    K = [(0, S.LOWER_WIDE), (0.3, S.LOWER_WIDE), (2.4, S.SHIP_LOW), (t41, S.SHIP_LOW)]
    R.sound('whoosh', 0.3, 1.6); R.sound('sea', 0.6, t41 - 0.6, db=-3); R.sound('tick', t41)
    def f(t):
        if t < t41:
            fr = R.move(S.SCREEN, K, t); g = R.ease((t - tb) / 1.0)
            if g > 0: fr = ImageEnhance.Brightness(fr).enhance(1 - 0.22 * g)
            fr = R.rgba(fr); R.put(fr, R.text('TỪ 1639: CẤM NGƯỜI BỒ ĐÀO NHA', 'title'), R.fade(t, 1.4, t41))
        else:
            fr = R.rgba(c.next()); R.put(fr, R.text('TỪ 1641: CHỈ NGƯỜI HÀ LAN TẠI DEJIMA', 'title'), R.fade(t, t41 + 0.2, d + 1))
        return fr
    return f

def sc7_vi(vo, d):
    def f(t):
        fr = S.glide_150(t, d, start_x=1200, end_x=2200)
        R.put(fr, R.text('SƯU TẬP NAGASAKI → … → TOKYO → CLEVELAND, 1960', 'title', cy=240), R.fade(t, 0.3, d + 1))
        return fr
    return f

def sc8_vi(vo, d):
    t25, tk, tn = R.at(vo, d, 'Năm hai nghìn'), R.at(vo, d, 'nghệ nhân Kyoto'), R.at(vo, d, 'rồi bản sao')
    K_orig = [(0, S.UPPER_WIDE_A), (tk + 0.5, S.UPPER_WIDE_B)]
    K_gold = [(0, S.GOLD_A), (tn - tk + 0.5, S.GOLD_B)]
    R.sound('tick', 0.0); R.sound('tick', t25); R.sound('whoosh', tk, 1.2); R.sound('tick', tn)
    def f(t):
        def _nagasaki_glide(tt): return S.glide_150(tt, d - tn, start_x=1850, end_x=1450)
        if t < tn:
            fr = R.crossfade(lambda tt: S.go(K_orig, tt), lambda tt: S.go(K_gold, tt - tk), t, tk, 0.45)
        else:
            fr = R.crossfade(lambda tt: S.go(K_gold, tt - tk), _nagasaki_glide, t, tn, 0.45)
        R.put(fr, R.text('BẢN GỐC · CLEVELAND', 'title', cy=S.TOP_CY), R.fade(t, 0.2, t25))
        R.put(fr, R.text('2025: BẢN SAO ĐỘ PHÂN GIẢI CAO', 'title', cy=408), R.fade(t, t25, tk))
        R.put(fr, R.text('THẾP VÀNG TẠI KYOTO', 'title', cy=412), R.fade(t, tk + 0.2, tn))
        R.put(fr, R.text('BẢN SAO: NAGASAKI', 'title', cy=317), R.fade(t, tn + 0.2, d + 1))
        R.put(fr, R.text('Trong hình: bản gốc khoảng năm 1600 tại Cleveland', 'credit'), R.fade(t, t25, d + 1))
        return fr
    return f

def card_layer_vi():
    """CH-9 / PO-1 / D-048 Vietnamese end card: >= 40 px above y=1300, two layers separated by rule."""
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([65, 650, R.W - 65, 1255], radius=20, fill=(18, 22, 26, 240), outline=R.GOLD + (255,), width=3)
    dr.text((R.W / 2, 710), 'NGƯỜI PHƯƠNG NAM XA LẠ ĐẾN', font=ImageFont.truetype(R.BOLD(), 46), fill=R.GOLD + (255,), anchor='mm')
    dr.text((R.W / 2, 772), 'Arrival of the "Southern Barbarians"', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (245,), anchor='mm')
    dr.text((R.W / 2, 838), 'Nhật Bản · Thời Momoyama · Khoảng 1600', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((R.W / 2, 900), 'Bình phong 6 tấm · Mực, màu, vàng trên giấy', font=ImageFont.truetype(R.REG(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((R.W / 2, 962), 'Mỗi tấm: 146,7 × 337,2 cm (cao × rộng)', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (245,), anchor='mm')
    dr.text((R.W / 2, 1026), 'The Cleveland Museum of Art · 1960.193', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.line([(125, 1072), (R.W - 125, 1072)], fill=R.CARD_LINE + (180,), width=2)
    dr.text((R.W / 2, 1122), 'Nghiên cứu & biên tập: Objects of Asia', font=ImageFont.truetype(R.BOLD(), 40), fill=R.GOLD + (255,), anchor='mm')
    voice_line = 'Giọng đọc: Tự thu âm' if os.environ.get('VI_VOICE') == 'human' else 'Giọng đọc: AI'
    dr.text((R.W / 2, 1188), voice_line, font=ImageFont.truetype(R.BOLD(), 40), fill=R.CARD + (255,), anchor='mm')
    return L

def sc11_vi(vo, d):
    CL = card_layer_vi()
    t_card = d - 4.0
    tw = R.at(vo, d, 'tìm cả những người đang đứng xem')
    tf = R.at(vo, d, 'Những gương mặt nơi khung cửa')
    K = [(0, S.UPPER_WIDE_C), (0.5, S.UPPER_WIDE_C), (tw + 0.4, S.WIN_CLOSE), (d, S.WIN_CLOSE)]
    R.sound('tick', 0.0); R.sound('whoosh', 0.5, 1.5); R.sound('chime', tf - 0.4); R.sound('linger', t_card, 3.9)
    def f(t):
        def _win(tt):
            im = S.go(K, tt); R.spot(im, S.SPOT_WINDOWS, R.fade(tt, tf, t_card, 0.4)); return im
        def _card_bg(tt):
            return S.glide_150(tt, 4.0, start_x=1500, end_x=1700)
        fr = R.crossfade(_win, _card_bg, t, t_card, 0.5)
        R.put(fr, CL, R.fade(t, t_card + 0.5, d + 1))
        return fr
    return f

SEGMENTS_VI = {
    1: (6.7, sc1_vi, 'sc1.mp4'), 2: (10.2, sc2_vi, 'sc2.mp4'), 3: (12.2, sc3_vi, 'sc3.mp4'),
    10: (9.0, sc10_vi, 'sc10.mp4'), 4: (12.8, sc4_vi, 'sc4.mp4'), 9: (8.2, sc9_vi, 'sc9.mp4'),
    5: (9.9, sc5_vi, 'sc5.mp4'), 6: (17.5, sc6_vi, 'sc6.mp4'), 7: (12.2, sc7_vi, 'sc7.mp4'),
    8: (12.5, sc8_vi, 'sc8.mp4'), 11: (15.7, sc11_vi, 'sc11.mp4'),
}

if __name__ == '__main__':
    R.run(VID_VI, SEGMENTS_VI, sys.argv[1], sys.argv[2:])
