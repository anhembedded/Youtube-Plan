from PIL import Image, ImageDraw, ImageFont
import os,sys
sys.path.insert(0,os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan'))
from qc_clean import pad_smart,fill_rects
base = os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan')
old = Image.open(os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-day-du/06-con-trai.jpg')).convert('RGB')
new = Image.open(os.path.join(base, 'media-generation-create-one-supplemental-charac-0-ba30d2c0-8321-4343-ae53-3a8f8d6cd0ba.webp')).convert('RGB')
W, H = 2560, 1365
bg = (247, 240, 223); ink = (62, 39, 20); muted = (122, 91, 58); pill = (255, 252, 244); border = (166, 132, 91)
im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title = ImageFont.truetype(font, 54); sub = ImageFont.truetype(font, 25)
d.text((38, 22), 'CON TRAI LÃO HẠC', font=title, fill=ink)
s = 'BẢNG NEO MỞ RỘNG • CHỈ HÌNH KỊCH BẢN DÙNG • NAM CAO'; bb = d.textbbox((0, 0), s, font=sub)
d.text((W - 38 - (bb[2] - bb[0]), 42), s, font=sub, fill=muted)

def contain(crop, box):
    crop=pad_smart(crop,30)
    x, y, w, h = box; pad = 18; x += pad; y += pad; w -= 2*pad; h -= 2*pad; scale = min(w / crop.width, h / crop.height)
    nw, nh = round(crop.width * scale), round(crop.height * scale)
    im.paste(crop.resize((nw, nh), Image.LANCZOS), (x + (w - nw) // 2, y + h - nh))

def label(cx, y, text, width, fs=30):
    f = ImageFont.truetype(font, fs)
    d.rounded_rectangle([cx - width // 2, y, cx + width // 2, y + 50], radius=25, fill=pill, outline=border, width=2)
    bb = d.textbbox((0, 0), text, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2, y + 25 - (bb[3] - bb[1]) / 2 - bb[1]), text, font=f, fill=ink)

def row(items, y, img_h, cols):
    gap = 18; margin = 36; cell = (W - 2 * margin - gap * (cols - 1)) // cols
    total = cell * len(items) + gap * (len(items) - 1); x = (W - total) // 2
    for text, src, coords in items:
        contain(src.crop(coords), (x, y, cell, img_h))
        label(x + cell // 2, y + img_h + 7, text, min(cell - 8, 460))
        x += cell + gap
    return y + img_h + 57 + 14

# Kịch bản: con trai chỉ hiện hồi tưởng cảnh 09 (cúi đầu trước sân, cưới hụt)
# và cảnh 10 (giận dỗi mang tay nải đi đồn điền cao su). Không tên/thư/kết cục.
# Loại: dao phát cỏ, nón lá (kịch bản không dùng), khóc nức nở (không có),
# 'lặng nhớ nhà' (kịch bản không gợi rõ -> bỏ).
y = 96
y = row([('Trước', old, (55, 65, 480, 1115)), ('3/4', old, (500, 65, 835, 1092)),
         ('Nghiêng', old, (950, 65, 1245, 1115)), ('Sau', old, (1280, 65, 1645, 1115)),
         ('Cận mặt', old, (1830, 5, 2410, 700)),
         ('Cúi đầu trước sân (09)', new, (285, 50, 615, 1065))], y, 545, 6)
y = row([('Mang tay nải đi xa (10)', new, (1085, 55, 1455, 1060)),
         ('Nhìn xa đường làng (10)', new, (1885, 15, 2210, 1075)),
         ('Buồn cúi đầu (09)', new, (185, 1055, 805, 1705)),
         ('Giận dỗi quyết đi (10)', new, (935, 1055, 1525, 1705)),
         ('Tay nải (10)', new, (1825, 1125, 2422, 1632))], y, 545, 5)
print('bottom', y)
out = os.path.join(base, '06-con-trai-mo-rong.jpg')
im.save(out, quality=94, subsampling=1)
print(out, im.size)
