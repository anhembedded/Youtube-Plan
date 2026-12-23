#!/usr/bin/env python3
"""Generate chapter/quote UI plates for Làm Đĩ full-film UI (VP-905).
Style locked from VP-904 pilot: cream paper card, ink serif, red-lantern accent.
Plates are transparent 1920x1080 PNG overlays; regenerate with: python3 generate_plates.py
"""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "VP-905_vi", "assets", "ui")
os.makedirs(OUT, exist_ok=True)
INK = (38, 30, 26, 255); RED = (164, 38, 32, 255); CREAM = (247, 240, 224, 242)
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"

CHAPTERS = [
    # file stem, kicker, title, quote
    ("chapter-big-2", "CHƯƠNG HAI · SC08–21", "Người chịu nghe",
     "Người chịu nghe\nlàm Huyền\nmất tất cả."),
    ("chapter-big-3", "CHƯƠNG BA · SC22–33", "Đám cưới không chú rể",
     "Chỉ có người mua\nvà món hàng\nđẹp nhất chợ."),
    ("chapter-big-4", "CHƯƠNG BỐN · SC34–43", "Đi tìm Tân",
     "Hai chiếc nhẫn\ntrả lại —\nmột hóa đơn\ncho cả đời người."),
    ("chapter-big-5", "CHƯƠNG NĂM · SC44–54", "Ngôi nhà ở phố đèn đỏ",
     "Đàn bà sinh ra\nđã có giá.\nỞ đây,\ncô tự ra giá."),
    ("chapter-big-6", "CHƯƠNG SÁU · SC55–64", "Đọc hết rồi hãy phán",
     "Đừng kết tội em\nkhi chưa\nđọc hết."),
]

def chapter_card(kicker, title):
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([80, 64, 900, 224], radius=10, fill=CREAM, outline=(38,30,26,90), width=2)
    d.rectangle([80, 64, 96, 224], fill=RED)
    d.text((128, 86), kicker, font=ImageFont.truetype(SANS, 30), fill=RED)
    size = 62
    f = ImageFont.truetype(SERIF_B, size)
    while d.textlength(title, font=f) > 740 and size > 36:
        size -= 4; f = ImageFont.truetype(SERIF_B, size)
    d.text((126, 128), title, font=f, fill=INK)
    return im

def quote_card(quote):
    im = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # right paper column card (panel forced to left layout on quote beats)
    d.rounded_rectangle([1472, 150, 1864, 760], radius=10, fill=(247,240,224,238),
                        outline=(38,30,26,90), width=2)
    d.rectangle([1472, 150, 1486, 760], fill=RED)
    f = ImageFont.truetype(SERIF_I, 46)
    y = 205
    for line in quote.split("\n"):
        d.text((1524, y), line, font=f, fill=INK); y += 64
    # red H seal
    d.ellipse([1768, 664, 1836, 732], outline=RED, width=4)
    d.text((1788, 676), "H", font=ImageFont.truetype(SERIF_B, 40), fill=RED)
    return im

if __name__ == "__main__":
    for stem, kicker, title, quote in CHAPTERS:
        chapter_card(kicker, title).save(os.path.join(OUT, stem + ".png"))
        quote_card(quote).save(os.path.join(OUT, "quote-" + stem.split("-")[-1] + ".png"))
        print(stem, "quote-" + stem.split("-")[-1])
