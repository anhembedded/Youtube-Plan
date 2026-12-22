from PIL import Image, ImageDraw, ImageFont
import os,sys
sys.path.insert(0,os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan'))
from qc_clean import pad_smart,fill_rects
base = os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan')
poses = Image.open(os.path.join(base, 'media-generation-create-one-wide-supplemental-c-0-b92215cb-5a60-4c30-97c9-10b8947f5aff.webp')).convert('RGB')
expr = Image.open(os.path.join(base, 'media-generation-create-one-wide-supplemental-c-0-8c5d96d5-4dfc-410f-b7ff-ef164eb6d92c.webp')).convert('RGB')
W, H = 2560, 1720
bg = (247, 240, 223); ink = (62, 39, 20); muted = (122, 91, 58)
pill = (255, 252, 244); border = (166, 132, 91)
im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title = ImageFont.truetype(font, 56); sub = ImageFont.truetype(font, 25)
d.text((38, 22), 'HÀNG XÓM', font=title, fill=ink)
s = 'BẢNG NEO MỞ RỘNG • CHỈ HÌNH KỊCH BẢN DÙNG • NAM CAO'
bb = d.textbbox((0, 0), s, font=sub)
d.text((W - 38 - (bb[2] - bb[0]), 42), s, font=sub, fill=muted)

def contain(crop, box):
    crop=pad_smart(crop,30)
    x, y, w, h = box
    pad = 18; x += pad; y += pad; w -= 2*pad; h -= 2*pad; scale = min(w / crop.width, h / crop.height)
    nw, nh = round(crop.width * scale), round(crop.height * scale)
    im.paste(crop.resize((nw, nh), Image.LANCZOS), (x + (w - nw) // 2, y + h - nh))

def label(cx, y, text, width):
    fs = 31
    while fs > 18:
        f = ImageFont.truetype(font, fs)
        bb = d.textbbox((0, 0), text, font=f)
        if bb[2] - bb[0] <= width - 28:
            break
        fs -= 1
    d.rounded_rectangle([cx - width // 2, y, cx + width // 2, y + 50],
                        radius=25, fill=pill, outline=border, width=2)
    bb = d.textbbox((0, 0), text, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2, y + 25 - (bb[3] - bb[1]) / 2 - bb[1]),
           text, font=f, fill=ink)

def row(items, y, img_h, cols):
    gap = 18; margin = 36
    cell = (W - 2 * margin - gap * (cols - 1)) // cols
    total = cell * len(items) + gap * (len(items) - 1)
    x = (W - total) // 2
    for text, src, coords in items:
        contain(src.crop(coords), (x, y, cell, img_h))
        label(x + cell // 2, y + img_h + 7, text, cell - 8)
        x += cell + gap
    return y + img_h + 57 + 16

# Góc chuẩn (tay trống — quạt nan của neo gốc bị loại vì kịch bản không dùng)
y = 96
y = row([('Trước', poses, (65, 35, 365, 700)),
         ('3/4', poses, (430, 35, 700, 700)),
         ('Nghiêng', poses, (760, 35, 945, 700)),
         ('Sau', poses, (990, 35, 1255, 700)),
         ('Cận mặt', poses, (1300, 20, 1820, 615))], y, 560, 5)
# Dáng theo cảnh kịch bản dùng: 16 tụm đầu ngõ, 23 gạ bán vườn ở cổng,
# 26 đứng hàng rào chuyện gà lạc, 53 xôn xao trước cổng sáng hôm sau
y = row([('Tụm đầu ngõ chỉ trỏ cười (16)', poses, (0, 695, 595, 1152)),
         ('Đứng cổng gạ bán vườn (23)', poses, (600, 695, 1000, 1152)),
         ('Đứng hàng rào, gà lạc (26)', poses, (1005, 695, 1460, 1152)),
         ('Xôn xao trước cổng (53)', poses, (1465, 615, 2048, 1152))], y, 460, 4)
# Biểu cảm theo cảnh + vật phẩm/bối cảnh nhỏ kịch bản dùng.
# LOẠI quạt nan / điếu cày / thúng: kịch bản không nhắc.
y = row([('Cười hóng chuyện (16)', expr, (45, 35, 505, 585)),
         ('Ngọt gạ gẫm (23)', expr, (540, 30, 935, 590)),
         ('Phàn nàn rồi công nhận (26)', expr, (1010, 30, 1395, 590)),
         ('Xôn xao lo lắng (53)', expr, (1490, 45, 1930, 590)),
         ('Gà lạc vào vườn (26)', expr, (270, 620, 740, 1120)),
         ('Hàng rào tre / cổng vườn (23/26)', expr, (965, 575, 1975, 1130))], y, 330, 6)
print('bottom', y)
out = os.path.join(base, '07-hang-xom-mo-rong.jpg')
im.save(out, quality=94, subsampling=1)
print(out, im.size)
