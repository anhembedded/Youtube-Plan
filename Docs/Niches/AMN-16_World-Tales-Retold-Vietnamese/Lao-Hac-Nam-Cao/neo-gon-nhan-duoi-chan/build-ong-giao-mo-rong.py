from PIL import Image, ImageDraw, ImageFont
import os,sys
sys.path.insert(0,os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan'))
from qc_clean import pad_smart,fill_rects
base = os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan')
old = Image.open(os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-day-du/03-ong-giao.jpg')).convert('RGB')  # 2048x1152
new = Image.open(os.path.join(base, 'media-generation-create-one-supplemental-charac-0-77dd8322-67c7-4c06-88f9-575e0002337c.webp')).convert('RGB')  # 2400x1600
W, H = 2560, 1952
bg = (247, 240, 223); ink = (62, 39, 20); muted = (122, 91, 58); pill = (255, 252, 244); border = (166, 132, 91)
im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title = ImageFont.truetype(font, 56); sub = ImageFont.truetype(font, 25)
d.text((38, 22), 'ÔNG GIÁO', font=title, fill=ink)
s = 'BẢNG NEO MỞ RỘNG • CHỈ HÌNH KỊCH BẢN DÙNG • NAM CAO'; bb = d.textbbox((0, 0), s, font=sub)
d.text((W - 38 - (bb[2] - bb[0]), 42), s, font=sub, fill=muted)

def contain(crop, box):
    crop=pad_smart(crop,30)
    x, y, w, h = box; pad = 18; x += pad; y += pad; w -= 2*pad; h -= 2*pad; scale = min(w / crop.width, h / crop.height)
    nw, nh = round(crop.width * scale), round(crop.height * scale)
    im.paste(crop.resize((nw, nh), Image.LANCZOS), (x + (w - nw) // 2, y + h - nh))

def label(cx, y, text, width):
    fs = 31
    while fs > 20:
        f = ImageFont.truetype(font, fs); bb = d.textbbox((0, 0), text, font=f)
        if bb[2] - bb[0] <= width - 28:
            break
        fs -= 1
    d.rounded_rectangle([cx - width // 2, y, cx + width // 2, y + 50], radius=25, fill=pill, outline=border, width=2)
    bb = d.textbbox((0, 0), text, font=f)
    d.text((cx - (bb[2] - bb[0]) / 2, y + 25 - (bb[3] - bb[1]) / 2 - bb[1]), text, font=f, fill=ink)

def row(items, y, img_h, cols=6):
    gap = 18; margin = 36; cell = (W - 2 * margin - gap * (cols - 1)) // cols
    total = cell * len(items) + gap * (len(items) - 1); x = (W - total) // 2
    for text, src, coords in items:
        contain(src if coords is None else src.crop(coords), (x, y, cell, img_h))
        label(x + cell // 2, y + img_h + 7, text, min(cell - 8, 392))
        x += cell + gap
    return y + img_h + 57 + 14

# Góc cũ (neo sạch) + ngồi bàn sách (cảnh 02)
y = 96
y = row([('Trước', old, (115, 20, 365, 640)), ('3/4', old, (465, 20, 685, 622)),
         ('Nghiêng', old, (795, 20, 965, 622)), ('Sau', old, (1140, 20, 1345, 622)),
         ('Cận mặt', old, (1480, 10, 1965, 700)),
         ('Ngồi bàn sách', new, (15, 108, 448, 738))], y, 545, 6)
# Dáng kịch bản: ngồi chõng nghe chuyện 06/13/24, đứng cổng nhìn sang 31/37,
# bưng bát cháo 20, rót nước/đưa khăn 35, ngồi bên hòm+túi tiền+giấy 56
y = row([('Ngồi chõng nghe chuyện', new, (452, 128, 862, 722)),
         ('Đứng cổng nhìn sang', new, (855, 20, 1220, 720)),
         ('Bưng bát cháo', new, (1280, 35, 1565, 745)),
         ('Rót nước, đưa khăn', new, (1570, 38, 1920, 720)),
         ('Ngồi bên hòm', new, (1952, 270, 2395, 752))], y, 500, 6)
# Biểu cảm: vô tâm cười thầm 17, lo âu 34/53, áy náy 43,
# xấu hổ tự thú 17/37, khóc 55, trầm ngâm hiểu ra 56
y = row([('Vô tâm cười thầm', new, (155, 740, 645, 1265)),
         ('Lo âu', old, (820, 632, 1120, 955)),
         ('Áy náy', old, (1240, 632, 1542, 952)),
         ('Xấu hổ tự thú', new, (685, 745, 1185, 1248)),
         ('Khóc', new, (1215, 745, 1715, 1265)),
         ('Trầm ngâm hiểu ra', new, (1755, 760, 2270, 1264))], y, 300, 6)
# Vật phẩm: sách 02, bút lông+nghiên (dạy học 02/27), bát cháo 20,
# khăn+ấm/chén nước 35, hòm gỗ 45/56, túi tiền+giấy vườn 45/59.
# Bỏ áo dài gấp ở neo gốc: trang phục đã có trên người, kịch bản không dùng riêng.
but=fill_rects(old.crop((500,918,960,1150)),[(0,0,235,48),(325,0,460,44)])
chao=fill_rects(old.crop((1045,912,1385,1152)),[(0,0,85,48),(245,0,340,52)])
y = row([('Sách', old, (35, 900, 425, 1150)),
         ('Bút lông + nghiên', but, None),
         ('Bát cháo', chao, None),
         ('Khăn + ấm nước', new, (115, 1265, 845, 1575)),
         ('Hòm gỗ', new, (935, 1242, 1460, 1600)),
         ('Túi tiền + giấy vườn', new, (1570, 1280, 2200, 1600))], y, 205, 6)
print('bottom', y)
out = os.path.join(base, '03-ong-giao-mo-rong.jpg')
im.save(out, quality=94, subsampling=1)
print(out, im.size)
