#!/usr/bin/env python3
"""Make a plate that shows a whole horizontal scroll cut into rows (reading order from the first row to the last), 1920 x 1080, on a dark warm backdrop, with a gold ruler and a length label.

Usage: scroll_rows.py OUT.jpg scroll.jpg ROWS LABEL [--reverse]
The rows are equal parts of the picture, the first row is the right end when `--reverse` is given (a scroll that opens from the right).
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
W, H, MX, GAP = 1920, 1080, 110, 26
TOP, MID, BOT = (22, 19, 15), (40, 34, 27), (58, 50, 38)
GOLD = (204, 170, 88)
FONT = Path(__file__).resolve().parents[4] / "Docs" / "Resources" / "Fonts" / "BeVietnamPro-Bold.ttf"


def main() -> None:
    out, src, rows, label = Path(sys.argv[1]), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    reverse = "--reverse" in sys.argv
    pic = Image.open(src).convert("RGB")
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        a, b, u = (TOP, MID, t / 0.5) if t < 0.5 else (MID, BOT, (t - 0.5) / 0.5)
        d.line((0, y, W, y), fill=tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3)))
    rw = W - 2 * MX
    seg = pic.width / rows
    rh = round(rw * pic.height / seg)
    total = rows * rh + (rows - 1) * GAP
    y0 = (H - total - 130) // 2
    for k in range(rows):
        i = rows - 1 - k if reverse else k
        part = pic.crop((round(i * seg), 0, round((i + 1) * seg), pic.height)).resize((rw, rh), Image.LANCZOS)
        im.paste(part, (MX, y0 + k * (rh + GAP)))
    yr = y0 + total + 44
    d.line((MX, yr, W - MX, yr), fill=GOLD, width=3)
    for x in (MX, W - MX):
        d.line((x, yr - 14, x, yr + 14), fill=GOLD, width=3)
    d.text((W // 2, yr + 52), label, font=ImageFont.truetype(str(FONT), 48), fill=GOLD, anchor="mm")
    im.save(out, quality=93)
    print(out)


if __name__ == "__main__":
    main()
