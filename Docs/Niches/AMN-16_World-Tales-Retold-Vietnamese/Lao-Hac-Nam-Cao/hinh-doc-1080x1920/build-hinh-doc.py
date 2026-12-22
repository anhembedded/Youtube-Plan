#!/usr/bin/env python3
"""Lão Hạc — hình dọc 1080x1920 thiết kế riêng theo safe-zone v3.
Ảnh gốc contain trọn (không cắt), nền blur cùng tranh lấp card.
Card x54-918 y396-1512; vùng phụ đề y138-378 để trống; đáy y1530-1920 trống né UI.
Nhãn pill dưới hình, trong card, không đè mặt/vật phẩm, không line/mũi tên.
"""
import os, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter

BASE = os.path.expanduser("~/workspace/your_files/Lao-Hac")
OUT = os.path.join(BASE, "hinh-doc-1080x1920")
W, H = 1080, 1920
CARD = (54, 396, 918, 1512)
PAPER_TOP, PAPER_BOT = (247, 240, 224), (233, 220, 196)
INK, GOLD, PILL = (62, 42, 26), (176, 132, 62), (255, 251, 242)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NEO = [
 ("01-lao-hac-mo-rong.jpg", "01-lao-hac-doc.jpg", "NEO NHÂN VẬT", "Lão Hạc"),
 ("02-cau-vang-mo-rong.jpg", "02-cau-vang-doc.jpg", "NEO NHÂN VẬT", "Cậu Vàng"),
 ("03-ong-giao-mo-rong.jpg", "03-ong-giao-doc.jpg", "NEO NHÂN VẬT", "Ông giáo"),
 ("04-vo-ong-giao-mo-rong.jpg", "04-vo-ong-giao-doc.jpg", "NEO NHÂN VẬT", "Vợ ông giáo"),
 ("05-binh-tu-mo-rong.jpg", "05-binh-tu-doc.jpg", "NEO NHÂN VẬT", "Binh Tư"),
 ("06-con-trai-mo-rong.jpg", "06-con-trai-doc.jpg", "NEO NHÂN VẬT", "Con trai Lão Hạc"),
 ("07-hang-xom-mo-rong.jpg", "07-hang-xom-doc.jpg", "NEO NHÂN VẬT", "Hàng xóm"),
]
BG_LABELS = ["Sân đất góc hiên nắng sớm","Mặt tiền nhà Lão Hạc","Vườn sau luống rau",
 "Cổng hàng rào hai nhà","Trong nhà Lão Hạc — chõng, vách","Bếp nhà Lão Hạc",
 "Giếng nước sân sau","Đêm đèn dầu trong nhà","Bàn sách ông giáo","Hiên nhà ông giáo",
 "Bếp nhà ông giáo","Bàn tiếp khách — hòm gỗ","Toàn cảnh làng lũy tre","Đầu ngõ làng",
 "Ruộng thuê bờ ruộng","Ruộng khô đầu làng","Gốc đa lớp học","Đường làng ban ngày",
 "Đường làng hoàng hôn","Hồi tưởng bếp sân xưa","Đồn điền cao su",
 "Nhà Binh Tư ngoài chiều","Trong nhà Binh Tư","Cửa nhà Lão mở hé",
 "Cửa đóng chập tối — đèn tắt"]
INSET_LABELS = ["C05 — Hai suất cơm","C08 — Túi tiền giấy vườn","C21 — Bát cháo chia đôi",
 "C22 — Túi tiền với đàn","C28 — Đèn dầu tính đêm","C32 — Dây dắt trống",
 "C33 — Bát ăn trống","C40 — Hai túi tiền riêng","C42 — Ít lúa xin",
 "C45 — Trao túi tiền giấy vườn","C50 — Gói khăn kín","C59 — Túi tiền trong hòm",
 "C63 — Ký ức Cậu Vàng bên Lão"]

def font(path, size):
    return ImageFont.truetype(path, size)

def canvas():
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(PAPER_TOP[i] + (PAPER_BOT[i]-PAPER_TOP[i])*t) for i in range(3)))
    d.rounded_rectangle([18, 18, W-18, H-18], 36, outline=(198, 172, 128), width=3)
    return im

def rounded(w, h, r):
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w-1, h-1], r, fill=255)
    return mask

def make(src, dst, kicker, label):
    art = Image.open(src).convert("RGB")
    im = canvas(); d = ImageDraw.Draw(im)
    # header (ngoài vùng phụ đề)
    d.text((54, 44), "LÃO HẠC — NAM CAO", font=font(FB, 34), fill=INK)
    d.text((54, 92), kicker + "  •  DỌC 1080×1920", font=font(FR, 26), fill=(122, 94, 58))
    # vùng phụ đề y138-378: để trống có chủ ý (phụ đề video nằm đây)
    # card: blur-fill cùng tranh
    cw, ch = CARD[2]-CARD[0], CARD[3]-CARD[1]
    blur = art.copy(); blur.thumbnail((cw*2, ch*2))
    scale = max(cw/blur.width, ch/blur.height)
    blur = blur.resize((int(blur.width*scale)+1, int(blur.height*scale)+1)).filter(ImageFilter.GaussianBlur(28))
    bx, by = (blur.width-cw)//2, (blur.height-ch)//2
    blur = blur.crop((bx, by, bx+cw, by+ch))
    # làm sáng blur để tranh chính nổi
    blur = Image.blend(blur, Image.new("RGB", blur.size, PAPER_TOP), 0.45)
    im.paste(blur, (CARD[0], CARD[1]), rounded(cw, ch, 28))
    # tranh chính contain trọn, không cắt; chừa 150px đáy card cho nhãn
    avail_w, avail_h = cw-36, ch-190
    s = min(avail_w/art.width, avail_h/art.height)
    nw, nh = int(art.width*s), int(art.height*s)
    sharp = art.resize((nw, nh), Image.LANCZOS)
    x = CARD[0] + (cw-nw)//2
    y = CARD[1] + 24 + (avail_h-nh)//2
    shadow = Image.new("RGBA", (W, H), (0,0,0,0))
    ImageDraw.Draw(shadow).rounded_rectangle([x+6, y+10, x+nw+6, y+nh+10], 18, fill=(60,40,20,90))
    im.paste(Image.alpha_composite(im.convert("RGBA"), shadow.filter(ImageFilter.GaussianBlur(8))).convert("RGB"), (0,0))
    d = ImageDraw.Draw(im)
    mask = Image.new("L", (nw, nh), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, nw-1, nh-1], 18, fill=255)
    im.paste(sharp, (x, y), mask)
    d.rounded_rectangle([x, y, x+nw-1, y+nh-1], 18, outline=(255,251,242), width=4)
    # nhãn pill dưới hình, trong card
    f = font(FB, 40)
    tw = d.textlength(label, font=f)
    pw, ph = int(tw)+64, 76
    px = CARD[0] + (cw-pw)//2; py = CARD[3] - ph - 28
    d.rounded_rectangle([px, py, px+pw, py+ph], 38, fill=PILL, outline=GOLD, width=3)
    d.text((px+(pw-tw)/2, py+14), label, font=f, fill=INK)
    d.rounded_rectangle(CARD, 28, outline=GOLD, width=3)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im.save(dst, quality=92)
    return dst

made = []
for src_name, dst_name, kicker, label in NEO:
    made.append(make(os.path.join(BASE, "neo-gon-nhan-duoi-chan", src_name),
                     os.path.join(OUT, "neo-nhan-vat", dst_name), kicker, label))
bg = sorted(glob.glob(os.path.join(BASE, "neo-boi-canh/raw/[0-9]*.jpg")))
assert len(bg) == 25, len(bg)
for i, p in enumerate(bg):
    name = os.path.basename(p).replace(".jpg", "-doc.jpg")
    made.append(make(p, os.path.join(OUT, "neo-boi-canh", name),
                     f"NEO BỐI CẢNH BG{i+1:02d}", BG_LABELS[i]))
ins = sorted(glob.glob(os.path.join(BASE, "inset/raw/*.jpg")))
assert len(ins) == 13, len(ins)
for i, p in enumerate(ins):
    name = os.path.basename(p).replace(".jpg", "-doc.jpg")
    made.append(make(p, os.path.join(OUT, "inset", name),
                     f"INSET {i+1:02d}/13", INSET_LABELS[i]))
print(len(made), "files")
for m in made: print(os.path.relpath(m, OUT), Image.open(m).size)
