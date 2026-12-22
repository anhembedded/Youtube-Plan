from PIL import Image, ImageDraw, ImageFont
import os,sys
sys.path.insert(0,os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan'))
from qc_clean import pad_smart,fill_rects
base=os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan')
old=Image.open(os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-day-du/05-binh-tu.jpg')).convert('RGB')
new=Image.open(os.path.join(base,'media-generation-create-one-supplemental-charac-0-394ad1b4-958b-45c3-83a5-bb375120e6af.webp')).convert('RGB')
W,H=2560,1580
bg=(247,240,223); ink=(62,39,20); muted=(122,91,58); pill=(255,252,244); border=(166,132,91)
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title=ImageFont.truetype(font,56); sub=ImageFont.truetype(font,25)
d.text((38,22),'BINH TƯ',font=title,fill=ink)
s='BẢNG NEO MỞ RỘNG • CHỈ HÌNH KỊCH BẢN DÙNG • NAM CAO'; bb=d.textbbox((0,0),s,font=sub)
d.text((W-38-(bb[2]-bb[0]),42),s,font=sub,fill=muted)

def contain(crop,box):
    crop=pad_smart(crop,30)
    x,y,w,h=box; pad=18; x+=pad; y+=pad; w-=2*pad; h-=2*pad; scale=min(w/crop.width,h/crop.height)
    nw,nh=round(crop.width*scale),round(crop.height*scale)
    im.paste(crop.resize((nw,nh),Image.LANCZOS),(x+(w-nw)//2,y+h-nh))
def label(cx,y,text,width,fs=29):
    f=ImageFont.truetype(font,fs)
    while d.textbbox((0,0),text,font=f)[2]>width-24 and fs>20:
        fs-=1; f=ImageFont.truetype(font,fs)
    d.rounded_rectangle([cx-width//2,y,cx+width//2,y+50],radius=25,fill=pill,outline=border,width=2)
    bb=d.textbbox((0,0),text,font=f)
    d.text((cx-(bb[2]-bb[0])/2,y+25-(bb[3]-bb[1])/2-bb[1]),text,font=f,fill=ink)
def row(items,y,img_h,cols=6):
    gap=18; margin=36; cell=(W-2*margin-gap*(cols-1))//cols
    total=cell*len(items)+gap*(len(items)-1); x=(W-total)//2
    for text,src,coords in items:
        contain(src.crop(coords),(x,y,cell,img_h))
        label(x+cell//2,y+img_h+7,text,min(cell-8,390))
        x+=cell+gap
    return y+img_h+57+14

# Binh Tu chi xuat hien canh 50 (nghi ngo, trao goi bot dang) va 55 (ngoi sup om dau khoc).
# Canh 49/51 chi nhac ten/goi trong khan. Loai chai ruou + luoi cuon vi kich ban khong dung.
y=96
y=row([('Trước',old,(70,30,440,1130)),('3/4',old,(470,30,830,1130)),
       ('Nghiêng',old,(870,30,1150,1130)),('Sau',old,(1180,30,1490,1130)),
       ('Ngồi tiếp lão Hạc',new,(110,40,870,722)),
       ('Trao gói bột đắng',new,(1100,20,1480,735))],y,545,6)
y=row([('Cận mặt',old,(1550,110,2130,1120)),
       ('Ngồi sụp ôm đầu khóc',new,(1685,118,2345,725)),
       ('Nghi ngờ',new,(112,730,632,1295)),('Ngỡ ngàng',new,(728,742,1196,1295)),
       ('Khóc ân hận',new,(1358,745,1882,1272)),('Trầm buồn',new,(1962,738,2518,1295))],y,430,6)
y=row([('Gói bột đắng',new,(460,1290,990,1570)),
       ('Khăn gói kỹ',new,(1480,1260,2030,1570))],y,250,3)
print('bottom',y)
out=os.path.join(base,'05-binh-tu-mo-rong.jpg')
im.save(out,quality=94,subsampling=1)
print(out,im.size)
