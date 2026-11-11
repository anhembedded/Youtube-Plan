#!/usr/bin/env python3
"""Vietnamese track edit script of AMN-8 video 03 — Covered Jar (D-048, vi/).

Reuses shared studio-padded images, camera boxes, and helpers from segments.py; adds
Vietnamese-timed P1/P2 fixes (natural motion on SC-2/SC-4, Vietnamese Natural Earth
maps VA-06a/VA-06, tight headroom on SC-3/SC-7, and >= 40 px Vietnamese end card).

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> python .agents/skills/produce-video/examples/amn8-03/segments_vi.py <out_dir> [check | stills N.. | srt=... voice=... final=<name.mp4> tail=4]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import segments as S
import render_lib as R

VID_VI = os.path.join(S.VID, 'vi')
J5_LID0_VI = S.p(1650, 1460, 3550)
J5_LID1_VI = S.p(1650, 1490, 3050)
J1_STAT0_VI = S.J1_STAT
J1_STAT1_VI = S.p(1700, 1840, 5660)

def _split_ming_vs_vn_vi(t, d):
    """50/50 split-screen framed slightly lower to give clear air under the two-line Vietnamese title + note."""
    u = R.ease(min(1.0, max(0.0, t / d)))
    m_ch = R.lerp(6800, 5700, u)
    v_ch = R.lerp(7800, 6600, u)
    left_im = R.cam(S.MING, 1306, 1400 + S.PY, m_ch, w=540, h=R.H)
    right_im = R.cam(S.JAR1, 1700, 1700 + S.PY, v_ch, w=540, h=R.H, ox=540)
    fr = Image.new('RGBA', (R.W, R.H))
    fr.paste(left_im, (0, 0))
    fr.paste(right_im, (540, 0))
    ImageDraw.Draw(fr).rectangle([538, 0, 542, R.H], fill=R.GOLD + (235,))
    return fr

def sc1_vi(vo, d):
    m = R.marks(vo, d)
    t_cn, t_lc = m[1], m[2]
    R.sound('tick', 0.12, db=4.0)
    R.sound('whoosh', max(0.2, t_cn - 0.20), db=4.0)
    R.sound('chime', t_cn + 0.15, db=3.5)
    R.sound('whoosh', max(0.2, t_lc - 0.15), db=4.5)
    def part_jar0(t): return R.rgba(R.move(S.JAR1, [(0, S.J1_WIDE), (t_cn, S.p(1700, 1720, 5200))], t))
    def part_ming(t): return R.rgba(R.move(S.MING, [(t_cn - 0.2, S.M_WIDE), (t_lc, S.M_PORC)], t))
    def part_jar1(t): return R.rgba(R.move(S.JAR1, [(t_lc - 0.2, S.p(1700, 1650, 5200)), (d, S.J1_MED)], t))
    def f(t):
        fr = R.crossfade(part_jar0, part_ming, t, t_cn - 0.25, dur=0.4) if t < t_lc - 0.25 else R.crossfade(part_ming, part_jar1, t, t_lc - 0.25, dur=0.4)
        R.put(fr, R.text('MÓN ĐỒ TỪ CHỢ TRỜI BANGKOK', 'title'), R.fade(t, 0.15, t_cn - 0.2))
        R.put(fr, R.text('GIỐNG SỨ HOA LAM TRUNG QUỐC?', 'title'), R.fade(t, t_cn, t_lc - 0.2))
        R.put(fr, R.text('TRUNG QUỐC · SỨ MINH (1522–66)', 'note', cy=1210, size=34), R.fade(t, t_cn + 0.1, t_lc - 0.2))
        R.put(fr, R.text('NHÌN KỸ HƠN', 'title'), R.fade(t, t_lc, d + 1))
        R.put(fr, R.text('Ảnh chụp bảo tàng thật · Cleveland Museum of Art (CC0)', 'credit'), R.fade(t, 0.0, 3.2))
        R.put(fr, R.text('Minh họa: Trung Quốc, triều Minh (1917.13 · CC0)', 'credit'), R.fade(t, t_cn + 0.1, t_lc - 0.2))
        return fr
    return f

def sc2_vi(vo, d):
    m = R.marks(vo, d)
    t_neck = R.at(vo, d, 'đất mộc')
    t_foot = R.at(vo, d, 'áo nâu sắt')
    R.sound('ceramic', 0.15, db=2.0)
    R.sound('tick', max(0.05, t_neck - 0.10), db=5.0)
    R.sound('whoosh', max(0.2, m[1] - 0.10), db=3.5)
    R.sound('chime', max(0.05, t_foot - 0.15), db=5.0)
    t_hold_end = max(t_foot + 2.8, m[2] - 0.5)
    K = [(0, S.J4_NECK), (max(0.5, m[1] - 0.65), S.J4_NECK), (t_foot + 0.15, S.J4_FOOT), (t_hold_end, S.J4_FOOT), (d, S.p(1720, 2770, 1780))]
    def f(t):
        fr = R.rgba(R.move(S.JAR4, K, t))
        sp_neck = R.fade(t, t_neck - 0.1, m[1] - 0.15, f=0.25)
        if sp_neck > 0: R.spot(fr, S.NECK_BOX, sp_neck, dim=0.58)
        sp_foot = R.fade(t, t_foot - 0.1, d + 1, f=0.3)
        if sp_foot > 0: R.spot(fr, S.FOOT_BOX, sp_foot, dim=0.58)
        R.put(fr, R.text('CỔ ĐẤT MỘC KHÔNG TRÁNG MEN', 'title'), R.fade(t, 0.15, m[1] + 0.35))
        R.put(fr, R.text('CHÂN ĐẾ PHỦ ÁO NÂU SẮT', 'title'), R.fade(t, m[1] + 0.55, d + 1))
        return fr
    return f

def sc3_vi(vo, d):
    m = R.marks(vo, d)
    t_lid = m[2]
    R.sound('chime', 0.15, db=4.5)
    R.sound('whoosh', max(0.2, t_lid - 0.25), db=4.5)
    R.sound('tick', t_lid + 0.10, db=4.0)
    def ph_fn(t):
        fr = R.rgba(R.move(S.JAR1, [(0, S.J1_PHOENIX0), (max(1.0, t_lid), S.J1_PHOENIX1)], t))
        sp = R.fade(t, 0.2, t_lid - 0.2, f=0.3)
        if sp > 0: R.spot(fr, S.PHOENIX_BOX, sp, dim=0.52)
        return fr
    def lid_fn(t): return R.rgba(R.move(S.JAR5, [(t_lid - 0.3, J5_LID0_VI), (d, J5_LID1_VI)], t))
    def f(t):
        fr = R.crossfade(ph_fn, lid_fn, t, t_lid - 0.3, dur=0.45)
        R.put(fr, R.text('NÉT BÚT LAM PHÓNG KHOÁNG', 'title'), R.fade(t, 0.15, t_lid - 0.2))
        R.put(fr, R.text('NẮP GỖ TIỆN TRÒN ĐƠN GIẢN', 'title'), R.fade(t, t_lid, d + 1))
        return fr
    return f

def sc4_vi(vo, d):
    m = R.marks(vo, d)
    t_dim = m[1]
    t_settle = max(2.0, t_dim - 0.25)
    R.sound('whoosh', 0.05, db=4.0)
    R.sound('tick', max(0.1, t_dim - 0.10), db=5.0)
    R.sound('tick', t_dim + 0.35, db=4.0)
    K = [(0, J1_STAT0_VI), (t_settle, J1_STAT1_VI), (d, J1_STAT1_VI)]
    left, top, cw = R.rect_of(S.JAR1, *J1_STAT1_VI)
    s = R.W / cw
    xL, xR = (675 - left) * s, (2720 - left) * s
    yTop, yBot = (635 + S.PY - top) * s, (2905 + S.PY - top) * s
    rx, dy = int(xR + 24), int(yBot + 16)
    f_num = ImageFont.truetype(R.BOLD(), 40)
    f_unit = ImageFont.truetype(R.BOLD(), 34)
    def f(t):
        fr = Image.blend(R.rgba(R.move(S.JAR1, K, t)), Image.new('RGBA', (R.W, R.H), R.BG + (255,)), 0.24)
        u = R.ease((t - (t_dim - 0.15)) / 0.55) if t >= t_dim - 0.15 else 0.0
        if u > 0.02:
            ov = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
            dr = ImageDraw.Draw(ov)
            col = R.GOLD + (int(240 * u),)
            ym = (yTop + yBot) / 2
            dr.line([(rx, ym - (ym - yTop) * u), (rx, ym + (yBot - ym) * u)], fill=col, width=4)
            dr.line([(rx - 14, yTop), (rx + 14, yTop)], fill=col, width=4)
            dr.line([(rx - 14, yBot), (rx + 14, yBot)], fill=col, width=4)
            bx0, by0, bx1, by1 = rx - 166, int(yTop + 16), rx - 14, int(yTop + 116)
            dr.rounded_rectangle([bx0, by0, bx1, by1], radius=10, fill=(24, 28, 34, int(230 * u)), outline=col, width=2)
            dr.text(((bx0 + bx1) / 2, by0 + 28), '23 CM', font=f_num, fill=R.WHITE + (int(255 * u),), anchor='mm')
            dr.text(((bx0 + bx1) / 2, by0 + 74), 'CAO', font=f_unit, fill=R.GOLD + (int(255 * u),), anchor='mm')
            xm = (xL + xR) / 2
            dr.line([(xm - (xm - xL) * u, dy), (xm + (xR - xm) * u, dy)], fill=col, width=4)
            dr.line([(xL, dy - 14), (xL, dy + 14)], fill=col, width=4)
            dr.line([(xR, dy - 14), (xR, dy + 14)], fill=col, width=4)
            dr.text((xm, dy + 12), 'ĐƯỜNG KÍNH 21,8 CM', font=f_num, fill=R.WHITE + (int(255 * u),), anchor='mt', stroke_width=2, stroke_fill=R.OUTL + (255,))
            fr.alpha_composite(ov)
        R.put(fr, R.text('VIỆT NAM · THẾ KỶ 16–17', 'title'), R.fade(t, 0.15, d + 1))
        return fr
    return f

def sc5_vi(vo, d):
    m = R.marks(vo, d)
    t_kiln = m[2]
    R.sound('tick', 0.25, db=4.5)
    R.sound('sea', m[1], dur=max(3.0, t_kiln - m[1] + 0.5), db=3.5)
    R.sound('whoosh', max(0.2, t_kiln - 0.2), db=4.0)
    R.sound('ceramic', t_kiln + 0.1, db=2.0)
    c = R.Clip(os.path.join(VID_VI, 'VA-06a_map-north-vn_vi.mp4'))
    def map_fn(t): return R.rgba(c.next())
    def kiln_fn(t): return S._scrim_top(R.rgba(R.move(S.CHUDAU, [(t_kiln - 0.25, S.CD_WIDE), (d, S.CD_MID)], t)), 165)
    def f(t):
        fr = R.crossfade(map_fn, kiln_fn, t, t_kiln - 0.25, dur=0.45)
        R.put(fr, R.text('VÌ SAO LẠI ĐẾN THÁI LAN?', 'title'), R.fade(t, 0.15, m[1] - 0.2))
        R.put(fr, R.text('MINH CẤM BIỂN: CƠ HỘI CHO GỐM VIỆT', 'title'), R.fade(t, m[1], d + 1))
        R.put(fr, R.text('Miền Bắc Việt Nam · Vùng lò gốm (Natural Earth)', 'note', cy=1205), R.fade(t, 0.3, t_kiln - 0.25))
        R.put(fr, R.text('Gốm Chu Đậu thế kỷ 15 · Việt Nam', 'note', cy=1205), R.fade(t, t_kiln + 0.1, d + 1))
        R.put(fr, R.text('Bảo tàng Lịch sử Quốc gia Việt Nam (CC0)', 'credit'), R.fade(t, t_kiln + 0.1, d + 1))
        return fr
    return f

def sc6_vi(vo, d):
    m = R.marks(vo, d)
    t_th = R.at(vo, d, 'miền Trung Thái Lan')
    t_jv = R.at(vo, d, 'Java')
    t_jp = R.at(vo, d, 'Nhật Bản')
    t_cut = m[1] + 0.50
    R.sound('sea', 0.0, dur=max(3.0, d - 0.4), db=3.0)
    for ts in (t_th, t_jv, t_jp): R.sound('tick', max(0.05, ts - 0.1), db=5.0)
    R.sound('whoosh', max(0.2, t_cut - 0.2), db=4.0)
    R.sound('ceramic', t_cut + 0.15, db=2.0)
    c = R.Clip(os.path.join(VID_VI, 'VA-06_map-distribution_vi.mp4'))
    def atlas_fn(t): return R.rgba(c.next())
    def wreck_fn(t): return S._scrim_top(R.rgba(R.move(S.WRECK, [(t_cut - 0.25, S.WR_0), (d, S.WR_1)], t)), 175)
    def f(t):
        fr = R.crossfade(atlas_fn, wreck_fn, t, t_cut - 0.25, dur=0.45)
        R.put(fr, R.text('TÌM THẤY Ở THÁI LAN, JAVA & NHẬT BẢN', 'title'), R.fade(t, 0.15, t_cut - 0.2))
        R.put(fr, R.text('LÔ HÀNG TÀU ĐẮM HỘI AN', 'title'), R.fade(t, t_cut, d + 1))
        R.put(fr, R.text('ĐIỂM KHẢO CỔ · KHÔNG PHẢI LỘ TRÌNH RIÊNG', 'note', cy=1218, size=32), R.fade(t, 0.2, t_cut - 0.25))
        R.put(fr, R.text('Trục vớt ngoài khơi Cù Lao Chàm (Hội An) · TK 15', 'note', cy=1205), R.fade(t, t_cut + 0.1, d + 1))
        R.put(fr, R.text('Hiện vật tàu đắm Cù Lao Chàm (CC0)', 'credit'), R.fade(t, t_cut + 0.1, d + 1))
        return fr
    return f

def sc7_vi(vo, d):
    t_buy = R.at(vo, d, 'thị trường xa')
    R.sound('whoosh', 0.05, db=4.0)
    R.sound('ceramic', 0.25, db=2.0)
    def f(t):
        fr = _split_ming_vs_vn_vi(t, d)
        S._scrim_top(fr, 145)
        R.put(fr, R.text('V&A: BÁN NHƯ HÀNG TRUNG QUỐC?', 'title', cy=330), R.fade(t, 0.15, d + 1))
        R.put(fr, R.text('Cùng sắc lam · Khác chất đất và nét bút', 'note', cy=525, size=30), R.fade(t, t_buy - 0.2, d + 1))
        R.put(fr, R.text('TRUNG QUỐC (1917.13)', 'note', 120, 520, cy=1210, size=32), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text('VIỆT NAM (1998.285)', 'note', 560, 960, cy=1210, size=32), R.fade(t, 0.2, d + 1))
        return fr
    return f

def sc8_vi(vo, d):
    m = R.marks(vo, d)
    steps = [
        (0.15, 'VIỆT NAM · THẾ KỶ 16–17', 'Gốm sành men hoa lam xuất khẩu'),
        (1.40, 'CHỢ TRỜI BANGKOK · ĐẾN NĂM 1950', 'Nhà sưu tập Gordon Mott mua lại'),
        (m[1], 'BẢO TÀNG CLEVELAND · NĂM 1998', 'Hiến tặng theo di nguyện (1998.285)'),
    ]
    for ts, _, _ in steps: R.sound('tick', ts, db=5.0)
    bw_crop = S.BKK48.resize((int(1111 * R.H / 791), R.H), Image.LANCZOS)
    x0 = (bw_crop.width - R.W) // 2
    bg_bkk = bw_crop.crop((x0, 0, x0 + R.W, R.H)).filter(ImageFilter.GaussianBlur(4))
    bg_bkk = Image.blend(bg_bkk, Image.new('RGB', (R.W, R.H), R.BG), 0.72).convert('RGBA')
    bg_cma = R.cam(S.JAR1, *S.J1_WIDE).filter(ImageFilter.GaussianBlur(8))
    bg_cma = Image.blend(bg_cma, Image.new('RGB', (R.W, R.H), R.BG), 0.72).convert('RGBA')
    def f(t):
        fr = R.crossfade(lambda tt: bg_bkk.copy(), lambda tt: bg_cma.copy(), t, m[1] - 0.3, dur=0.5)
        fr.alpha_composite(S._prov_card_layer(steps, t))
        R.put(fr, R.text('DÒNG THỜI GIAN HIỆN VẬT', 'title'), R.fade(t, 0.15, d + 1))
        R.put(fr, R.text('Nền: Phố Bangkok năm 1948 (Miền công cộng)', 'note', cy=1230, size=30), R.fade(t, 0.25, m[1] - 0.35))
        return fr
    return f

def _end_card_vi():
    """CH-9 / PO-1 / D-048 closing card in Vietnamese: every text >= 40 px above y=1300."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,))
    dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([65, 470, 1015, 1215], radius=22, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    dr.text((540, 548), 'HŨ GỐM CÓ NẮP', font=ImageFont.truetype(R.BOLD(), 54), fill=R.GOLD + (255,), anchor='mm')
    dr.text((540, 632), 'Việt Nam, TK 16–17 · Gốm sành · 23×21,8 cm', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 696), 'Cleveland Museum of Art · 1998.285', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (255,), anchor='mm')
    dr.line([(125, 762), (955, 762)], fill=R.CARD_LINE + (180,), width=2)
    dr.text((540, 836), 'Dữ kiện & ảnh CC0: Hồ sơ bảo tàng', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 902), 'Cleveland · V&A · MIA · Hội An', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (240,), anchor='mm')
    dr.text((540, 986), 'Kịch bản gốc: Đội ngũ Objects of Asia', font=ImageFont.truetype(R.BOLD(), 40), fill=R.GOLD + (255,), anchor='mm')
    voice_line = 'Giọng đọc: Tự thu âm' if os.environ.get('VI_VOICE') == 'human' else 'Giọng đọc: AI (tổng hợp)'
    dr.text((540, 1050), voice_line, font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 1134), 'Nguồn chi tiết ở phần mô tả & ghim', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (230,), anchor='mm')
    return L

END_CARD_VI = _end_card_vi()

def sc9_vi(vo, d):
    m = R.marks(vo, d)
    t_neck = R.at(vo, d, 'đất mộc')
    t_foot = R.at(vo, d, 'chân đế')
    t_brush = R.at(vo, d, 'nét bút')
    speech_end = max(m[1] + 2.5, d - 4.0)
    R.sound('whoosh', 0.05, db=3.5)
    R.sound('ceramic', max(0.2, t_neck - 0.1), db=2.0)
    R.sound('tick', max(0.2, t_foot - 0.1), db=4.5)
    R.sound('card', max(0.5, speech_end - 0.2), db=4.0)
    K = [(0, S.J4_UPPER), (speech_end, S.J4_WIDE)]
    def jar_fn(t):
        fr = R.rgba(R.move(S.JAR4, K, t))
        sn = R.fade(t, t_neck - 0.1, t_foot - 0.05, f=0.2)
        if sn > 0: R.spot(fr, S.NECK_BOX, sn, dim=0.50)
        sf = R.fade(t, t_foot - 0.1, t_brush - 0.05, f=0.25)
        if sf > 0: R.spot(fr, S.FOOT_BOX, sf, dim=0.50)
        R.put(fr, R.text('HOA LAM CHỈ LÀ PHONG CÁCH', 'title'), R.fade(t, 0.15, m[1] - 0.2))
        R.put(fr, R.text('DẤU HIỆU CỦA CÂU CHUYỆN KHÁC', 'title'), R.fade(t, m[1], speech_end - 0.1))
        return fr
    def f(t):
        return R.crossfade(jar_fn, lambda tt: END_CARD_VI.copy(), t, speech_end - 0.5, dur=0.5)
    return f

SEGMENTS_VI = {
    1: (15.93, sc1_vi, 'sc1-hook.mp4'),
    2: (14.97, sc2_vi, 'sc2-neck-and-foot.mp4'),
    3: (12.63, sc3_vi, 'sc3-phoenix-and-lid.mp4'),
    4: (12.30, sc4_vi, 'sc4-size-date.mp4'),
    5: (15.87, sc5_vi, 'sc5-ming-restrictions.mp4'),
    6: (13.63, sc6_vi, 'sc6-finds-atlas.mp4'),
    7: (14.00, sc7_vi, 'sc7-va-chinese-wares.mp4'),
    8: (15.47, sc8_vi, 'sc8-provenance-timeline.mp4'),
    9: (19.97, sc9_vi, 'sc9-clues-and-card.mp4'),
}

if __name__ == '__main__':
    R.run(VID_VI, SEGMENTS_VI, sys.argv[1], sys.argv[2:])
