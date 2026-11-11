#!/usr/bin/env python3
"""Edit of AMN-8 video 07, "A handle that outlived its bronze" (Short Sword, Met 2000.139): Public Domain photographs from The Metropolitan
Museum of Art, a Natural Earth map and an end card. First "light Artifact Showdown" (D-064, CH-14): one comparison scene (SC-7) that puts
the sword beside a Chinese sword of the Met (12.37.145) in two tiles of one size at one scale (pixels per centimetre), with labels of the same kind.
Visual and motion effects follow CH-15 (Visual-Effects-Checklist.md): living camera in every scene (no frame still for 3 s or more), FX-01 micro-push,
FX-02 pan, FX-03 spotlight, FX-04 calipers, FX-05 loupe, FX-06 split screen, FX-07 glass cards, FX-08 map route, FX-09 question card, FX-10 end card.

Usage (from the repository root):
  FONTS=<Be Vietnam Pro folder> python3 .agents/skills/produce-video/examples/amn8-07/segments.py <out_dir> \
    [check | stills N.. | N.. | full] [srt=<srt> voice=<mp3> final=<name.mp4> tail=4]
  (Vietnamese cut: VI=1; or use .agents/skills/produce-video/scripts/build.py with --lang en|vi --segments <this file>.)
Camera boxes are (focal x, focal y, crop height) in pixels of VA-01 (4000 x 2627), VA-02 (1676 x 1248, archive photograph) and VA-08 (3402 x 2560).
Rules kept here (S-2 §1b, PB-24, PB-27, PB-28, PB-35, CH-9 item 7, CH-14 SH-1/SH-3): every picture carries its source line in its own scene; the two swords of
SC-7 are shown with the same time, the same tile size, the same pixels per centimetre, the same motion and the same kind of label, and no text ranks them;
no music, no weapon sounds (PB-28); the map has no national border or sea names (D-022: the line of Thanh Hoa is drawn only against Vietnamese provinces).
"""
import os, sys, math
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
MAP = IMG('VA-03_map-thanh-hoa_vi.jpg' if VI else 'VA-03_map-thanh-hoa.jpg')
MAP_W = IMG('VA-03_map-thanh-hoa_wide_vi.jpg' if VI else 'VA-03_map-thanh-hoa_wide.jpg')
DRUM = IMG('VA-08_dong-son-miniature-drum-met-2000.284.57.jpg')   # 3402 x 2560, another Dong Son bronze of the Met
for _i in (SW, OLD, CN, DRUM): _i.orient_from_wide = True
SW.bg = (143, 140, 142)       # the frame around a wide view takes the colour of the photograph's own backdrop (owner, 2026-11-11)
OLD.bg = (243, 243, 243)

SRC_01 = tr('Image: The Metropolitan Museum of Art · 2000.139', 'Ảnh: The Metropolitan Museum of Art · 2000.139')
SRC_02 = tr('Image: The Metropolitan Museum of Art · 2000.139 (archive photo)', 'Ảnh: The Metropolitan Museum of Art · 2000.139 (ảnh tư liệu)')
SRC_08 = tr('Image: The Metropolitan Museum of Art · 2000.284.57', 'Ảnh: The Metropolitan Museum of Art · 2000.284.57')
SRC_06 = tr('Image: The Metropolitan Museum of Art · 12.37.145', 'Ảnh: The Metropolitan Museum of Art · 12.37.145')
TITLE_Y, NOTE_Y = 380, 1215
GOLD, CARD, WHITE = R.GOLD, R.CARD, R.WHITE

# camera boxes on SW: the circles are at the left end of the handle (x 200 to 1000) and on the ring near the guard (x 1450); the blade runs to x 3860
H_WIDE, H_CLOSE, H_CLOSE2, H_MID = (900, 1430, 1900), (560, 1420, 1100), (620, 1420, 900), (800, 1440, 1500)
B_TIP, B_MID = (3100, 1380, 1700), (1900, 1480, 1700)
SPOT_CIRCLES, SPOT_RUST = (200, 1250, 1000, 1560), (2000, 1330, 3500, 1580)        # FX-03 boxes (source pixels)
SPOT_BAND = (1100, 1560, 2500, 1830)                                                # on DRUM: the lower band of linked circles
def go(img, keys, t): return R.rgba(R.move(img, keys, t))

# ---------- effect helpers (CH-15) ----------
_SCRIM = {}
def _scrim(fr, k=0.55):
    """A soft dark gradient behind the source line (top) and the subtitles (bottom) on bright photographs (CH-9 item 7)."""
    if k not in _SCRIM:
        g = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); d_ = ImageDraw.Draw(g)
        for y in range(0, 330): d_.line([(0, y), (R.W, y)], fill=(14, 18, 22, int(255 * k * (1 - y / 330.0) ** 1.4)))
        for y in range(1180, 1700): d_.line([(0, y), (R.W, y)], fill=(14, 18, 22, int(255 * k * min(1.0, (y - 1180) / 160.0) * (1 - (y - 1180) / 520.0))))
        _SCRIM[k] = g
    fr.alpha_composite(_SCRIM[k]); return fr

def _push(fr, u, k0=0.04, c=None):
    """FX-01: a slow push of a whole frame about a point (the living camera for a graphic or a map). An affine transform at sub-pixel precision:
    cropping at whole pixels made the picture tremble."""
    k = 1 + k0 * R.ease(u); cx, cy = c or (R.W / 2, R.H / 2)
    return fr.transform(fr.size, Image.AFFINE, (1 / k, 0, cx - cx / k, 0, 1 / k, cy - cy / k), resample=Image.BICUBIC)

def _glass(rows, y=900, w=900, pad=26, accent=GOLD):
    """FX-07: a glass card (dark, rounded, thin gold edge) holding rows of (text, bold, size, colour); returns a layer centred at y."""
    fonts = {True: R.BOLD(), False: R.REG()}; h = pad * 2 + sum(sz + 14 for _, _, sz, _ in rows)
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(L); x0 = (R.W - w) // 2; y0 = int(y - h / 2)
    dr.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=22, fill=(20, 24, 30, 226), outline=accent + (235,), width=3)
    yy = y0 + pad
    for txt, bold, sz, col in rows:
        dr.text((R.W // 2, yy), txt, font=ImageFont.truetype(fonts[bold], sz), fill=col + (255,), anchor='mt'); yy += sz + 14
    return L
def _slide(layer, dy):
    out = Image.new('RGBA', layer.size, (0, 0, 0, 0)); out.alpha_composite(layer, (0, int(dy))); return out
def card_in(fr, rows, t, t0, t1, y=900, w=900, rise=110, accent=GOLD):
    """Show a glass card sliding up into place at t0 and out at t1 (FX-07)."""
    a = R.fade(t, t0, t1, 0.35)
    if a <= 0: return
    R.put(fr, _slide(_glass(rows, y, w, accent=accent), rise * (1 - R.ease((t - t0) / 0.45))), a)

def loupe(fr, src, box, t, t0, t1, c=(790, 960), r=210, zoom=1.0):
    """FX-05: a circular inset of a region of the source photograph (box in source pixels), a gold ring and a soft shadow."""
    a = R.fade(t, t0, t1, 0.3)
    if a <= 0 or R._CHECK[0]: return
    k = 0.94 + 0.06 * R.ease((t - t0) / (t1 - t0))                    # the inset breathes in slowly (anti-freeze)
    crop = src.crop(box).resize((2 * r, 2 * r), Image.LANCZOS).convert('RGBA'); m = Image.new('L', (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    L = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); sh = Image.new('RGBA', (2 * r + 60, 2 * r + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([30, 38, 2 * r + 30, 2 * r + 38], fill=(0, 0, 0, 150))
    L.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)), (c[0] - r - 30, c[1] - r - 30)); L.paste(crop, (c[0] - r, c[1] - r), m)
    ImageDraw.Draw(L).ellipse([c[0] - r, c[1] - r, c[0] + r, c[1] + r], outline=GOLD + (255,), width=5)
    if k != 1: L = L.transform(L.size, Image.AFFINE, (1 / k, 0, c[0] - c[0] / k, 0, 1 / k, c[1] - c[1] / k), resample=Image.BICUBIC)
    R.put(fr, L, a)

def caliper(dr, x0, x1, y, label, a=255):
    """FX-04: a gold caliper between two ticks with its length in a small pill (the two swords of SC-7 use the same scale)."""
    col = GOLD + (a,); dr.line([(x0, y), (x1, y)], fill=col, width=3)
    for x in (x0, x1): dr.line([(x, y - 14), (x, y + 14)], fill=col, width=4)
    f = ImageFont.truetype(R.BOLD(), 34); tw = dr.textlength(label, font=f); cx = (x0 + x1) / 2
    dr.rounded_rectangle([cx - tw / 2 - 16, y - 24, cx + tw / 2 + 16, y + 24], radius=12, fill=(20, 24, 30, 235), outline=col, width=2)
    dr.text((cx, y), label, font=f, fill=GOLD + (255,), anchor='mm')


_DIMMED = {}
def spot2(fr, img, keys, t, box, a, dim=0.55, pad=40, soft=45):
    """FX-03: a spotlight on a box of the picture (source pixels). A darkened copy of the photograph is made once in source pixels (dark everywhere except the soft box)
    and blended over the frame through the same camera keys, so the lit area is exactly the box of the picture whatever the camera does."""
    if R._CHECK[0] or a <= 0: return fr
    key = (id(img), tuple(box))
    if key not in _DIMMED:
        m = Image.new('L', img.size, 0); ImageDraw.Draw(m).rounded_rectangle([box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad], radius=60, fill=255)
        m = m.filter(ImageFilter.GaussianBlur(soft)).point(lambda v: int(255 * (1 - dim) + v * dim))        # 255 inside the box, 255 * (1 - dim) outside
        d_ = Image.composite(img, Image.new('RGB', img.size, (0, 0, 0)), m)                                 # image where lit, black where dimmed (weighted by the mask)
        d_.orient_from_wide = True; d_.bg = getattr(img, 'bg', R.BG)
        if hasattr(img, 'box_scale'): d_.box_scale = img.box_scale
        _DIMMED[key] = d_
    dimmed = R.rgba(R.move(_DIMMED[key], keys, t))
    return Image.blend(fr.convert('RGBA'), dimmed, min(1.0, a))

def _open(fr, t, color, dur=0.7):
    """A soft opening: each scene eases in from the colour of the end of the scene before it, so that the change is not a hard cut (owner, 2026-11-11: the changes were too quick)."""
    a = 1 - R.ease(t / dur)
    if a > 0 and not R._CHECK[0]: fr.alpha_composite(Image.new('RGBA', (R.W, R.H), tuple(color) + (int(255 * a),)))
    return fr
GRAY, DARK, WHITE_ = (143, 140, 142), (18, 22, 26), (243, 243, 243)

def _split_hb(t, d, t0):
    """[FX-06] a 50/50 split at "Look at the handle, not the blade": the handle (left) beside the blade (right); both drift slowly."""
    u = R.ease((t - t0) / max(1.0, d - t0 + 1.0)); Kl = (560 + 50 * u, 1420, 1150 - 80 * u); Kr = (3050 - 150 * u, 1390, 1150 - 80 * u)
    fr = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 255))
    fr.paste(R.cam(SW, *Kl, w=540, h=R.H), (0, 0)); fr.paste(R.cam(SW, *Kr, w=540, h=R.H, ox=540), (540, 0))
    ImageDraw.Draw(fr).rectangle([538, 0, 542, R.H], fill=GOLD + (235,)); return fr

# ---------- scenes ----------
def sc1(vo, d):
    """[FX-01] [FX-06] The whole sword first (the viewer must see which object it is), then at "Look at the handle, not the blade" a split screen: the handle on the left, the blade on the right."""
    t_l = R.at(vo, d, tr('Look at the handle', 'Hãy nhìn vào chuôi'))
    K = [(0, R.wide(SW)), (t_l - 0.3, R.wide(SW, 0.16))]
    R.sound('bowl', 0.2, 3.0); R.sound('whoosh', t_l - 0.1, 1.6); R.sound('tick', t_l + 0.9)
    def f(t):
        fr = R.crossfade(lambda tt: go(SW, K, tt), lambda tt: R.rgba(_split_hb(tt, d, t_l - 0.4)), t, t_l - 0.4, 0.9)
        R.put(fr, R.text(tr('LOOK AT THE HANDLE', 'NHÌN VÀO CHUÔI'), 'title', cy=TITLE_Y), R.fade(t, t_l, d + 1))
        R.put(fr, R.text(tr('HANDLE', 'CHUÔI'), 'note', cy=NOTE_Y, size=44, x0=130, x1=530), R.fade(t, t_l + 0.5, d + 1))
        R.put(fr, R.text(tr('BLADE', 'LƯỠI'), 'note', cy=NOTE_Y, size=44, x0=550, x1=950), R.fade(t, t_l + 0.5, d + 1))
        R.put(fr, R.text(tr('Real museum photograph · The Metropolitan Museum of Art · 2000.139', 'Ảnh bảo tàng thật · The Metropolitan Museum of Art · 2000.139'), 'credit'), R.fade(t, 0.2, d + 1))
        return fr
    return f

def sc2(vo, d):
    """[FX-02] [FX-03] [FX-05] Blade (spotlight on the rust), then the handle with a loupe on the circles while the voice says what the museum calls linked spirals."""
    t_h = R.at(vo, d, tr('Its slender handle', 'Chuôi thon')); t_s = R.at(vo, d, tr('decorated with', 'trang trí bằng'))
    Ka = [(0, B_TIP), (t_h, B_MID)]; Kb = [(t_h - 0.4, H_WIDE), (d, (760, 1440, 1400))]
    R.sound('tick', 0.4); R.sound('chime', 0.3); R.sound('tick', t_h); R.sound('card', t_s - 0.1)
    def f(t):
        def blade(tt):                                                         # the spotlight is applied inside the shot, while the camera of this shot is the current one
            fr_ = go(SW, Ka, tt); return spot2(fr_, SW, Ka, tt, SPOT_RUST, R.fade(tt, 0.3, t_h - 0.2, 0.4), dim=0.5)
        fr = R.crossfade(blade, lambda tt: go(SW, Kb, tt), t, t_h - 0.5, 0.9)
        _open(fr, t, GRAY)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('IRON BLADE', 'LƯỠI SẮT'), 'note', cy=NOTE_Y, size=44), R.fade(t, 0.4, t_h - 0.1))
        R.put(fr, R.text(tr('BRONZE HANDLE', 'CHUÔI ĐỒNG'), 'note', cy=NOTE_Y, size=44), R.fade(t, t_h, d + 1))
        loupe(fr, SW, (410, 1280, 590, 1460), t, t_s, d + 0.5)      # the circles of the handle end, about 2.3 times larger than on the screen
        return fr
    return f

D_WIDE, D_BAND, D_BAND2 = (1000, 1250, 2300), (1750, 1680, 1000), (1000, 950, 1000)
def _split(t, d, t0):
    """FX-06: a 50/50 split screen: the circles of the sword's handle (left) beside the bands of linked circles of another Dong Son bronze (right); both drift."""
    u = R.ease((t - t0) / max(1.0, d - t0)); Kl = (560 + 40 * u, 1420, 1000 - 60 * u); Kr = (1750 - 140 * u, 1690, 1000 - 60 * u)
    fr = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 255))
    fr.paste(R.cam(SW, *Kl, w=540, h=R.H), (0, 0)); fr.paste(R.cam(DRUM, *Kr, w=540, h=R.H, ox=540), (540, 0))
    ImageDraw.Draw(fr).rectangle([538, 0, 542, R.H], fill=GOLD + (235,)); return fr

def sc3(vo, d):
    """[FX-01] [FX-06] [FX-07] The archive photograph, then a split screen of the handle and another Dong Son bronze, then the Met's words on a glass card."""
    t_o = R.at(vo, d, tr('appears on other', 'còn xuất hiện trên')); t_u = R.at(vo, d, tr('in the museum', 'theo lời bảo tàng'))
    Ka = [(0, (1450, 420, 900)), (t_o - 0.2, (1390, 330, 600))]; Kc = [(t_u - 0.4, H_CLOSE2), (d, (1150, 1470, 760))]
    R.sound('whoosh', t_o - 0.3, 1.0); R.sound('tick', t_o + 0.3); R.sound('card', t_u - 0.1); R.sound('chime', t_u + 0.4)
    def f(t):
        fr = R.crossfade(lambda tt: R.crossfade(lambda x: go(OLD, Ka, x), lambda x: R.rgba(_split(x, d, t_o - 0.3)), tt, t_o - 0.5, 0.9), lambda tt: go(SW, Kc, tt), t, t_u - 0.6, 0.9)
        _open(fr, t, GRAY)
        _scrim(fr, 0.5)
        R.put(fr, R.text(SRC_02, 'credit'), R.fade(t, 0.2, t_o - 0.6, 0.2))
        R.put(fr, R.text(tr('Images: The Met · 2000.139 (left) · 2000.284.57 (right)', 'Ảnh: Met · 2000.139 (trái) · 2000.284.57 (phải)'), 'credit'), R.fade(t, t_o - 0.1, t_u - 0.5, 0.2))
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, t_u - 0.2, d + 1, 0.2))
        R.put(fr, R.text(tr('THE MET: “LINKED SPIRAL MOTIFS”', 'MET: “HOA VĂN XOẮN ỐC NỐI NHAU”'), 'note', cy=NOTE_Y, size=40), R.fade(t, 0.4, t_o - 0.4))
        R.put(fr, R.text(tr('ANOTHER DONG SON BRONZE · THE MET', 'MỘT ĐỒ ĐỒNG ĐÔNG SƠN KHÁC · MET'), 'note', cy=NOTE_Y, size=40), R.fade(t, t_o - 0.2, t_u - 0.4))
        card_in(fr, [(tr('THE MET, ABOUT THIS HILT', 'MET NÓI VỀ CHUÔI NÀY'), True, 34, GOLD), (tr('“up to this point,', '“cho đến nay,'), False, 48, WHITE), (tr('unprecedented”', 'chưa từng có tiền lệ”'), True, 56, WHITE)], t, t_u, d + 1, y=1160, w=880)
        return fr
    return f

# FX-08: the route on the map (a glowing line from Hanoi to Thanh Hoa and a pulsing ring), drawn on the still so that it follows the camera
P_HN, P_TH = (640, 455), (611, 968)             # pixel positions of the two dots in the close map still (maps.py, frame_y 930)
def _route(img, u, ring):
    im = img.copy().convert('RGBA'); o = Image.new('RGBA', im.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(o); n = int(60 * R.ease(u))
    pts = [(P_HN[0] + (P_TH[0] - P_HN[0]) * s / 60 - 60 * math.sin(math.pi * s / 60), P_HN[1] + (P_TH[1] - P_HN[1]) * s / 60) for s in range(61)]
    for j in range(0, n, 2): dr.line(pts[j:j + 3], fill=GOLD + (230,), width=7)
    if ring > 0:
        rr = 26 + ring * 90; dr.ellipse([P_TH[0] - rr, P_TH[1] - rr, P_TH[0] + rr, P_TH[1] + rr], outline=GOLD + (int(255 * (1 - ring)),), width=6)
    return Image.alpha_composite(im, o.filter(ImageFilter.GaussianBlur(1.2)))
def sc4(vo, d):
    """[FX-08] [FX-01] [FX-07] The map: from northern Vietnam to Thanh Hoa, a glowing route and a pulsing ring on the province; the Met's words on a glass card."""
    t_s = R.at(vo, d, tr('This sword is said', 'Thanh kiếm này được cho là'))
    R.sound('whoosh', 0.1, 1.2); R.sound('tick', t_s); R.sound('card', t_s + 0.3)
    def f(t):
        u = min(1.0, max(0.0, (t - t_s + 0.8) / 2.2)); ring = ((t - t_s) % 1.6) / 1.6 if t >= t_s else 0
        wide = R.rgba(MAP_W); close = _route(MAP, u, ring)
        a = _push(wide, t / max(1.0, t_s), 0.14, (P_TH[0] * 0.55, P_TH[1] * 0.7)); b = _push(close, (t - t_s) / max(1.0, d - t_s), 0.05, P_TH)
        fr = R.crossfade(lambda tt: a, lambda tt: b, t, t_s - 0.7, 1.0)
        _open(fr, t, GRAY)
        R.put(fr, R.text(tr('Map: Natural Earth', 'Bản đồ: Natural Earth'), 'credit'), R.fade(t, 0.2, d + 1))
        card_in(fr, [(tr('SAID TO COME FROM', 'ĐƯỢC CHO LÀ TỪ'), True, 34, GOLD), (tr('Thanh Hoa province', 'tỉnh Thanh Hóa'), True, 54, WHITE), (tr('(THE MET)', '(THEO MET)'), False, 34, CARD)], t, t_s, d + 1, y=1150, w=860)
        return fr
    return f

def sc5(vo, d):
    """[FX-01] [FX-02] [FX-07] The archive photograph: a pan along the sword, then the whole sword, with a glass card for what the Met says about later swords (no photograph exists)."""
    t_n = R.at(vo, d, tr('nineteenth century', 'thế kỷ mười chín'))
    Ka = [(0, (1380, 420, 900)), (t_n - 0.5, (1100, 560, 900))]; Kb = [(t_n - 0.7, R.wide(OLD)), (d, R.wide(OLD, 0.06))]
    R.sound('tick', 0.4); R.sound('whoosh', t_n - 0.4, 1.0); R.sound('card', t_n + 0.1)
    def f(t):
        fr = R.crossfade(lambda tt: go(OLD, Ka, tt), lambda tt: go(OLD, Kb, tt), t, t_n - 0.8, 0.9)
        _open(fr, t, DARK)
        _scrim(fr, 0.6)
        R.put(fr, R.text(SRC_02, 'credit'), R.fade(t, 0.2, d + 1))
        R.put(fr, R.text(tr('ARCHIVE PHOTO OF THIS SWORD · THE MET', 'ẢNH TƯ LIỆU CỦA CHÍNH THANH KIẾM NÀY · MET'), 'note', cy=NOTE_Y, size=40), R.fade(t, 0.4, t_n - 0.6))
        card_in(fr, [(tr('THE MET: SIMILAR SWORDS', 'MET: KIẾM TƯƠNG TỰ'), True, 34, GOLD), (tr('STILL USED IN THE 1800s', 'VẪN ĐƯỢC DÙNG THẾ KỶ 19'), True, 46, WHITE), (tr('(no photograph shown)', '(không có ảnh)'), False, 32, CARD)], t, t_n - 0.2, d + 1, y=560, w=900)
        return fr
    return f

def _timeline(t, d):
    """VA-11: an original graphic: this sword (ca. 5th–2nd c. BCE) and "similar swords still in use" (19th c.), joined by one line; dates are the Met's, no scale is implied."""
    fr = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0)); dr = ImageDraw.Draw(fr); a = R.ease(t / 0.4)      # drawn on a transparent layer, then composited: text with a part alpha must not punch holes in an opaque card
    x, y0, y1 = 300, 560, 1150; col = GOLD + (int(255 * a),)
    n = R.ease((t - 0.3) / 1.5); yy = y0 + (y1 - y0) * n
    dr.line([(x, y0), (x, yy)], fill=col, width=8)
    for yv, lit in ((y0, 1.0), (y1, R.ease((t - 1.5) / 0.5))): dr.ellipse([x - 22, yv - 22, x + 22, yv + 22], fill=GOLD + (int(255 * a * lit),))
    f1, f2 = ImageFont.truetype(R.BOLD(), 48), ImageFont.truetype(R.REG(), 40)
    dr.text((x + 60, y0 - 34), tr('ca. 5th–2nd c. BCE', 'khoảng TK 5–2 TCN'), font=f1, fill=WHITE + (int(255 * a),), anchor='lm')
    dr.text((x + 60, y0 + 24), tr('THIS SWORD (THE MET)', 'THANH KIẾM NÀY (MET)'), font=f2, fill=CARD + (int(255 * a),), anchor='lm')
    b = R.ease((t - 1.5) / 0.5)
    dr.text((x + 60, y1 - 34), tr('19th century', 'thế kỷ 19'), font=f1, fill=WHITE + (int(255 * b),), anchor='lm')
    dr.text((x + 60, y1 + 24), tr('SIMILAR SWORDS STILL IN USE', 'KIẾM TƯƠNG TỰ VẪN ĐƯỢC DÙNG'), font=f2, fill=CARD + (int(255 * b),), anchor='lm')
    dr.text((x + 60, y1 + 70), tr('(THE MET, NOT SHOWN)', '(THEO MET, KHÔNG CÓ ẢNH)'), font=f2, fill=CARD + (int(255 * b),), anchor='lm')
    c = R.ease((t - 1.9) / 0.5)
    dr.text((x + 90, (y0 + y1) // 2 - 30), tr('2,000+', '2.000+'), font=ImageFont.truetype(R.BOLD(), 92), fill=GOLD + (int(255 * c),), anchor='lm')
    dr.text((x + 90, (y0 + y1) // 2 + 50), tr('YEARS (THE MET)', 'NĂM (THEO MET)'), font=f2, fill=WHITE + (int(255 * c),), anchor='lm')
    base = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); base.alpha_composite(fr); return base

def sc6(vo, d):
    """[FX-01] [FX-07] The whole sword in a slow push, then the timeline card (a line draws from the sword's age to the 19th century)."""
    t_g = max(2.2, d * 0.27)
    K = [(0, R.wide(SW)), (t_g, R.wide(SW, 0.14))]
    R.sound('chime', 0.4); R.sound('tick', t_g + 0.6); R.sound('tick', t_g + 1.8)
    def f(t):
        fr = R.crossfade(lambda tt: go(SW, K, tt), lambda tt: _push(_timeline(max(0.0, tt - t_g), d), (tt - t_g) / max(1.0, d - t_g)), t, t_g - 0.4, 0.9)
        _open(fr, t, WHITE_)
        R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, t_g - 0.2))
        R.put(fr, R.text(tr('Original graphic · dates: The Metropolitan Museum of Art', 'Đồ họa tự làm · niên đại: The Metropolitan Museum of Art'), 'credit'), R.fade(t, t_g, d + 1))
        return fr
    return f

# SC-7: two tiles of the same size, the same pixels per centimetre, each photograph untouched (only the flat museum backdrop is extended to the tile, SH-3).
TILE_W, TILE_H = 1000, 330
S1 = TILE_W / 3850.0
S6 = S1 * (3680 / 61.0) / (3540 / 46.7)
def _tile(img, s, cx, cy, bg):
    t = Image.new('RGB', (TILE_W + 80, TILE_H), bg); sc_ = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    t.paste(sc_, (int(TILE_W / 2 + 40 - cx * s), int(TILE_H / 2 - cy * s))); return t.convert('RGBA')
T_SW = _tile(SW, S1, 2030, 1405, (145, 142, 144)); T_CN = _tile(CN, S6, 1930, 1125, (237, 236, 235))
LEN_SW = 3680 * S1; LEN_CN = 3540 * S6                      # tile pixels of the two swords: the same pixels per centimetre
def _compare(t, d):
    """[FX-06] [FX-04] Two tiles, equal drift in opposite directions (SH-3), calipers of the same scale drawn on the tile so that they move with the photograph; a slow push of the whole group (FX-01).
    Every move is at sub-pixel precision (an affine transform), so nothing trembles."""
    u = R.ease(t / max(1.0, d)); dx = 36 * (u - 0.5) * 2; x0 = (R.W - TILE_W) // 2
    fr = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); lay = Image.new('RGBA', (R.W, R.H), (0, 0, 0, 0))
    for tile, y, sgn, ln, lab in ((T_SW, 470, -1, LEN_SW, '61 cm'), (T_CN, 935, 1, LEN_CN, '46.7 cm')):
        t2 = tile.copy(); cx = TILE_W / 2 + 40; caliper(ImageDraw.Draw(t2), cx - ln / 2, cx + ln / 2, TILE_H - 36, tr(lab, lab.replace('.', ',')))
        lay.alpha_composite(t2.transform((TILE_W, TILE_H), Image.AFFINE, (1, 0, 40 + sgn * dx, 0, 1, 0), resample=Image.BICUBIC), (x0, y))
    fr.alpha_composite(lay); return _push(fr, u, 0.035)

def _question_card():
    """FX-09: the climax question card: a glass card with a double gold edge, the question in gold and white, a line that invites the viewer's own choice."""
    L = _glass([(tr('A LONG JOURNEY · ONE SWORD', 'ĐƯỜNG XA · MỘT THANH KIẾM'), True, 34, GOLD), (tr('If you could carry', 'Nếu chỉ được mang'), True, 54, WHITE), (tr('just one, which would you choose?', 'một thanh, bạn chọn thanh nào?'), True, 46, GOLD),
                (tr('Share your choice with us.', 'Hãy chia sẻ lựa chọn của bạn.'), False, 34, CARD), (tr('Dong Son · The Met 2000.139   |   China · The Met 12.37.145', 'Đông Sơn · Met 2000.139   |   Trung Quốc · Met 12.37.145'), False, 26, CARD)], y=960, w=940)
    dr = ImageDraw.Draw(L); dr.rounded_rectangle([R.W // 2 - 470 + 10, 960 - 300, R.W // 2 + 470 - 10, 960 + 300], radius=18, outline=GOLD + (120,), width=1)
    return L
Q_CARD = _question_card()

def sc7(vo, d):
    """[FX-06] [FX-04] [FX-01] [FX-09] The two swords at one scale, calipers of equal scale and the same drift for both; on the question a glass card slides up (FX-09)."""
    t_q = R.at(vo, d, tr('If you had to', 'Nếu chỉ được'))
    R.sound('whoosh', 0.2, 1.4); R.sound('tick', 1.6); R.sound('tick', 1.9); R.sound('bowl', t_q - 0.1, 3.0); R.sound('chime', t_q + 0.5)
    def f(t):
        fr = _compare(t, d); _open(fr, t, GRAY); a = R.fade(t, 1.6, d + 1)
        if t >= t_q - 0.2:                                                 # the question: the group dims, the card slides up
            dim = Image.new('RGBA', (R.W, R.H), (10, 14, 18, int(150 * R.ease((t - t_q + 0.2) / 0.5)))); fr.alpha_composite(dim)
            R.put(fr, _slide(Q_CARD, 120 * (1 - R.ease((t - t_q + 0.2) / 0.55))), R.fade(t, t_q - 0.2, d + 1, 0.35))
        la = a * (1 - R.ease((t - t_q + 0.2) / 0.4)) if t >= t_q - 0.2 else a
        R.put(fr, R.text(tr('THE MET · VIETNAMESE · ca. 5th–2nd c. BCE · L 61 cm', 'MET · VIỆT NAM · khoảng TK 5–2 TCN · DÀI 61 cm'), 'note', cy=430, size=40), la)
        R.put(fr, R.text(SRC_01, 'note', cy=830, size=40), la)
        R.put(fr, R.text(tr('THE MET · CHINESE · 5th–4th c. BCE · L 46.7 cm', 'MET · TRUNG QUỐC · TK 5–4 TCN · DÀI 46,7 cm'), 'note', cy=900, size=40), la)
        R.put(fr, R.text(SRC_06, 'note', cy=1295, size=40), la); return fr
    return f

def _end_card():
    """FX-10 / CH-9 / D-033 / CH-13: the object's record, the sources of the picture and of the words, the follow line and the commitment of the channel."""
    L = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); dr = ImageDraw.Draw(L)
    dr.rounded_rectangle([70, 360, 1010, 1260], radius=20, fill=(24, 28, 34, 255), outline=R.CARD_LINE + (255,), width=3)
    rows = ([('SHORT SWORD', R.BOLD(), 52, GOLD), ('Bronze, iron · L 61 cm', R.BOLD(), 40, WHITE),
             ('Vietnamese, ca. 5th–2nd century BCE', R.REG(), 40, CARD), ('The Metropolitan Museum of Art · 2000.139', R.REG(), 40, CARD),
             ('Image: Public Domain · Card: original graphic', R.REG(), 40, CARD), None,
             ('Script & fact-check: Objects of Asia team', R.REG(), 40, GOLD), ('Narration: AI voice', R.REG(), 40, CARD), None,
             ('Follow Objects of Asia', R.BOLD(), 46, WHITE), None,
             ('We would rather leave a question', R.REG(), 40, CARD), ('unanswered than give an answer', R.REG(), 40, CARD), ('the evidence cannot support.', R.REG(), 40, CARD)] if not VI else
            [('ĐOẢN KIẾM', R.BOLD(), 52, GOLD), ('Đồng, sắt · dài 61 cm', R.BOLD(), 40, WHITE),
             ('Việt Nam, khoảng TK 5–2 TCN', R.REG(), 40, CARD), ('The Metropolitan Museum of Art · 2000.139', R.REG(), 40, CARD),
             ('Ảnh: miền công cộng · Thẻ: đồ họa tự làm', R.REG(), 40, CARD), None,
             ('Kịch bản & kiểm chứng: Objects of Asia', R.REG(), 40, GOLD), ('Giọng đọc: AI', R.REG(), 40, CARD), None,
             ('Follow Objects of Asia', R.BOLD(), 46, WHITE), None,
             ('Thà để ngỏ một câu hỏi còn hơn', R.REG(), 40, CARD), ('đưa ra câu trả lời mà bằng chứng', R.REG(), 40, CARD), ('không bảo vệ được.', R.REG(), 40, CARD)])
    y = 400
    for r in rows:
        if r is None: dr.line([(150, y + 6), (930, y + 6)], fill=R.CARD_LINE + (180,), width=2); y += 26; continue
        txt, fn, size, col = r; dr.text((540, y), txt, font=ImageFont.truetype(fn, size), fill=col + (255,), anchor='mt'); y += size + 20
    return L
END_CARD = _end_card()

def sc8(vo, d):
    """[FX-01] [FX-07] [FX-10] The whole sword in a strong slow push while the channel's line is said, a glass signature card slides in (FX-07), then the two-layer museum card for 4 s with SFX-07 (FX-10)."""
    t_b = R.at(vo, d, 'Objects of Asia'); t_card = d - 4.0
    K = [(0, R.wide(SW)), (t_card, R.wide(SW, 0.18))]
    R.sound('card', max(0.4, t_b - 0.1)); R.sound('chime', t_b + 0.3)
    R.sound('card', max(0.5, t_card - 0.1)); R.sound('linger', t_card, 4.0)    # CH-11 (owner, 2026-11-11): SFX-07 under the last 4 s of every AMN-8 video
    def f(t):
        fr = R.crossfade(lambda tt: go(SW, K, tt), lambda tt: END_CARD.copy(), t, t_card - 0.4, 0.8)
        _open(fr, t, DARK)
        if t < t_card - 0.3:
            R.put(fr, R.text(SRC_01, 'credit'), R.fade(t, 0.2, t_card - 0.2))
            card_in(fr, [('OBJECTS OF ASIA', True, 40, GOLD), (tr('Each artifact, one thing most people miss.', 'Mỗi cổ vật, một điều ít ai để ý.'), False, 32, WHITE),
                         (tr('Real museum pieces, every claim sourced.', 'Hiện vật thật, thông tin có nguồn.'), False, 32, CARD), (tr('Follow to find the next one.', 'Follow để khám phá vật tiếp theo.'), True, 34, GOLD)],
                    t, max(0.5, t_b - 0.1), t_card - 0.4, y=620, w=900)
        return fr
    return f

SEGMENTS = {1: (8, sc1, 'sc1.mp4'), 2: (12, sc2, 'sc2.mp4'), 3: (14, sc3, 'sc3.mp4'), 4: (13, sc4, 'sc4.mp4'), 5: (14, sc5, 'sc5.mp4'),
            6: (11, sc6, 'sc6.mp4'), 7: (14, sc7, 'sc7.mp4'), 8: (12, sc8, 'sc8.mp4')}
if __name__ == '__main__':
    R.run(os.path.join(VID, 'vi') if VI else VID, SEGMENTS, sys.argv[1], sys.argv[2:])
