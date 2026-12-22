#!/usr/bin/env python3
"""Inset sheets Lao Hac: each inset own cell, label pill under foot, no lines, contain (no crop)."""
import os
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.expanduser("~/workspace/your_files/Lao-Hac/inset")
RAW=os.path.join(BASE,"raw"); BADGE=os.path.join(BASE,"badge")
FONT_B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
# badges: typographic pills, transparent PNG for video overlay + preview cell
BADGES=[
 ("badge-01-vibe-chu-tich.png","VIBE CHỦ TỊCH","Cảnh 01,04"),
 ("badge-02-suat-cua-cau-vang.png","SUẤT CỦA CẬU VÀNG","Cảnh 05"),
 ("badge-03-0-dong-dang-yeu.png","0 ĐỒNG • 100% ĐÁNG YÊU","Cảnh 05,13"),
 ("badge-04-ho-khau-tinh-cam.png","HỘ KHẨU TÌNH CẢM: 2 THÀNH VIÊN","Cảnh 04"),
]
os.makedirs(BADGE,exist_ok=True)
for fname,text,_ in BADGES:
    size=64; f=ImageFont.truetype(FONT_B,size)
    tmp=Image.new("RGBA",(10,10)); d=ImageDraw.Draw(tmp)
    tw=d.textlength(text,font=f); W=int(tw+110); H=118
    im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle([4,4,W-5,H-5],radius=55,fill=(46,30,18,235),outline=(232,190,96,255),width=5)
    d.text(((W-tw)/2,H/2-size/2-4),text,font=f,fill=(255,238,196,255))
    im.save(os.path.join(BADGE,fname)); print(fname,im.size)

ITEMS=[
 (1,"01-c05-hai-suat-com.jpg","Hai suất cơm sòng phẳng + cá kho","Cảnh 05"),
 (2,"02-c08-tui-tien-giay-vuon.jpg","Túi tiền + giấy vườn giữ cho con","Cảnh 08,24"),
 (3,"03-c21-bat-chao-chia-doi.jpg","Bát cháo chia đôi cho cậu Vàng","Cảnh 21"),
 (4,"04-c22-tui-tien-voi-dan.jpg","Túi tiền vơi dần qua 3 khung","Cảnh 22 *"),
 (5,"05-c28-den-dau-tinh-dem.jpg","Đèn dầu tính tiền cả đêm","Cảnh 28"),
 (6,"06-c32-day-dat-trong.jpg","Dây dắt trống không trở về","Cảnh 32"),
 (7,"07-c33-bat-an-trong.jpg","Bát ăn trống góc hiên","Cảnh 33,58"),
 (8,"08-c40-hai-tui-tien-rieng.jpg","Hai túi tiền riêng, không đụng nhau","Cảnh 40"),
 (9,"09-c42-it-lua-xin.jpg","Ít lửa xin về, bếp nhà tắt","Cảnh 42"),
 (10,"10-c45-trao-tui-tien-giay-vuon.jpg","Trao túi tiền + giấy vườn","Cảnh 45,46"),
 (11,"11-c50-goi-khan-kin.jpg","Gói khăn kín, chỉ hàm ý","Cảnh 50,51"),
 (12,"12-c59-tui-tien-trong-hom.jpg","Túi tiền + giấy vườn trong hòm gỗ","Cảnh 59 *"),
 (13,"13-c63-ky-uc-cau-vang-ben-lao.jpg","Ký ức mờ: cậu Vàng bên lão Hạc","Cảnh 63 *"),
]
GROUPS=[
 ("01-inset-suat-an-giu-tien.jpg","INSET 1 · SUẤT ĂN — GIỮ TIỀN — CHIA CHÁO",[1,2,3,4]),
 ("02-inset-dem-chia-tay.jpg","INSET 2 · ĐÊM TÍNH TOÁN — CHIA TAY — TRỐNG VẮNG",[5,6,7,8]),
 ("03-inset-lua-gui-goi-ky-uc.jpg","INSET 3 · XIN LỬA — GỬI GẮM — KÝ ỨC",[9,10,11,12,13]),
]
def contain(path,w,h,bg=(243,232,208)):
    im=Image.open(path).convert("RGB"); s=min(w/im.width,h/im.height)
    im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    out=Image.new("RGB",(w,h),bg); out.paste(im,((w-im.width)//2,(h-im.height)//2)); return out
def sheet(fname,title,cells,ph=664):
    # cells: list of (image_path,label,scene,contain_bg)
    cols=2; rows=(len(cells)+1)//2; pw=1180; gap=36; margin=56; head=118; lab=104
    W=margin*2+cols*pw+(cols-1)*gap; H=head+rows*(ph+lab)+(rows-1)*gap+margin
    im=Image.new("RGB",(W,H),(250,244,228)); d=ImageDraw.Draw(im)
    d.text((margin,34),title,font=ImageFont.truetype(FONT_B,42),fill=(74,48,28))
    sub="Bảng inset • chỉ inset kịch bản dùng • Lão Hạc — Nam Cao"
    f=ImageFont.truetype(FONT_R,26); d.text((W-margin-d.textlength(sub,font=f),44),sub,font=f,fill=(122,90,58))
    for i,(path,label,scene) in enumerate(cells):
        r,c=divmod(i,cols); x=margin+c*(pw+gap); y=head+r*(ph+lab+gap)
        im.paste(contain(path,pw,ph),(x,y))
        d.rounded_rectangle([x,y,x+pw-1,y+ph-1],radius=18,outline=(176,144,104),width=3)
        ly=y+ph+14
        d.rounded_rectangle([x,ly,x+pw-1,ly+72],radius=36,fill=(255,252,244),outline=(150,116,78),width=2)
        txt=f"{label}  ·  {scene}"; size=32
        while size>20 and d.textlength(txt,font=ImageFont.truetype(FONT_B,size))>pw-48: size-=2
        ff=ImageFont.truetype(FONT_B,size); d.text((x+(pw-d.textlength(txt,font=ff))/2,ly+36-size/2-2),txt,font=ff,fill=(62,42,24))
    out=os.path.join(BASE,fname); im.save(out,quality=92); print(out,im.size,os.path.getsize(out))
for fname,title,nums in GROUPS:
    cells=[]
    for n in nums:
        _,fn,label,scene=ITEMS[n-1]; cells.append((os.path.join(RAW,fn),f"IN{n:02d} · {label}",scene))
    sheet(fname,title,cells)
# badge sheet: preview each pill on warm card, label under
cells=[]
for i,(fn,text,scene) in enumerate(BADGES,1):
    prev=os.path.join(BADGE,f"preview-{i:02d}.jpg")
    card=Image.new("RGB",(1180,360),(243,232,208)); pill=Image.open(os.path.join(BADGE,fn))
    s=min(1020/pill.width,220/pill.height); pill=pill.resize((round(pill.width*s),round(pill.height*s)),Image.LANCZOS)
    card.paste(pill,((1180-pill.width)//2,(360-pill.height)//2),pill); card.save(prev,quality=92)
    cells.append((prev,f"BADGE {i:02d} · {text}",scene))
sheet("04-inset-badge-meme.jpg","INSET 4 · BADGE MEME NỬA ĐẦU (cắt từ cảnh 45)",cells,ph=360)
