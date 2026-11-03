#!/usr/bin/env python3
"""Draw the pilot-video data graphics from the sourced fact table (S-1 v3).

Run:  python3 Docs/Assets/Graphics/make_graphics.py
Needs Pillow and the Inter font (path below). Every number comes from a fact row
in Docs/Project-Management/Initiation-phase/De-risk/S1_baiyin-fact-freeze.md.
The graphics are original drawings made from data; no third-party image is used.
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/opentype/inter/"
W, H = 1920, 1080
BG, FG, MUTED, ACCENT, GRID = (14, 17, 22), (236, 236, 236), (139, 148, 158), (229, 72, 77), (48, 54, 61)
SOURCE = "Source: official investigation report, Gansu provincial joint investigation team, 2021"


def font(size, bold=False):
    return ImageFont.truetype(FONT_DIR + ("Inter-Bold.otf" if bold else "Inter-Regular.otf"), size)


def canvas():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def text(d, xy, s, size=32, fill=FG, bold=False, anchor="la"):
    d.text(xy, s, font=font(size, bold), fill=fill, anchor=anchor)


def footer(d, note=None):
    text(d, (80, H - 70), SOURCE, 24, MUTED)
    if note:
        text(d, (80, H - 105), note, 24, MUTED)


# 1. Elevation profile (F-58, F-18, F-19, F-20)
def elevation():
    img, d = canvas()
    text(d, (80, 60), "The route: where the altitude was", 54, bold=True)
    text(d, (80, 130), "100 km race, 22 May 2021 (checkpoint altitudes, metres above sea level)", 30, MUTED)
    pts = [(0, 1595, "Start"), (13, 1589, "CP1"), (24, 1347, "CP2"), (32.5, 2230, "CP3"), (38, 1932, "CP4"),
           (45, 2285, "Supply"), (54.5, 1852, "CP5"), (62.4, 1679, "CP6"), (75.5, 1861, "CP7"), (82.5, 1886, "CP8"),
           (96.07, 1358, "Finish")]
    x0, x1, y0, y1 = 160, 1800, 270, 880
    amin, amax = 1100, 2400
    X = lambda km: x0 + km / 96.07 * (x1 - x0)
    Y = lambda a: y1 - (a - amin) / (amax - amin) * (y1 - y0)
    for a in (1400, 1600, 1800, 2000, 2200):
        d.line([(x0, Y(a)), (x1, Y(a))], fill=GRID, width=1)
        text(d, (x0 - 16, Y(a)), f"{a:,} m", 24, MUTED, anchor="rm")
    for km in range(0, 100, 20):
        d.line([(X(km), y1), (X(km), y1 + 12)], fill=MUTED, width=2)
        text(d, (X(km), y1 + 22), f"{km} km", 24, MUTED, anchor="ma")
    line = [(X(k), Y(a)) for k, a, _ in pts]
    d.line(line, fill=(200, 205, 210), width=5, joint="curve")
    seg = [(X(24), Y(1347)), (X(32.5), Y(2230))]
    d.line(seg, fill=ACCENT, width=9)
    off = {"Start": (0, -84), "CP1": (0, -84), "CP2": (0, 36), "CP3": (0, -84), "CP4": (0, 36), "Supply": (0, -84),
           "CP5": (0, 36), "CP6": (0, 36), "CP7": (0, 36), "CP8": (0, -84), "Finish": (0, 36)}
    for (km, a, name), (px, py) in zip(pts, line):
        hot = name == "CP3"
        d.ellipse([px - 11, py - 11, px + 11, py + 11], fill=ACCENT if hot else FG)
        dx, dy = off[name]
        text(d, (px + dx, py + dy), name, 28, ACCENT if hot else FG, bold=True, anchor="ma")
        text(d, (px + dx, py + dy + (30 if dy > 0 else 32)), f"{a:,} m", 24, ACCENT if hot else MUTED, anchor="ma")
    text(d, (X(30.5), Y(1560)), "+883 m", 44, ACCENT, bold=True, anchor="lm")
    text(d, (X(30.5), Y(1560) + 48), "in 8.5 km", 30, ACCENT, anchor="lm")
    text(d, (X(32.5) - 34, Y(2230)), "No supply point", 32, ACCENT, bold=True, anchor="rm")
    footer(d, "Straight lines join the checkpoint altitudes; the terrain between points is not shown.")
    img.save(os.path.join(OUT, "01_elevation_profile.png"))


# 2. What each checkpoint had (F-59, F-20)
def staffing():
    img, d = canvas()
    text(d, (80, 60), "What each checkpoint had", 54, bold=True)
    text(d, (80, 130), "Volunteers, medical staff, ambulance and supply point", 30, MUTED)
    rows = [("CP1", "13", "1,589", 8, 3, 1, True), ("CP2", "24", "1,347", 7, 3, 1, True), ("CP3", "32.5", "2,230", 2, 0, 0, False),
            ("CP4", "38", "1,932", 5, 3, 1, True), ("Supply", "45", "2,285", 4, 3, 1, True), ("CP5", "54.5", "1,852", 5, 3, 1, True),
            ("CP6", "62.4", "1,679", 8, 3, 1, True), ("CP7", "75.5", "1,861", 7, 3, 1, True)]
    cols = [(80, "Point"), (330, "Km"), (520, "Altitude (m)"), (800, "Volunteers"), (1100, "Medical staff"), (1430, "Ambulance"), (1680, "Supply")]
    y = 200
    for x, name in cols:
        text(d, (x, y), name, 28, MUTED, bold=True)
    d.line([(80, y + 50), (1840, y + 50)], fill=GRID, width=2)
    y += 60
    for name, km, alt, vol, med, amb, sup in rows:
        hot = name == "CP3"
        if hot:
            d.rectangle([60, y - 10, 1860, y + 62], fill=(60, 24, 28))
        c = ACCENT if hot else FG
        vals = [name, km, alt, str(vol), str(med), str(amb), "yes" if sup else "NONE"]
        for (x, _), v in zip(cols, vals):
            text(d, (x, y), v, 38, c, bold=hot)
        y += 78
    footer(d, "Medical staff and ambulance counts are given in the report only for the points shown (CP8 and CP9 omitted).")
    img.save(os.path.join(OUT, "02_checkpoint_staffing.png"))


# 3. Day-1 timeline to scale (F-25, F-31..F-40)
def timeline_day1():
    img, d = canvas()
    text(d, (80, 60), "22 May 2021: the first hours", 54, bold=True)
    text(d, (80, 130), "Times from the investigation report; the line is to scale (09:00 to 16:30)", 30, MUTED)
    x0, x1, yl = 140, 1780, 580
    minutes = lambda h, m: h * 60 + m
    t0, t1 = minutes(9, 0), minutes(16, 30)
    X = lambda t: x0 + (t - t0) / (t1 - t0) * (x1 - x0)
    d.line([(x0, yl), (x1, yl)], fill=MUTED, width=4)
    for h in range(9, 17):
        d.line([(X(minutes(h, 0)), yl - 10), (X(minutes(h, 0)), yl + 10)], fill=MUTED, width=3)
        text(d, (X(minutes(h, 0)), yl + 22), f"{h}:00", 24, MUTED, anchor="ma")
    ev = [((9, 0), "Start", "up", 120, "m"), ((10, 30), "Rain begins", "down", 150, "m"),
          ((11, 50), "First GPS call for help: no answer", "down", 330, "r"), ((12, 17), "Organisers receive calls", "up", 120, "r"),
          ((12, 30), "Photo: ten people huddled", "down", 150, "l"), ((12, 56), "Emergency line call", "up", 340, "m"),
          ((14, 10), "Many runners quit. No order to stop the race", "up", 120, "m"),
          ((15, 10), "Resident reports two runners down", "down", 150, "m"), ((15, 34), "Firefighters dispatched", "up", 340, "m"),
          ((16, 23), "Helicopter requested", "up", 120, "m")]
    for (h, m), label, way, reach, al in ev:
        x = X(minutes(h, m))
        up = way == "up"
        yt = yl - reach if up else yl + reach
        hot = "stop" in label or "no answer" in label
        c = ACCENT if hot else FG
        d.line([(x, yl), (x, yt + (30 if up else -6))], fill=c if hot else GRID, width=2)
        d.ellipse([x - 9, yl - 9, x + 9, yl + 9], fill=c)
        anc = {"m": "ma", "r": "ra", "l": "la"}[al]
        tx = x + {"m": 0, "r": 14, "l": -14}[al]
        if up:
            text(d, (tx, yt - 46), f"{h:02d}:{m:02d}", 30, c, bold=True, anchor=anc)
            text(d, (tx, yt - 4), label, 24, c, anchor=anc)
        else:
            text(d, (tx, yt - 4), label, 24, c, anchor=anc)
            text(d, (tx, yt + 28), f"{h:02d}:{m:02d}", 30, c, bold=True, anchor=anc)
    footer(d)
    img.save(os.path.join(OUT, "03_timeline_day1.png"))


# 4. Rescue steps, not to scale (F-40..F-43)
def timeline_rescue():
    img, d = canvas()
    text(d, (80, 60), "The search", 54, bold=True)
    text(d, (80, 130), "Times from the investigation report; steps are not to scale", 30, MUTED)
    steps = [("16:50", "Military helicopter requested; weather does not allow it to fly"),
             ("17:00", "County party secretary and nine villagers search; three runners found about 1 km from CP3"),
             ("19:00", "139 people safe, 33 out of contact"),
             ("21:26", "Four found near CP3: three did not survive, one injured"),
             ("22:20", "Provincial leaders arrive; on-site command post set up"),
             ("01:30 (23 May)", "Four more found between CP2 and CP3"),
             ("~06:00", "Army helicopter arrives; 12 sorties"),
             ("09:10", "Last missing runner found"),
             ("12:00", "Rescue declared over")]
    y = 220
    for i, (t, s) in enumerate(steps):
        c = ACCENT if t == "21:26" else FG
        d.ellipse([140, y + 12, 160, y + 32], fill=c)
        if i < len(steps) - 1:
            d.line([(150, y + 34), (150, y + 88)], fill=GRID, width=3)
        text(d, (200, y), t, 34, c, bold=True)
        text(d, (520, y), s, 32, c)
        y += 92
    footer(d)
    img.save(os.path.join(OUT, "04_rescue_steps.png"))


# 5. Weather card (F-26, F-27, F-28)
def weather():
    img, d = canvas()
    text(d, (80, 60), "The weather", 54, bold=True)
    text(d, (80, 130), "Between checkpoints 2 and 3, around noon", 30, MUTED)
    cards = [("-5 to -3 °C", "felt temperature (wind and rain on wet skin)"), ("Force 6-7", "average wind; gusts to force 8-9"),
             ("11:00-12:00", "heaviest rain; 3-5 mm in total on the CP2-CP4 stretch")]
    x = 80
    for big, small in cards:
        d.rectangle([x, 260, x + 540, 760], outline=GRID, width=3)
        text(d, (x + 270, 400), big, 64, ACCENT, bold=True, anchor="ma")
        import textwrap
        for i, line in enumerate(textwrap.wrap(small, 28)):
            text(d, (x + 270, 520 + i * 44), line, 32, FG, anchor="ma")
        x += 590
    text(d, (80, 820), "The report says this did not reach the standard of an extreme weather event, but had a major impact on this race.", 30, MUTED)
    footer(d)
    img.save(os.path.join(OUT, "05_weather.png"))


if __name__ == "__main__":
    elevation(); staffing(); timeline_day1(); timeline_rescue(); weather()
    print("done")
