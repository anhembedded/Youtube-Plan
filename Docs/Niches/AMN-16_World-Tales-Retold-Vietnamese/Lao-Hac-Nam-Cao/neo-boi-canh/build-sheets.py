#!/usr/bin/env python3
"""Compose background anchor sheets: each panel own cell, label pill under panel, no lines."""
import glob, os, re
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/your_files/Lao-Hac/neo-boi-canh")
RAW = os.path.join(BASE, "raw")
# (num, label, scenes)
ITEMS = [
 (1,"Sân đất + góc hiên nắng sớm","01,04,14,15,25,30,31,57,62"),
 (2,"Mặt tiền nhà lão Hạc + hiên chõng","02*,06,13,24,33,36,48,58,64"),
 (3,"Vườn sau + luống rau + rào tre","08,11,23,26,39,51,58"),
 (4,"Cổng + hàng rào hai nhà","06,15,31,37,43,44,47,52"),
 (5,"Trong nhà lão Hạc + chõng + vách","19,20,21,38,40,41"),
 (6,"Bếp nhà lão Hạc + nồi cơm","05,22*,38,42*"),
 (7,"Giếng nước sân sáng sớm","29"),
 (8,"Đêm đèn dầu trong nhà lão","28"),
 (9,"Bàn sách ông giáo + cửa sổ","02,17,37,61"),
 (10,"Hiên nhà ông giáo + mâm cơm","07,34,35,55"),
 (11,"Bếp nhà ông giáo","07*,42"),
 (12,"Bàn tiếp khách + hòm gỗ ông giáo","45,46,47,56,59*"),
 (13,"Toàn cảnh làng + lũy tre","03,63"),
 (14,"Đầu ngõ làng","16"),
 (15,"Ruộng thuê + bờ ruộng","12"),
 (16,"Ruộng khô + đầu làng chờ việc","18"),
 (17,"Gốc đa lớp học","27"),
 (18,"Đường làng ban ngày","32,60"),
 (19,"Đường làng hoàng hôn","49,51"),
 (20,"Hồi tưởng bếp + sân nhà xưa","09"),
 (21,"Đồn điền cao su","10"),
 (22,"Nhà Binh Tư ngoài, chiều muộn","49"),
 (23,"Trong nhà Binh Tư","50"),
 (24,"Cửa nhà lão mở hé, ngưỡng tối","54"),
 (25,"Cửa đóng chập tối, đèn tắt","52,53*"),
]
GROUPS = [
 ("01-nha-lao-hac-ngoai.jpg","BỐI CẢNH 1 · NHÀ LÃO HẠC — NGOÀI",[1,2,3,4]),
 ("02-nha-lao-hac-trong.jpg","BỐI CẢNH 2 · NHÀ LÃO HẠC — TRONG + GIẾNG + ĐÊM",[5,6,7,8]),
 ("03-nha-ong-giao.jpg","BỐI CẢNH 3 · NHÀ ÔNG GIÁO",[9,10,11,12]),
 ("04-lang-duong-ruong.jpg","BỐI CẢNH 4 · LÀNG — NGÕ — RUỘNG",[13,14,15,16]),
 ("05-lang-duong-hoi-tuong.jpg","BỐI CẢNH 5 · LỚP HỌC — ĐƯỜNG — HỒI TƯỞNG",[17,18,19,20]),
 ("06-binh-tu-cao-su-cua.jpg","BỐI CẢNH 6 · CAO SU — BINH TƯ — CỬA NHÀ LÃO",[21,22,23,24,25]),
]
FONT_B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def find(num):
    pats=glob.glob(os.path.join(RAW,f"{num:02d}-*.*"))
    pats=[p for p in pats if p.lower().endswith((".jpg",".jpeg",".png",".webp"))]
    if not pats: raise FileNotFoundError(f"missing panel {num}")
    return sorted(pats)[0]
def cover(im,w,h):
    im=im.convert("RGB"); s=max(w/im.width,h/im.height)
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2
    return im.crop((x,y,x+w,y+h))
for fname,title,nums in GROUPS:
    cols=2; rows=(len(nums)+1)//2
    pw,ph=1180,664; gap=36; margin=56; head=118; lab=104
    W=margin*2+cols*pw+(cols-1)*gap
    H=head+rows*(ph+lab)+(rows-1)*gap+margin
    sheet=Image.new("RGB",(W,H),(250,244,228)); d=ImageDraw.Draw(sheet)
    d.text((margin,34),title,font=ImageFont.truetype(FONT_B,44),fill=(74,48,28))
    sub="Bảng neo bối cảnh • chỉ cảnh kịch bản dùng • Lão Hạc — Nam Cao"
    f=ImageFont.truetype(FONT_R,26); tw=d.textlength(sub,font=f)
    d.text((W-margin-tw,44),sub,font=f,fill=(122,90,58))
    for i,num in enumerate(nums):
        _,label,scenes=ITEMS[num-1]
        r,c=divmod(i,cols); x=margin+c*(pw+gap); y=head+r*(ph+lab+gap)
        panel=cover(Image.open(find(num)),pw,ph)
        sheet.paste(panel,(x,y))
        d.rounded_rectangle([x,y,x+pw-1,y+ph-1],radius=18,outline=(176,144,104),width=3)
        ly=y+ph+14
        d.rounded_rectangle([x,ly,x+pw-1,ly+72],radius=36,fill=(255,252,244),outline=(150,116,78),width=2)
        txt=f"BG{num:02d} · {label}  ·  Cảnh {scenes}"
        size=32
        while size>20 and d.textlength(txt,font=ImageFont.truetype(FONT_B,size))>pw-48: size-=2
        ff=ImageFont.truetype(FONT_B,size); tw=d.textlength(txt,font=ff)
        d.text((x+(pw-tw)/2,ly+36-size/2-2),txt,font=ff,fill=(62,42,24))
    out=os.path.join(BASE,fname); sheet.save(out,quality=92)
    print(out,sheet.size,os.path.getsize(out))
