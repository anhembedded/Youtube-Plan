from PIL import Image, ImageDraw, ImageFont
import os

src = Image.open(os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-day-du/01-lao-hac.jpg')).convert('RGB')
W, H = 2000, 1590
bg = (247, 240, 223); ink = (62, 39, 20); muted = (122, 91, 58)
pill = (255, 252, 244); border = (166, 132, 91)
im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title = ImageFont.truetype(font, 56); sub = ImageFont.truetype(font, 26); lab = ImageFont.truetype(font, 33)
d.text((38, 22), 'LÃO HẠC', font=title, fill=ink)
s = 'BẢNG NEO • LÃO HẠC — NAM CAO'; bb = d.textbbox((0, 0), s, font=sub)
d.text((W - 38 - (bb[2] - bb[0]), 40), s, font=sub, fill=muted)

def clean_top(crop, height, x_ranges):
    """Remove stray fringe from the row above in prop crops."""
    crop = crop.copy(); px = crop.load()
    for x0, x1 in x_ranges:
        for y in range(min(height, crop.height)):
            for x in range(max(0, x0), min(crop.width, x1)):
                # fade to background near the very top edge only
                px[x, y] = (246, 238, 220)
    return crop

def contain(crop, box):
    x, y, w, h = box; scale = min(w / crop.width, h / crop.height)
    nw, nh = round(crop.width * scale), round(crop.height * scale)
    im.paste(crop.resize((nw, nh), Image.LANCZOS), (x + (w - nw) // 2, y + h - nh))

def label(cx, y, text, width):
    d.rounded_rectangle([cx - width // 2, y, cx + width // 2, y + 54], radius=27,
                        fill=pill, outline=border, width=2)
    bb = d.textbbox((0, 0), text, font=lab)
    d.text((cx - (bb[2] - bb[0]) / 2, y + 27 - (bb[3] - bb[1]) / 2 - bb[1]),
           text, font=lab, fill=ink)

def row(items, y, img_h, widths, label_widths, gap=22):
    total = sum(widths) + gap * (len(widths) - 1); x = (W - total) // 2
    for i, (text, coords, clean) in enumerate(items):
        crop = src.crop(coords)
        if clean:
            crop = clean_top(crop, clean[0], clean[1])
        contain(crop, (x, y, widths[i], img_h))
        label(x + widths[i] // 2, y + img_h + 8, text, label_widths[i])
        x += widths[i] + gap
    return y + img_h + 62

y = 100
y = row([('Trước', (95, 18, 355, 680), None), ('3/4', (450, 18, 700, 680), None),
         ('Nghiêng', (775, 18, 990, 680), None), ('Sau', (1075, 18, 1335, 680), None),
         ('Cận mặt', (1410, 10, 2035, 675), None)],
        y, 760, [305, 290, 250, 305, 715], [240, 210, 250, 210, 290], 22) + 18
y = row([('Cười hiền', (365, 680, 695, 940), None), ('Lo âu', (715, 680, 1015, 940), None),
         ('Khóc', (1055, 680, 1380, 940), None)],
        y, 300, [400, 365, 395], [290, 250, 230], 28) + 18
y = row([('Điếu cày', (35, 940, 410, 1150), None),
         ('Túi tiền', (440, 942, 730, 1152), (10, [(0, 130)])),
         ('Bát cơm', (800, 960, 1020, 1152), (16, [(0, 220)])),
         ('Cuốc', (1070, 950, 1455, 1152), (20, [(0, 300)])),
         ('Chõng tre', (1500, 925, 2035, 1152), None)],
        y, 180, [340, 255, 225, 340, 445], [270, 240, 240, 230, 290], 22)
print('bottom', y)
out = os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan/01-lao-hac.jpg')
im.save(out, quality=94, subsampling=1)
print(out, im.size)
