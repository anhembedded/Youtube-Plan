from PIL import Image, ImageDraw, ImageFont
import os,sys
sys.path.insert(0,os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan'))
from qc_clean import pad_smart,fill_rects
base=os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan')
old=Image.open(os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-day-du/01-lao-hac.jpg')).convert('RGB')
new=Image.open(os.path.join(base,'media-generation-create-one-supplemental-charac-0-5566f4c8-c057-4a26-846c-a9638eb9457b.webp')).convert('RGB')
W,H=2560,1980
bg=(247,240,223); ink=(62,39,20); muted=(122,91,58); pill=(255,252,244); border=(166,132,91)
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title=ImageFont.truetype(font,56); sub=ImageFont.truetype(font,25)
d.text((38,22),'LÃO HẠC',font=title,fill=ink)
s='BẢNG NEO MỞ RỘNG • CHỈ HÌNH KỊCH BẢN DÙNG • NAM CAO'; bb=d.textbbox((0,0),s,font=sub)
d.text((W-38-(bb[2]-bb[0]),42),s,font=sub,fill=muted)

def contain(crop,box):
    crop=pad_smart(crop,30)
    x,y,w,h=box; pad=18; x+=pad; y+=pad; w-=2*pad; h-=2*pad; scale=min(w/crop.width,h/crop.height)
    nw,nh=round(crop.width*scale),round(crop.height*scale)
    im.paste(crop.resize((nw,nh),Image.LANCZOS),(x+(w-nw)//2,y+h-nh))
def label(cx,y,text,width,fs=31):
    f=ImageFont.truetype(font,fs)
    d.rounded_rectangle([cx-width//2,y,cx+width//2,y+50],radius=25,fill=pill,outline=border,width=2)
    bb=d.textbbox((0,0),text,font=f)
    d.text((cx-(bb[2]-bb[0])/2,y+25-(bb[3]-bb[1])/2-bb[1]),text,font=f,fill=ink)
def row(items,y,img_h,cols=6):
    gap=18; margin=36; cell=(W-2*margin-gap*(cols-1))//cols
    total=cell*len(items)+gap*(len(items)-1); x=(W-total)//2
    fs=31 if cols<=6 else 28
    for text,src,coords in items:
        contain(src if coords is None else src.crop(coords),(x,y,cell,img_h))
        label(x+cell//2,y+img_h+7,text,min(cell-8,330),fs)
        x+=cell+gap
    return y+img_h+57+14

# Góc/dáng: 5 cũ + 6 mới đều có cảnh dùng (ngồi chõng 06/13, cuốc vườn 11/12,
# dắt dây 31/32, cúi đầu xin lỗi 26/42, nhìn vườn/xa 08/23, 3/4 sau chuyển cảnh 47/49)
y=96
y=row([('Trước',old,(95,18,355,680)),('3/4',old,(450,18,700,680)),
       ('Nghiêng',old,(775,18,990,680)),('Sau',old,(1075,18,1335,680)),
       ('3/4 sau',new,(20,5,390,790)),('Ngồi chõng',new,(365,120,885,790))],y,545,6)
y=row([('Cận mặt',old,(1410,10,2035,675)),('Cầm cuốc',new,(900,5,1260,790)),
       ('Dắt dây',new,(1290,5,1630,790)),('Cúi đầu',new,(1680,45,1980,790)),
       ('Nhìn xa',new,(2050,5,2370,790))],y,500,6)
# Biểu cảm: 3 cũ + mệt/yếu (41), nghẹn khóc (34), xấu hổ (42), quyết tâm (23/45), đau lặng (36/48)
# Bỏ 'ngạc nhiên' vì kịch bản không dùng cho lão Hạc.
y=row([('Cười hiền',old,(365,680,695,940)),('Lo âu',old,(715,680,1015,940)),
       ('Khóc',old,(1055,680,1380,940)),('Mệt yếu',new,(405,795,850,1275)),
       ('Nghẹn khóc',new,(850,795,1220,1275)),('Xấu hổ',new,(1235,795,1640,1275)),
       ('Quyết tâm',new,(1625,795,2010,1275)),('Đau lặng',new,(2005,795,2395,1275))],y,300,8)
# Vật phẩm: 5 cũ + gậy chống (49), giỏ khoai (43), đèn dầu (28/52).
# Bỏ nón lá/ấm nước/thúng vì kịch bản không nhắc.
tui_tien=fill_rects(old.crop((430,942,725,1152)),[(0,0,125,17)])
cuoc=fill_rects(old.crop((1045,955,1460,1152)),[(0,0,265,15)])
y=row([('Điếu cày',old,(20,940,425,1152)),('Túi tiền',tui_tien,None),
       ('Bát cơm',old,(795,968,1025,1152)),('Cuốc',cuoc,None),
       ('Chõng tre',old,(1495,940,2040,1152)),('Gậy chống',new,(500,1260,730,1595)),
       ('Giỏ khoai',new,(820,1270,1180,1595)),('Đèn dầu',new,(1600,1320,1860,1595))],y,205,8)
print('bottom',y)
out=os.path.join(base,'01-lao-hac-mo-rong.jpg')
im.save(out,quality=94,subsampling=1)
print(out,im.size)
