#!/usr/bin/env python3
"""Make a 1920 x 1080 plate of wide panels stacked from top to bottom, each with a small caption, on a dark warm backdrop.

Usage: stack_plate.py OUT.jpg image1 x0,y0,x1,y1 "Caption 1" image2 x0,y0,x1,y1 "Caption 2" ...   (a crop box for each image, all with the same aspect ratio)
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

Image.MAX_IMAGE_PIXELS = None
W, H, MX, GAP = 1920, 1080, 110, 34
TOP, MID, BOT = (22, 19, 15), (40, 34, 27), (58, 50, 38)
GOLD = (204, 170, 88)
FONT = Path(__file__).resolve().parents[4] / "Docs" / "Resources" / "Fonts" / "BeVietnamPro-Regular.ttf"


def main() -> None:
    out, rest = Path(sys.argv[1]), sys.argv[2:]
    items = [(rest[i], rest[i + 1], rest[i + 2]) for i in range(0, len(rest), 3)]
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        a, b, u = (TOP, MID, t / 0.5) if t < 0.5 else (MID, BOT, (t - 0.5) / 0.5)
        d.line((0, y, W, y), fill=tuple(round(a[i] + (b[i] - a[i]) * u) for i in range(3)))
    rw = W - 2 * MX
    boxes = [tuple(int(v) for v in box.split(",")) for _, box, _ in items]
    rh = round(rw * (boxes[0][3] - boxes[0][1]) / (boxes[0][2] - boxes[0][0]))
    cap = 44
    total = len(items) * (rh + cap) + (len(items) - 1) * GAP
    y = (H - total) // 2
    font = ImageFont.truetype(str(FONT), 30)
    for (path, _, caption), box in zip(items, boxes):
        im.paste(Image.open(path).convert("RGB").crop(box).resize((rw, rh), Image.LANCZOS), (MX, y))
        d.text((MX, y + rh + 8), caption, font=font, fill=GOLD)
        y += rh + cap + GAP
    im.save(out, quality=93)
    print(out)


if __name__ == "__main__":
    main()
