from PIL import Image, ImageDraw, ImageFont
import os,sys
sys.path.insert(0,os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan'))
from qc_clean import pad_smart,fill_rects
base=os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-gon-nhan-duoi-chan')
old=Image.open(os.path.expanduser('~/workspace/your_files/Lao-Hac/neo-day-du/02-cau-vang.jpg')).convert('RGB')
new=Image.open(os.path.join(base,'media-generation-create-one-supplemental-charac-0-af956ba6-6b35-4a34-844a-8aca3dc6b68d.webp')).convert('RGB')
W,H=2560,1845
bg=(247,240,223); ink=(62,39,20); muted=(122,91,58); pill=(255,252,244); border=(166,132,91)
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
title=ImageFont.truetype(font,56); sub=ImageFont.truetype(font,25)
d.text((38,22),'CẬU VÀNG',font=title,fill=ink)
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
def row(items,y,img_h,cols):
    gap=18; margin=36; cell=(W-2*margin-gap*(cols-1))//cols
    total=cell*len(items)+gap*(len(items)-1); x=(W-total)//2
    for text,src,coords in items:
        contain(src if coords is None else src.crop(coords),(x,y,cell,img_h))
        label(x+cell//2,y+img_h+7,text,min(cell-8,430),31)
        x+=cell+gap
    return y+img_h+57+14

# Vá mảnh của ô kề lọt vào mép crop bằng màu nền gốc của sheet bổ sung
_bg=(254,238,212)
nhay=fill_rects(new.crop((1275,85,1660,765)),[(338,380,385,700)])
phoi=fill_rects(new.crop((1640,400,2220,690)),[(490,0,580,75),(552,60,580,290,'p'),(0,15,20,185,'p')])
gay=fill_rects(new.crop((2135,290,2558,740)),[(0,190,85,450)])
day=fill_rects(old.crop((895,905,1370,1152)),[(0,0,235,58),(238,0,335,24)])
# Góc/dáng cơ bản + ngồi chờ suất cơm (cảnh 05), lấy từ neo gốc đã duyệt
y=96
y=row([('Trước',old,(35,30,290,535)),('3/4',old,(330,30,705,535)),
       ('Nghiêng',old,(725,30,1250,535)),('Sau',old,(1275,30,1475,550)),
       ('Cận đầu',old,(1505,30,2010,600)),('Ngồi chờ cơm',old,(40,555,350,1055))],y,440,6)
# Dáng theo cảnh: ngửa bụng lim dim (14), nằm canh lão ốm (19), sủa trông vườn (26),
# nhảy nhót dắt dây (30-32), nằm góc hiên phơi nắng (27/58)
y=row([('Nằm ngửa bụng',new,(5,145,385,745)),('Nằm canh chõng',new,(390,195,855,705)),
       ('Sủa trông vườn',new,(842,118,1292,698)),('Nhảy dắt dây',nhay,None),
       ('Nằm phơi nắng',phoi,None)],y,400,5)
# Biểu cảm: oai/tỉnh bơ (04), lim dim hưởng thụ (14), tai dựng chăm chú (19),
# tin tưởng vẫy đuôi (30-32), gầy mệt nhưng trung thành (25)
y=row([('Oai tỉnh bơ',new,(5,870,395,1375)),('Lim dim hưởng thụ',new,(425,895,805,1375)),
       ('Tai dựng chăm chú',new,(845,835,1245,1375)),('Tin tưởng vẫy đuôi',new,(1245,885,1655,1375)),
       ('Gầy mệt trung thành',gay,None)],y,350,5)
# Vật phẩm: bát ăn riêng (05/33), phần cá kho trong bát (05), dây dắt (31), ổ rơm góc hiên (58)
y=row([('Bát ăn riêng',old,(478,928,792,1142)),('Cá kho trong bát',new,(2085,935,2540,1335)),
       ('Dây dắt',day,None),('Ổ rơm góc hiên',old,(1395,898,1990,1148))],y,255,4)
print('bottom',y)
out=os.path.join(base,'02-cau-vang-mo-rong.jpg')
im.save(out,quality=94,subsampling=1)
print(out,im.size)
