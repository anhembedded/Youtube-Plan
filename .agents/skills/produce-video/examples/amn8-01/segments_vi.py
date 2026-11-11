#!/usr/bin/env python3
"""Vietnamese track edit of AMN-8 video 01, Đồng Dương Planetary Deity (CMA 1935.147, D-048, vi/).

Built from Editor-Brief.md §4a-4b with CS-007 deity face protection (840, 690, 1260, 1120),
reusing shared VA-01..VA-12 images/maps from dong-duong-planetary-deity-2026/, voice-only (no SFX),
and >= 40 px Vietnamese closing card (D-033 / D-048).

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> python .agents/skills/produce-video/examples/amn8-01/segments_vi.py <out_dir> [check | stills N.. | srt=... voice=... final=<name.mp4> tail=4]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'scripts'))
import render_lib as R

VID = 'Docs/Niches/AMN-8_Museum-Object-Stories/Videos/dong-duong-planetary-deity-2026'
VID_VI = os.path.join(VID, 'vi')

STATUE = Image.open(os.path.join(VID, 'images', 'VA-01_statue-1935.147-print.jpg')).convert('RGB')
STATUE.protect = [(840, 690, 1260, 1120)]  # CS-007 deity face region (x 840-1260, y 690-1120)

PARM_TOWER = Image.open(os.path.join(VID, 'images', 'VA-02_parmentier-1918-fig167-dong-duong-I-central-tower.jpg')).convert('RGB')
PARM_WALLS = Image.open(os.path.join(VID, 'images', 'VA-03_parmentier-1918-fig2-dong-duong-enclosure-walls.jpg')).convert('RGB')

# Camera anchors (px of 2125 x 3400 VA-01) from Editor-Brief §4a
C_FULL   = (1062, 1700, 3400)
C_BODY   = (1050, 1500, 2600)
C_FACE   = (1050, 940,  1200)
C_BROW   = (1050, 960,  700)
C_HALF   = (1050, 1500, 2500)
C_HALF_F = (1050, 960,  1300)
C_KNIFE0 = (1640, 1860, 820)
C_KNIFE1 = (1640, 1860, 680)
C_BASE   = (1100, 2760, 1500)
C_RELIEF = (1100, 2820, 900)
C_MOUTH  = (1100, 2800, 560)
C_BLUR_SRC = (1100, 2300, 1900)  # CS-007: blurred lower torso & pedestal, NEVER deity face

def sc1_vi(vo, d):
    t_shiva = R.at(vo, d, 'thần Shiva')
    K = [(0, C_FULL), (d, C_FACE)]
    def f(t):
        fr = R.rgba(R.move(STATUE, K, t))
        R.put(fr, R.text('ÔNG LÀ AI?', 'title', cy=R.TITLE_LOW_CY), R.fade(t, 0.1, t_shiva - 0.25))
        R.put(fr, R.text('1935: THẦN SHIVA', 'title', cy=R.TITLE_LOW_CY), R.fade(t, t_shiva - 0.15, d + 1))
        R.put(fr, R.text('Ảnh chụp bảo tàng thật · The Cleveland Museum of Art (CC0)', 'credit'), R.fade(t, 0.0, 3.2))
        return fr
    return f

def sc2_vi(vo, d):
    def f(t):
        # 0..2s zoomed torso, then split 50/50 swapping torso/face halves at 3.6s (keeping face completely off text bands)
        if t < min(2.0, d * 0.38):
            fr = R.rgba(R.move(STATUE, [(0, C_BODY), (2.0, (1050, 1500, 2300))], t))
        else:
            u = R.ease((t - min(2.0, d * 0.38)) / 0.35)
            swap = t >= d * 0.68
            left_cam = C_HALF_F if swap else C_HALF
            right_cam = C_HALF if swap else C_HALF_F
            l_im = R.cam(STATUE, *left_cam, w=540, h=R.H)
            r_im = R.cam(STATUE, *right_cam, w=540, h=R.H, ox=540)
            fr = Image.new('RGBA', (R.W, R.H))
            fr.paste(l_im, (0, 0)); fr.paste(r_im, (540, 0))
            ImageDraw.Draw(fr).rectangle([537, 0, 543, R.H], fill=(255, 255, 255, int(230 * max(0.3, u))))
        R.put(fr, R.text('1935', 'title', x0=60, x1=480, cy=R.TITLE_LOW_CY), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text('NAY', 'title', x0=600, x1=1020, cy=R.TITLE_LOW_CY), R.fade(t, 0.2, d + 1))
        return fr
    return f

def sc3_vi(vo, d):
    t_today = R.at(vo, d, 'Hồ sơ hôm nay')
    t_brow  = R.at(vo, d, 'đôi mày nhíu')
    t_plan  = R.at(vo, d, 'chín vị thần')
    pan_up = t_today + 2.1
    K = [(0, C_KNIFE0), (max(0.5, t_today - 0.1), C_KNIFE1), (pan_up, C_KNIFE1),
         (t_brow + 1.0, C_BROW), (min(t_plan - 1.5, t_brow + 1.8), C_BROW),
         (t_plan + 0.2, C_FULL), (d, C_FULL)]
    def f(t):
        fr = R.rgba(R.move(STATUE, K, t))
        R.put(fr, R.text('1935: DAO CỦA THẦN', 'title'), R.fade(t, 0.15, t_today - 0.15))
        # Fade out before upward pan brings deity's face into top title band (CS-007)
        R.put(fr, R.text('NAY: DAO HỘ PHÁP', 'title'), R.fade(t, t_today - 0.05, pan_up - 0.1))
        R.put(fr, R.text('CHÍN VỊ THẦN HÀNH TINH', 'title', cy=R.TITLE_LOW_CY), R.fade(t, t_plan + 0.3, d + 1))
        return fr
    return f

def sc4_vi(vo, d):
    t_today = R.at(vo, d, 'Hồ sơ hôm nay')
    K = [(0, C_BASE), (t_today, C_RELIEF), (d, C_MOUTH)]
    def f(t):
        fr = R.rgba(R.move(STATUE, K, t))
        R.put(fr, R.text('1935: ĐẦU QUÁI THÚ KỲ DỊ', 'title'), R.fade(t, 0.15, t_today - 0.15))
        R.put(fr, R.text('NAY: GƯƠNG MẶT VINH QUANG', 'title'), R.fade(t, t_today - 0.05, d + 1))
        return fr
    return f

def sc5_vi(vo, d):
    m = R.marks(vo, d)
    t_exc, t_now = m[1], m[2]
    map_c = R.Clip(os.path.join(VID, 'clips', 'VA-06_map-coast.mp4'))
    def tower_fn(t):
        return R.rgba(R.move(PARM_TOWER, [(0, (780, 1100, 1450)), (t_exc, (780, 700, 1450))], t))
    def walls_fn(t):
        # Horizontal panning panorama of 1918 walls on dark bg (1510 x 930)
        u = R.ease(min(1.0, max(0.0, (t - t_exc) / max(0.5, t_now - t_exc))))
        sc_im = PARM_WALLS.resize((1300, int(930 * 1300 / 1510)), Image.LANCZOS)
        fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,))
        x = int(R.lerp(0, R.W - 1300, u))
        fr.paste(sc_im, (x, 560))
        return fr
    def f(t):
        if t < t_exc:
            fr = tower_fn(t)
        elif t < t_now:
            fr = R.crossfade(tower_fn, walls_fn, t, t_exc - 0.15, 0.3)
        else:
            fr = R.crossfade(walls_fn, lambda tt: R.rgba(map_c.next()), t, t_now - 0.2, 0.4)
        R.put(fr, R.text('ĐỒNG DƯƠNG · 875', 'title'), R.fade(t, 0.15, t_exc - 0.2))
        R.put(fr, R.text('KHAI QUẬT 1901–1902', 'title'), R.fade(t, t_exc, t_now - 0.2))
        R.put(fr, R.text('NAY: NỀN MÓNG, MỘT TƯỜNG THÁP', 'title'), R.fade(t, t_now, d + 1))
        R.put(fr, R.text('Source: H. Parmentier, 1918', 'credit'), R.fade(t, 0.15, t_now - 0.2))
        return fr
    return f

def sc6_vi(vo, d):
    c = R.Clip(os.path.join(VID, 'clips', 'VA-08_paris-cleveland.mp4'))
    def f(t):
        fr = R.rgba(c.next())
        R.put(fr, R.text('1935: PAUL MALLON, PARIS → CLEVELAND', 'title'), R.fade(t, 0.15, d + 1))
        return fr
    return f

def sc7_vi(vo, d):
    t_strike = R.at(vo, d, 'Điều đó nói về')
    t_cham   = R.at(vo, d, 'Hôm nay, nhà thờ')
    bg_blur = R.cam(STATUE, *C_BLUR_SRC).filter(ImageFilter.GaussianBlur(14))
    bg_blur = Image.blend(bg_blur, Image.new('RGB', (R.W, R.H), R.BG), 0.55).convert('RGBA')
    map_c = R.Clip(os.path.join(VID, 'clips', 'VA-07_map-dong-duong.mp4'))
    f_q = ImageFont.truetype(R.BOLD(), 72)
    f_a = ImageFont.truetype(R.REG(), 42)
    q_lines = ['"TÂM TRÍ THÔ SƠ VÀ', 'HƠI MAN DÃ"']
    def quote_layer(t):
        L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
        dr = ImageDraw.Draw(L)
        y0 = 560
        for i, ln in enumerate(q_lines):
            dr.text((R.W / 2, y0 + i * 94), ln, font=f_q, fill=R.WHITE + (255,), anchor='mt', stroke_width=2, stroke_fill=R.OUTL + (255,))
        dr.text((R.W / 2, y0 + 206), 'HOWARD HOLLIS, 1935', font=f_a, fill=R.GOLD + (255,), anchor='mt', stroke_width=2, stroke_fill=R.OUTL + (255,))
        # Strike-through gold bar 8 px from left to right across the 1935 quote
        if t >= t_strike:
            p = min(1.0, (t - t_strike) / 1.5)
            for i, ln in enumerate(q_lines):
                lp = min(1.0, max(0.0, p * len(q_lines) - i))
                if lp > 0:
                    w = dr.textlength(ln, font=f_q)
                    x0 = (R.W - w) / 2; ym = y0 + i * 94 + 38
                    dr.line([(x0, ym), (x0 + w * lp, ym)], fill=R.GOLD + (255,), width=8)
        return L
    def f(t):
        if t < t_cham - 0.2:
            fr = bg_blur.copy()
            R.put(fr, quote_layer(t), R.fade(t, 0.15, t_cham - 0.15))
        else:
            fr = R.crossfade(lambda tt: bg_blur.copy(), lambda tt: R.rgba(map_c.next()), t, t_cham - 0.2, 0.4)
            R.put(fr, R.text('NGƯỜI CHĂM NGÀY NAY', 'title'), R.fade(t, t_cham, d + 1))
        return fr
    return f

def sc8_vi(vo, d):
    t_lbl   = R.at(vo, d, 'Điều bảo tàng viết')
    t_clear = R.at(vo, d, 'khi nào') - 1.4
    t_who   = R.at(vo, d, 'ai viết')
    t_when  = R.at(vo, d, 'viết khi nào')
    K = [(0, C_FULL), (d, (960, 1500, 2900))]
    f_lbl = ImageFont.truetype(R.BOLD(), 50)
    def label_layer(t):
        L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
        a = R.fade(t, t_lbl, d + 1, 0.5)
        if a <= 0: return L
        dr = ImageDraw.Draw(L)
        dr.rounded_rectangle([480, 560, 960, 980], radius=14, fill=(239, 232, 218, int(245 * a)), outline=(150, 130, 100, int(255 * a)), width=4)
        # 7 placeholder bars fade out right before "ai viết"
        bar_a = a * (1.0 - R.ease((t - t_clear) / 0.4)) if t >= t_clear else a
        if bar_a > 0.02:
            widths = [0.78, 0.90, 0.65, 0.86, 0.72, 0.88, 0.48]
            for i, w_ in enumerate(widths):
                prog = min(1.0, max(0.0, (t - t_lbl - i * 0.45) / 0.45))
                if prog > 0:
                    y = 620 + i * 50
                    dr.rounded_rectangle([520, y, 520 + int(400 * w_ * prog), y + 18], radius=9, fill=(150, 140, 125, int(200 * bar_a)))
        if t >= t_who:
            wa = min(1.0, (t - t_who) / 0.4) * a
            dr.text((720, 700), 'AI VIẾT?', font=f_lbl, fill=(30, 30, 30, int(255 * wa)), anchor='mm')
        if t >= t_when:
            ha = min(1.0, (t - t_when) / 0.4) * a
            dr.text((720, 820), 'VIẾT KHI NÀO?', font=f_lbl, fill=(30, 30, 30, int(255 * ha)), anchor='mm')
        return L
    def f(t):
        fr = R.rgba(R.move(STATUE, K, t))
        # Shift statue gently left so label card [480..960] never overlaps face
        fr.alpha_composite(label_layer(t))
        return fr
    return f

def _end_card_vi():
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,))
    dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([65, 470, 1015, 1215], radius=22, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    dr.text((540, 548), 'THẦN TINH TÚ ĐỒNG DƯƠNG', font=ImageFont.truetype(R.BOLD(), 48), fill=R.GOLD + (255,), anchor='mm')
    dr.text((540, 632), 'Champa, 850–875 · Sa thạch · Cao 86,5 cm', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 696), 'The Cleveland Museum of Art · 1935.147', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (255,), anchor='mm')
    dr.line([(125, 762), (955, 762)], fill=R.CARD_LINE + (180,), width=2)
    dr.text((540, 836), 'Dữ kiện & ảnh CC0 / H. Parmentier (1918)', font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 902), 'Bulletin 1935 · TTXVN · Natural Earth', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (240,), anchor='mm')
    dr.text((540, 986), 'Kịch bản & kiểm chứng: Objects of Asia', font=ImageFont.truetype(R.BOLD(), 40), fill=R.GOLD + (255,), anchor='mm')
    voice_line = 'Giọng đọc: Tự thu âm' if os.environ.get('VI_VOICE') == 'human' else 'Giọng đọc: AI'
    dr.text((540, 1050), voice_line, font=ImageFont.truetype(R.BOLD(), 40), fill=R.WHITE + (255,), anchor='mm')
    dr.text((540, 1134), 'Nguồn chi tiết ở phần mô tả & ghim', font=ImageFont.truetype(R.REG(), 40), fill=R.CARD + (230,), anchor='mm')
    return L

END_CARD_VI = _end_card_vi()

def sc9_vi(vo, d):
    speech_end = max(2.5, d - 4.0)
    R.sound('linger', speech_end, 3.9)
    f_q = ImageFont.truetype(R.BOLD(), 40)
    def dots_fn(t):
        fr = R.rgba(R.move(STATUE, [(0, C_FACE), (speech_end, C_FULL)], t))
        if t >= 1.8:
            L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
            for idx in range(9):
                a = min(1.0, max(0.0, (t - 1.8 - idx * 0.12) / 0.3))
                if a <= 0: continue
                x, y = 220 + idx * 80, 1125
                if idx == 4:
                    dr.ellipse([x - 26, y - 26, x + 26, y + 26], outline=R.GOLD + (int(255 * a),), width=4)
                    dr.text((x, y), '?', font=f_q, fill=R.GOLD + (int(255 * a),), anchor='mm')
                else:
                    dr.ellipse([x - 12, y - 12, x + 12, y + 12], fill=R.GOLD + (int(255 * a),))
            fr.alpha_composite(L)
        R.put(fr, R.text('VỊ THẦN NÀO?', 'title', cy=R.TITLE_LOW_CY), R.fade(t, 1.5, speech_end - 0.1))
        return fr
    def f(t):
        return R.crossfade(dots_fn, lambda tt: END_CARD_VI.copy(), t, speech_end - 0.5, 0.5)
    return f

SEGMENTS_VI = {
    1: (9.6, sc1_vi, 'sc1.mp4'), 2: (5.2, sc2_vi, 'sc2.mp4'), 3: (15.2, sc3_vi, 'sc3.mp4'),
    4: (13.4, sc4_vi, 'sc4.mp4'), 5: (16.9, sc5_vi, 'sc5.mp4'), 6: (6.7, sc6_vi, 'sc6.mp4'),
    7: (15.7, sc7_vi, 'sc7.mp4'), 8: (14.0, sc8_vi, 'sc8.mp4'), 9: (9.0, sc9_vi, 'sc9.mp4'),
}

if __name__ == '__main__':
    R.run(VID_VI, SEGMENTS_VI, sys.argv[1], sys.argv[2:])
