from PIL import Image, ImageDraw, ImageFont
import os,sys
sys.path.insert(0,os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan'))
from qc_clean import pad_smart,fill_rects
base = os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan')
old = Image.open(os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-day-du/04-vo-ong-giao.jpg')).convert('RGB')
new = Image.open(os.path.join(base, 'media-generation-create-one-supplemental-charac-0-95212f1a-8c5a-4f2f-b5c4-4f8edb185264.webp')).convert('RGB')
W, H = 2560, 1200
bg = (247, 240, 223); ink = (62, 39, 20); muted = (122, 91, 58)
pill = (255, 252, 244); border = (166, 132, 91)
im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title = ImageFont.truetype(font, 56); sub = ImageFont.truetype(font, 25)
d.text((38, 22), 'VỢ ÔNG GIÁO', font=title, fill=ink)
s = 'BẢNG NEO MỞ RỘNG • CHỈ HÌNH KỊCH BẢN DÙNG • NAM CAO'
bb = d.textbbox((0, 0), s, font=sub)
d.text((W - 38 - (bb[2] - bb[0]), 42), s, font=sub, fill=muted)

def contain(crop, box):
    crop=pad_smart(crop,30)
    x, y, w, h = box
    pad = 18; x += pad; y += pad; w -= 2*pad; h -= 2*pad; scale = min(w / crop.width, h / crop.height)
    nw, nh = round(crop.width * scale), round(crop.height * scale)
    im.paste(crop.resize((nw, nh), Image.LANCZOS), (x + (w - nw) // 2, y + h - nh))

def label(cx, y, text, width, fs=27):
    f = ImageFont.truetype(font, fs)
    d.rounded_rectangle([cx - width // 2, y, cx + width // 2, y + 50], radius=25,
                        fill=pill, outline=border, width=2)
    bb = d.textbbox((0, 0), text, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2, y + 25 - (bb[3] - bb[1]) / 2 - bb[1]), text, font=f, fill=ink)

def row(items, y, img_h, cols=7):
    gap, margin = 18, 36
    cell = (W - 2 * margin - gap * (cols - 1)) // cols
    total = cell * len(items) + gap * (len(items) - 1)
    x = (W - total) // 2
    for text, src, coords in items:
        contain(src.crop(coords), (x, y, cell, img_h))
        label(x + cell // 2, y + img_h + 7, text, min(cell - 8, 330))
        x += cell + gap
    return y + img_h + 57 + 14

# Góc/dáng: Trước, 3/4 (mới), Nghiêng, Sau, Cận mặt, Ngồi vá áo bên hiên (cảnh 07),
# Đứng bếp cau mày cầm gắp lửa (cảnh 42, mới). Không thêm 3/4 sau: nhân vật chỉ 2 cảnh.
y = 96
y = row([('Trước', old, (150, 25, 425, 712)),
         ('3/4', new, (268, 35, 532, 718)),
         ('Nghiêng', old, (888, 30, 1072, 712)),
         ('Sau', old, (1168, 30, 1402, 712)),
         ('Cận mặt', old, (1485, 15, 2010, 700)),
         ('Ngồi vá áo bên hiên', old, (470, 70, 850, 720)),
         ('Đứng bếp cau mày', new, (1375, 35, 1850, 765))], y, 600)
# Biểu cảm: Thực tế chốt sổ (07, mới), Lo tiền gạo (07, cũ), Cau mày vô tâm (42, cũ).
# Vật phẩm: Kim chỉ+vải vá (07), Đong gạo chịu (07; gạo đáy thùng cảnh 20),
# Bếp lửa+gắp lửa (42, mới), Mâm cơm đạm bạc (07, mới).
# LOẠI đòn gánh + biểu cảm cười buồn của neo gốc: kịch bản không dùng.
y = row([('Thực tế chốt sổ', new, (150, 712, 572, 1152)),
         ('Lo tiền gạo', old, (408, 722, 742, 1125)),
         ('Cau mày vô tâm', old, (38, 722, 392, 1125)),
         ('Kim chỉ + vải vá', old, (1062, 868, 1300, 1072)),
         ('Đong gạo chịu', old, (1310, 812, 1545, 1028)),
         ('Bếp lửa + gắp lửa', new, (745, 730, 1185, 1125)),
         ('Mâm cơm đạm bạc', new, (1275, 805, 1925, 1145))], y, 330)
print('bottom', y)
out = os.path.join(base, '04-vo-ong-giao-mo-rong.jpg')
im.save(out, quality=94, subsampling=1)
print(out, im.size)
