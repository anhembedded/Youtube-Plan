"""Museum-label plates for AMN-8 (PRO-003, D-111): the route map, the three-step process plate and the two timeline rulers of the Southern Tour video,
drawn as stills that fill in step by step (a route drawn city by city, plates that appear one after the other, markers that appear on a ruler).

Interim tool, like maps.py: it stands in until vidkit draws these plates itself (PRO-003 phase 2). The palette and the type roles are the AMN-8 identity of PRO-003.

    python museum_plates.py <out_dir> [--cache <dir>] [--images <video images dir>]
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import tempfile
import urllib.request
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
FONTS = ROOT / "Docs" / "Resources" / "Fonts"
NE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
W, H = 1920, 1080
INK, PAPER, HAIR = (31, 31, 33), (243, 240, 233), (120, 120, 118)
GILT, GILT_DEEP, LAND, COAST, RIVER = (206, 175, 91), (150, 122, 52), (226, 222, 212), (92, 90, 86), (128, 142, 152)
GREY = ((92, 92, 92), (171, 171, 171), (207, 207, 207))         # museum backdrop, top, middle (at 35 %), bottom (banner of the channel)
NO_GO = {"Hoàng Sa": (110.9, 113.0, 15.6, 17.2), "Trường Sa": (111.0, 118.0, 6.0, 12.2)}   # D-022: a frame never reaches these boxes
RIVER_LABEL = (96, 110, 122)
SANS_B, SANS, SERIF, SERIF_B, SERIF_I = ("BeVietnamPro-Bold.ttf", "BeVietnamPro-Regular.ttf", "SourceSerif4-Regular.ttf", "SourceSerif4-Semibold.ttf", "SourceSerif4-It.ttf")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONTS / name), size)


def spaced(d: ImageDraw.ImageDraw, xy, text: str, fnt, fill, space: float = 0.0, anchor: str = "l") -> None:
    """Text with letter spacing; anchor `l`, `m` or `r` on the x of `xy`."""
    x, y = xy
    width = sum(d.textlength(c, font=fnt) + space for c in text) - space
    x -= {"l": 0, "m": width / 2, "r": width}[anchor]
    for c in text:
        d.text((x, y), c, font=fnt, fill=fill)
        x += d.textlength(c, font=fnt) + space


def wrapped(d, x, y, text, fnt, fill, width, line=1.3) -> int:
    """Draw text wrapped to `width`; return the y under the last line."""
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    for i, t in enumerate(lines):
        d.text((x, y + i * fnt.size * line), t, font=fnt, fill=fill)
    return round(y + len(lines) * fnt.size * line)


def backdrop() -> Image.Image:
    """The grey seamless backdrop of the museum photographs, as in the channel banner."""
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        a, b, u = (GREY[0], GREY[1], t / 0.35) if t < 0.35 else (GREY[1], GREY[2], (t - 0.35) / 0.65)
        d.line((0, y, W, y), fill=tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3)))
    return im


def plate(box=(110, 90, 1810, 990)):
    im = backdrop()
    d = ImageDraw.Draw(im)
    d.rectangle(box, fill=PAPER, outline=HAIR)
    return im, d


def cover(im: Image.Image, w: int, h: int, cx: float = .5, cy: float = .5) -> Image.Image:
    s = max(w / im.size[0], h / im.size[1])
    r = im.resize((round(im.size[0] * s) + 1, round(im.size[1] * s) + 1), Image.LANCZOS)
    x, y = round((r.size[0] - w) * cx), round((r.size[1] - h) * cy)
    return r.crop((x, y, x + w, y + h))


SILK = {"INK": (44, 36, 28), "PAPER": (238, 229, 203), "HAIR": (132, 117, 92), "GILT": (196, 160, 78), "GILT_DEEP": (140, 108, 44),
        "LAND": (221, 208, 170), "COAST": (96, 80, 56), "RIVER": (112, 138, 124), "GREY": ((40, 34, 27), (88, 76, 58), (118, 104, 80))}


def use_silk() -> None:
    """Warm palette taken from the silk and pigments of the scroll paintings (cream paper, umber ink, jade rivers, a dark umber backdrop)."""
    globals().update(SILK)
    globals()["RIVER_LABEL"] = (92, 118, 104)


LANG = "vi"          # "vi" (default) or "en": the language of the words on the plates


def L(vi: str, en: str) -> str:
    """The text of the current language."""
    return en if LANG == "en" else vi


CITY_EN = {"Bắc Kinh": "Beijing", "Tế Nam": "Jinan", "Thái Sơn": "Mount Tai", "Dương Châu": "Yangzhou", "Nam Kinh": "Nanjing", "Tô Châu": "Suzhou", "Hàng Châu": "Hangzhou"}


def city_name(name: str) -> str:
    return CITY_EN[name] if LANG == "en" else name


def mark(d, x: int, y: int, r: int = 8) -> None:
    d.ellipse((x - r, y - r, x + r, y + r), fill=PAPER, outline=INK, width=3)


# --- map (VA-05) -----------------------------------------------------------------------------------------------------------------------------------------

CITIES = [("Bắc Kinh", 116.40, 39.90, (-16, -38, "r")), ("Tế Nam", 117.00, 36.67, (-18, -14, "r")), ("Thái Sơn", 117.10, 36.25, (18, 2, "l")),
          ("Dương Châu", 119.42, 32.39, (18, -34, "l")), ("Nam Kinh", 118.80, 32.06, (-18, -12, "r")), ("Tô Châu", 120.62, 31.30, (18, -14, "l")),
          ("Hàng Châu", 120.16, 30.27, (18, 2, "l"))]
WINDOW = (103.0, 128.4, 27.3, 42.0)                              # lon0, lon1, lat0, lat1 of the map frame
MAP_BOX = (170, 190, 1250, 930)


def natural_earth(cache: Path, name: str, minimum: int) -> dict:
    path = cache / name
    if not path.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(NE + name, timeout=120) as r:
            data = r.read()
        if len(data) < minimum:
            sys.exit(f"{name}: download too small ({len(data)} bytes)")
        path.write_bytes(data)
    return json.loads(path.read_text(encoding="utf-8"))


def check_window() -> None:
    lon0, lon1, lat0, lat1 = WINDOW
    for name, (a, b, c, d) in NO_GO.items():
        if lon0 < b and lon1 > a and lat0 < d and lat1 > c:
            sys.exit(f"map window reaches {name}: move or zoom the map")


def base_map(cache: Path) -> Image.Image:
    """The plate with land, coast and the two rivers, no cities (drawn at 2x then reduced)."""
    check_window()
    lon0, lon1, lat0, lat1 = WINDOW
    x0, y0, x1, y1 = MAP_BOX
    kx, ky = (x1 - x0) / (lon1 - lon0), (y1 - y0) / (lat1 - lat0)
    layer = Image.new("RGB", ((x1 - x0) * 2, (y1 - y0) * 2), PAPER)
    ld = ImageDraw.Draw(layer)
    to = lambda lon, lat: ((lon - lon0) * kx * 2, (lat1 - lat) * ky * 2)
    for ft in natural_earth(cache, "ne_50m_land.geojson", 1_000_000)["features"]:
        g = ft["geometry"]
        for poly in (g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]):
            ring = poly[0]
            if max(c[0] for c in ring) < lon0 - 1 or min(c[0] for c in ring) > lon1 + 1 or max(c[1] for c in ring) < lat0 - 1 or min(c[1] for c in ring) > lat1 + 1:
                continue
            ld.polygon([to(*c[:2]) for c in ring], fill=LAND, outline=COAST, width=3)
    for ft in natural_earth(cache, "ne_50m_rivers_lake_centerlines.geojson", 500_000)["features"]:
        if (ft["properties"].get("name") or "") not in ("Huang", "Chang Jiang", "Yangtze"):
            continue
        g = ft["geometry"]
        for line in (g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]):
            pts = [to(*c[:2]) for c in line if lon0 - 1 < c[0] < lon1 + 1 and lat0 - 1 < c[1] < lat1 + 1]
            if len(pts) > 1:
                ld.line(pts, fill=RIVER, width=3)
    im, d = plate()
    im.paste(layer.resize((x1 - x0, y1 - y0), Image.LANCZOS), (x0, y0))
    d.rectangle(MAP_BOX, outline=INK, width=2)
    for k, x in enumerate(range(x0, x1, 24)):                                             # neatline divided into black and white pieces
        d.rectangle((x, y0 - 7, min(x + 24, x1), y0), fill=INK if k % 2 == 0 else PAPER, outline=INK)
    for lon in range(104, 128, 4):
        x = x0 + (lon - lon0) * kx
        d.line((x, y1, x, y1 + 8), fill=INK, width=2)
        spaced(d, (x, y1 + 12), f"{lon}°E", font(SANS, 20), HAIR, 0, "m")
    for lat in range(28, 42, 3):
        y = y0 + (lat1 - lat) * ky
        d.line((x0 - 8, y, x0, y), fill=INK, width=2)
        spaced(d, (x0 - 14, y - 12), f"{lat}°N", font(SANS, 20), HAIR, 0, "r")
    spaced(d, (x0 + (109.6 - lon0) * kx, y0 + (lat1 - 41.4) * ky), L("HOÀNG HÀ", "YELLOW RIVER"), font(SERIF_I, 24), RIVER_LABEL, 3)
    spaced(d, (x0 + (108.0 - lon0) * kx, y0 + (lat1 - 31.7) * ky), L("TRƯỜNG GIANG", "YANGZI RIVER"), font(SERIF_I, 24), RIVER_LABEL, 3)
    km = lambda k: k / (111.32 * math.cos(math.radians(35))) * kx                          # kilometres at latitude 35
    sx, sy = x0 + 30, y1 - 58
    for k in range(4):
        d.rectangle((sx + km(100) * k, sy, sx + km(100) * (k + 1), sy + 12), fill=INK if k % 2 == 0 else PAPER, outline=INK)
    for k, label in enumerate(["0", "200", "400 km"]):
        spaced(d, (sx + km(200) * k, sy + 18), label, font(SANS, 20), INK, 0, "m")
    return im


def map_step(base: Image.Image, shown: int, route: bool = True) -> Image.Image:
    """The base plate with the first `shown` cities, the dashed route between them and the legend up to that city."""
    im = base.copy()
    d = ImageDraw.Draw(im)
    lon0, lon1, lat0, lat1 = WINDOW
    x0, y0, x1, y1 = MAP_BOX
    pt = lambda c: (x0 + (c[1] - lon0) * (x1 - x0) / (lon1 - lon0), y0 + (lat1 - c[2]) * (y1 - y0) / (lat1 - lat0))
    for a, b in zip(CITIES[:shown], CITIES[1:shown] if route else []):
        (ax, ay), (bx, by) = pt(a), pt(b)
        n = max(round(math.hypot(bx - ax, by - ay) // 14), 1)
        for k in range(0, n, 2):
            d.line((ax + (bx - ax) * k / n, ay + (by - ay) * k / n, ax + (bx - ax) * (k + 1) / n, ay + (by - ay) * (k + 1) / n), fill=INK, width=4)
    for i, c in enumerate(CITIES[:shown], 1):
        x, y = pt(c)
        mark(d, round(x), round(y), 14)
        spaced(d, (round(x), round(y) - 10), str(i), font(SANS_B, 17), INK, 0, "m")
        dx, dy, side = c[3]
        spaced(d, (x + dx, y + dy), city_name(c[0]).upper(), font(SERIF_B, 24), INK, 1.5, "r" if side == "r" else "l")
    cx = 1320
    spaced(d, (cx, 170), "FIG. 1", font(SANS_B, 20), GILT_DEEP, 3)
    y = wrapped(d, cx, 204, L("Tuyến tuần phương Nam, 1689", "The southern tour route, 1689"), font(SERIF_B, 35), INK, 480, 1.18)
    y = wrapped(d, cx, y + 8, L("Sơ đồ: các thành phố nêu trong nguồn; đoạn nối giữa chúng không lấy từ hồ sơ.", "Diagram: the cities named in the sources; the lines between them are not taken from the records."), font(SERIF, 24), (70, 70, 70), 470, 1.3)
    d.line((cx, y + 14, 1760, y + 14), fill=HAIR, width=1)
    y += 36
    for i, c in enumerate(CITIES[:shown], 1):
        d.ellipse((cx, y + 3, cx + 30, y + 33), outline=INK, width=2)
        spaced(d, (cx + 15, y + 6), str(i), font(SANS_B, 18), INK, 0, "m")
        d.text((cx + 46, y), city_name(c[0]), font=font(SERIF_B if c[0] == "Thái Sơn" else SERIF, 28), fill=INK)
        y += 46
    wrapped(d, cx, 800, L("Đường mảnh: Hoàng Hà và Trường Giang. Bản đồ miền công cộng (Natural Earth), không vẽ biên giới quốc gia.", "Thin lines: the Yellow River and the Yangzi. Public-domain map data (Natural Earth); no national borders drawn."), font(SERIF_I, 20), (90, 90, 90), 470, 1.3)
    spaced(d, (cx, 940), "OBJECTS OF ASIA", font(SANS_B, 18), HAIR, 3)
    return im


# --- process plates (VA-06) -------------------------------------------------------------------------------------------------------------------------------

def process_step(images: Path, shown: int) -> Image.Image:
    """Plates 1 to `shown` of the three steps from draft to scroll."""
    im, d = plate()
    spaced(d, (170, 140), "FIG. 2", font(SANS_B, 20), GILT_DEEP, 3)
    d.text((170, 172), L("Từ bản nháp đến cuộn lụa", "From draft to silk scroll"), font=font(SERIF_B, 46), fill=INK)
    d.text((170, 238), L("Ba bước theo dự án của Bảo tàng Metropolitan và Đại học Columbia. Hình là minh họa, không phải bản nháp của bộ tranh.", "Three steps, after the Metropolitan Museum and Columbia University project. The pictures are illustrations, not drafts of this set."), font=font(SERIF, 24), fill=(70, 70, 70))
    tw, th, gap, y0 = 460, 420, 100, 310
    parts = [("1", L("Bản nháp cỡ thật, vẽ trên giấy", "Full-size draft on paper"), Image.open(images / "VA-23_ink-on-paper-landscape-leaf-1989.142.jpg").convert("RGB"), (.5, .35), L("Minh họa: tranh mực trên giấy · Met 1989.142", "Illustration: ink on paper · Met 1989.142")),
             ("2", L("Trình hoàng đế duyệt", "Shown to the emperor for approval"), Image.open(images / "VA-15_portrait-of-kangxi-emperor-42.141.2.jpg").convert("RGB").crop((330, 0, 2226, 4000)), (.5, .12), L("Minh họa: chân dung, tên theo hồ sơ Met · 42.141.2", "Illustration: portrait, titled as in the Met record · 42.141.2")),
             ("3", L("Bản chính trên lụa, màu khoáng", "Final painting on silk"), Image.open(images / "VA-07_kangxi-scroll3-1979.5-riders-brushwork-crop.jpg").convert("RGB"), (.5, .5), L("Cuộn ba, chi tiết · Met 1979.5a–d", "Scroll three, detail · Met 1979.5a–d"))]
    for i, (n, title, pic, (cx, cy), cap) in enumerate(parts[:shown]):
        x = 170 + i * (tw + gap)
        im.paste(cover(pic, tw, th, cx, cy), (x, y0))
        d.rectangle((x, y0, x + tw, y0 + th), outline=INK, width=2)
        d.ellipse((x - 18, y0 - 18, x + 18, y0 + 18), fill=PAPER, outline=INK, width=3)
        spaced(d, (x, y0 - 11), n, font(SANS_B, 22), INK, 0, "m")
        wrapped(d, x, y0 + th + 20, title, font(SERIF_B, 28), INK, tw, 1.2)
        wrapped(d, x, y0 + th + 92, cap, font(SERIF_I, 20), (90, 90, 90), tw, 1.25)
        if i > 0:
            ax = x - gap + 14
            d.line((ax, y0 + th // 2, ax + gap - 40, y0 + th // 2), fill=INK, width=2)
            d.polygon([(ax + gap - 40, y0 + th // 2 - 8), (ax + gap - 22, y0 + th // 2), (ax + gap - 40, y0 + th // 2 + 8)], fill=INK)
    if shown == 3:
        d.line((170, 900, 1750, 900), fill=HAIR, width=1)
        d.text((170, 922), L("Cả bộ mười hai cuộn mất khoảng tám năm.", "The whole set of twelve scrolls took about eight years."), font=font(SERIF, 26), fill=INK)
    spaced(d, (1750, 930), "OBJECTS OF ASIA", font(SANS_B, 18), HAIR, 3, "r")
    return im


# --- timeline rulers (VA-08a, VA-08b) -----------------------------------------------------------------------------------------------------------------------

RULER_Y, X0, PX = 640, 170, 11.0


def ruler_x(year: float) -> float:
    return X0 + (year - 1680) * PX if year <= 1780 else 1700.0                              # 1979 sits after the scale break


def ruler() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    im, d = plate((110, 200, 1810, 880))
    y = RULER_Y
    xa, xb = ruler_x(1680), ruler_x(1780)
    d.rectangle((xa, y, xb, y + 24), fill=PAPER, outline=INK, width=2)
    for yr in range(1680, 1781, 5):
        tall = 24 if yr % 50 == 0 else 16 if yr % 10 == 0 else 8
        d.line((ruler_x(yr), y + 24, ruler_x(yr), y + 24 + tall), fill=INK, width=2 if yr % 10 == 0 else 1)
        if yr % 20 == 0:
            spaced(d, (ruler_x(yr), y + 56), str(yr), font(SANS, 20), HAIR, 0, "m")
    d.line((xb, y + 12, xb + 30, y + 12), fill=INK, width=2)
    for dx in (-6, 6):
        d.line((xb + 15 + dx - 6, y - 4, xb + 15 + dx + 6, y + 28), fill=INK, width=2)
    d.rectangle((xb + 50, y, 1780, y + 24), fill=PAPER, outline=INK, width=2)
    return im, d


def event(d, year: float, label: str, note: str, level: int, side: str = "l") -> None:
    x, y = ruler_x(year), RULER_Y
    top = y - 78 - level * 74
    d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=GILT, outline=INK, width=2)
    d.line((x, y - 9, x, top), fill=INK, width=1)
    nw = d.textlength(note, font=font(SERIF, 22))
    if side == "r":
        spaced(d, (x - 12, top - 6), label, font(SANS_B, 22), INK, 1.4, "r")
        d.text((x - 12 - nw, top + 24), note, font=font(SERIF, 22), fill=(80, 80, 80))
    else:
        spaced(d, (x + 12, top - 6), label, font(SANS_B, 22), INK, 1.4)
        d.text((x + 12, top + 24), note, font=font(SERIF, 22), fill=(80, 80, 80))


def timeline_a(step: int) -> Image.Image:
    """Silence of the record: 1698 (the date of scroll three) to 1979 (the year the museum bought it)."""
    im, d = ruler()
    spaced(d, (170, 240), "FIG. 3", font(SANS_B, 20), GILT_DEEP, 3)
    d.text((170, 272), "Cuộn ba và khoảng im lặng của hồ sơ", font=font(SERIF_B, 42), fill=INK)
    event(d, 1698, "KHOẢNG 1698", "niên đại cuộn ba (Vương Huy)", 0)
    if step >= 1:
        bx0, bx1, by = ruler_x(1698), ruler_x(1979), RULER_Y + 108
        d.line((bx0, by, bx1, by), fill=INK, width=2)
        for x in (bx0, bx1):
            d.line((x, by - 9, x, by), fill=INK, width=2)
        for k in range(round(bx0) + 6, round(bx1), 10):
            d.line((k, by + 6, k + 8, by + 14), fill=(150, 150, 146), width=1)
        spaced(d, ((bx0 + bx1) / 2, by + 26), "1698 đến 1979: hồ sơ không nói ai đã giữ cuộn tranh", font(SERIF_I, 28), INK, 0.4, "m")
    if step >= 2:
        event(d, 1979, "1979", "Met mua cuộn ba", 0, "r")
    spaced(d, (1750, 840), "OBJECTS OF ASIA", font(SANS_B, 18), HAIR, 3, "r")
    return im


def timeline_b(step: int) -> Image.Image:
    """The grandson: 1689 (first set), 1751 (first tour of Qianlong), 1764 to 1770 (his set)."""
    im, d = ruler()
    spaced(d, (170, 240), "FIG. 4", font(SANS_B, 20), GILT_DEEP, 3)
    d.text((170, 272), "Hai chuyến tuần, hai bộ tranh", font=font(SERIF_B, 42), fill=INK)
    event(d, 1689, "1689", "chuyến tuần thứ hai của Khang Hy", 0)
    if step >= 1:
        event(d, 1751, "1751", "Càn Long đi tuần lần đầu", 1, "r")
        ya = RULER_Y + 100
        a, b = ruler_x(1689), ruler_x(1751)
        d.line((a, ya, b, ya), fill=INK, width=2)
        for x, s in ((a, 1), (b, -1)):
            d.polygon([(x, ya), (x + 14 * s, ya - 6), (x + 14 * s, ya + 6)], fill=INK)
        spaced(d, ((a + b) / 2, ya + 14), "62 năm", font(SERIF_I, 28), INK, 0.4, "m")
    if step >= 2:
        a, b = ruler_x(1764), ruler_x(1770)
        d.rectangle((a, RULER_Y - 22, b, RULER_Y - 6), fill=GILT, outline=INK, width=2)
        spaced(d, (a + 40, RULER_Y - 232), "1764–1770", font(SANS_B, 22), INK, 1.4)
        d.text((a + 40, RULER_Y - 202), "bộ tranh của Càn Long, Từ Dương chỉ đạo", font=font(SERIF, 22), fill=(80, 80, 80))
        d.line((a + 20, RULER_Y - 22, a + 20, RULER_Y - 236), fill=INK, width=1)
    spaced(d, (1750, 840), "OBJECTS OF ASIA", font(SANS_B, 18), HAIR, 3, "r")
    return im


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("out", type=Path)
    ap.add_argument("--cache", type=Path, default=Path(tempfile.gettempdir()) / "amn8_natural_earth")
    ap.add_argument("--images", type=Path, default=ROOT / "Docs/Niches/AMN-8_Museum-Object-Stories/Videos/southern-tour-scrolls-2026/images")
    ap.add_argument("--tone", choices=("museum", "silk"), default="museum", help="silk: warm colours that match the silk of the paintings")
    ap.add_argument("--lang", choices=("vi", "en"), default="vi", help="language of the words on the plates; en writes files with `-en` in the name")
    a = ap.parse_args()
    global LANG
    LANG = a.lang
    if a.tone == "silk":
        use_silk()
        sfx_tone = "-silk"
    else:
        sfx_tone = ""
    sfx = ("-en" if a.lang == "en" else "") + ("-silk" if a.tone == "silk" else "")
    a.out.mkdir(parents=True, exist_ok=True)
    base = base_map(a.cache)
    for n in range(0, len(CITIES) + 1):
        map_step(base, n).save(a.out / f"VA-05_map-route-1689{sfx}_step{n}.jpg", quality=92)
    map_step(base, len(CITIES), route=False).save(a.out / f"VA-05_map-route-1689{sfx}_base.jpg", quality=92)
    for n in (1, 2, 3):
        process_step(a.images, n).save(a.out / f"VA-06_process-plates{sfx}_step{n}.jpg", quality=92)
    for n in (0, 1, 2):
        timeline_a(n).save(a.out / f"VA-08a_timeline-silence_step{n}.jpg", quality=92)
        timeline_b(n).save(a.out / f"VA-08b_timeline-two-sets_step{n}.jpg", quality=92)
    print(sorted(p.name for p in a.out.iterdir()))


if __name__ == "__main__":
    main()
