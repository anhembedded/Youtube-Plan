#!/usr/bin/env python3
"""Reusable Pillow compositor for AMN-13 Channel-vi (2D Comic + Polaroid Evidence Cards + Date Stamps).

Supports both vertical 9:16 (1080x1920) Shorts and horizontal 16:9 (1920x1080) Long-form cuts.
"""
import argparse
import os
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


def load_font(bold: bool, size: int, comic: bool = False):
    if comic:
        candidates = ["C:/Windows/Fonts/comicbd.ttf", "C:/Windows/Fonts/arialbd.ttf"]
    elif bold:
        candidates = ["C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/segoeui.ttf"]
    else:
        candidates = ["C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/segoeui.ttf"]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font, max_w: int) -> list[str]:
    words = text.split()
    lines, cur = [], ""
    for word in words:
        test = (cur + " " + word).strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def parse_size(size_str: str) -> tuple[int, int]:
    if size_str == "9:16":
        return (1080, 1920)
    if size_str == "16:9":
        return (1920, 1080)
    w, h = size_str.lower().split("x")
    return (int(w), int(h))


def cmd_fit(args) -> None:
    w, h = parse_size(args.size)
    im = Image.open(args.input).convert("RGB")
    if args.crop_margin > 0:
        mx = int(im.width * args.crop_margin)
        my = int(im.height * args.crop_margin)
        im = im.crop((mx, my, im.width - mx, im.height - my))
    out = ImageOps.fit(im, (w, h), method=Image.Resampling.LANCZOS)
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    out.save(args.output, quality=93)
    print(f"Saved {w}x{h} frame: {args.output}")


def cmd_polaroid(args) -> None:
    w, h = parse_size(args.size)
    bg = Image.open(args.bg).convert("RGBA").resize((w, h), Image.Resampling.LANCZOS)
    bg_dim = ImageEnhance.Brightness(bg).enhance(args.bg_dim)

    is_vertical = h > w
    target_doc_w = int(w * (0.76 if is_vertical else 0.48))
    max_doc_h = int(h * (0.30 if is_vertical else 0.50))

    doc = Image.open(args.doc).convert("RGBA")
    target_doc_h = min(max_doc_h, int(doc.height * (target_doc_w / doc.width)))
    doc = doc.resize((target_doc_w, target_doc_h), Image.Resampling.LANCZOS)

    card_w, card_h = target_doc_w + 64, target_doc_h + 185
    card = Image.new("RGBA", (card_w, card_h), (248, 244, 234, 255))
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, card_w - 1, card_h - 1], outline=(35, 35, 35, 255), width=4)
    draw.rectangle([28, 28, 28 + target_doc_w + 7, 28 + target_doc_h + 7], outline=(120, 110, 95, 255), width=2)
    card.paste(doc, (32, 32))

    font_main = load_font(True, 28)
    font_sub = load_font(False, 22)
    ty = target_doc_h + 50
    for line in wrap_text(draw, args.caption, font_main, target_doc_w):
        draw.text((34, ty), line, fill=(25, 25, 25, 255), font=font_main)
        ty += 34
    draw.text((34, target_doc_h + 132), args.source, fill=(95, 88, 78, 255), font=font_sub)

    tape = Image.new("RGBA", (180, 44), (235, 225, 195, 215))
    ImageDraw.Draw(tape).rectangle([0, 0, 179, 43], outline=(190, 180, 150, 225), width=2)

    shadow = Image.new("RGBA", (card_w + 30, card_h + 30), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle([15, 15, card_w + 15, card_h + 15], fill=(0, 0, 0, 145))
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))

    r_shadow = shadow.rotate(args.angle, expand=True, resample=Image.Resampling.BICUBIC)
    r_card = card.rotate(args.angle, expand=True, resample=Image.Resampling.BICUBIC)
    cx = (w - r_card.width) // 2 if is_vertical else int(w * 0.46)
    cy = args.top if args.top is not None else int(h * 0.14)

    bg_dim.alpha_composite(r_shadow, (cx + 8, cy + 12))
    bg_dim.alpha_composite(r_card, (cx, cy))
    bg_dim.alpha_composite(tape, (cx + (r_card.width - 180) // 2, cy - 18))
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    bg_dim.convert("RGB").save(args.output, quality=93)
    print(f"Saved Polaroid composite: {args.output}")


def cmd_date_stamp(args) -> None:
    img = Image.open(args.input).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font = load_font(True, args.font_size, comic=True)

    bbox = draw.textbbox((0, 0), args.text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx = (img.width - tw) // 2
    ty = args.center_y - th // 2

    sticker = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sticker).rounded_rectangle(
        [tx - 26, ty - 12, tx + tw + 26, ty + th + 24],
        radius=22,
        fill=(250, 246, 235, 245),
    )
    img.alpha_composite(sticker)
    draw.text((tx, ty), args.text, font=font, fill=(28, 28, 28, 255), stroke_width=2, stroke_fill=(28, 28, 28, 255))
    ly = ty + th + 16
    draw.line([(tx - 16, ly), (tx + tw + 20, ly + 5)], fill=(217, 56, 41, 245), width=10)
    img.alpha_composite(overlay)
    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    img.convert("RGB").save(args.output, quality=93)
    print(f"Saved date-stamped frame: {args.output}")


def main() -> None:
    parser = argparse.ArgumentParser(description="AMN-13 Channel-vi 2D Comic compositor")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_fit = sub.add_parser("fit", help="Resize/crop illustration to exact composition size")
    p_fit.add_argument("--input", required=True)
    p_fit.add_argument("--output", required=True)
    p_fit.add_argument("--size", default="9:16")
    p_fit.add_argument("--crop-margin", type=float, default=0.0)
    p_fit.set_defaults(func=cmd_fit)

    p_pol = sub.add_parser("polaroid", help="Pin real archival document card onto comic background")
    p_pol.add_argument("--bg", required=True)
    p_pol.add_argument("--doc", required=True)
    p_pol.add_argument("--output", required=True)
    p_pol.add_argument("--caption", required=True)
    p_pol.add_argument("--source", required=True)
    p_pol.add_argument("--size", default="9:16")
    p_pol.add_argument("--angle", type=float, default=-1.2)
    p_pol.add_argument("--top", type=int, default=None)
    p_pol.add_argument("--bg-dim", type=float, default=0.84)
    p_pol.set_defaults(func=cmd_polaroid)

    p_date = sub.add_parser("date-stamp", help="Add comic white-sticker + red-underline date stamp")
    p_date.add_argument("--input", required=True)
    p_date.add_argument("--output", required=True)
    p_date.add_argument("--text", required=True)
    p_date.add_argument("--center-y", type=int, default=235)
    p_date.add_argument("--font-size", type=int, default=58)
    p_date.set_defaults(func=cmd_date_stamp)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
