import math, subprocess, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BASE='/home/hatch/workspace/your_files/Lao-Hac/2d-chuyen-dong-v2/'
CH={
 'ong': dict(file=BASE+'media-generation-watercolor-storybook-illustrat-0-fcd62023-e231-49ac-b5c2-64b5b6329f69.webp',
   eyes=[(0.445,0.375),(0.54,0.375)], eye_r=(0.028,0.022), mouth=(0.49,0.515), mouth_r=(0.045,0.028),
   hand=(0.20,0.88), hand_r=(0.13,0.16), skin=(232,190,160), cx=0.47),
 'lao': dict(file=BASE+'media-generation-watercolor-storybook-illustrat-0-7cf65098-7959-4011-a35a-61fbbdf22395.webp',
   eyes=[(0.47,0.21),(0.56,0.21)], eye_r=(0.024,0.018), mouth=(0.515,0.30), mouth_r=(0.04,0.024),
   hand=(0.36,0.78), hand_r=(0.16,0.17), skin=(205,160,125), cx=0.50),
 'dog': dict(file=BASE+'media-generation-watercolor-storybook-illustrat-0-8a225044-1493-483e-ba24-ed304dec9423.webp',
   eyes=[(0.36,0.375),(0.47,0.375)], eye_r=(0.03,0.026), mouth=(0.415,0.515), mouth_r=(0.05,0.035),
   hand=(0.60,0.55), hand_r=(0.11,0.14), skin=(245,205,140), cx=0.42),
}
for c in CH.values(): c['img']=Image.open(c['file']).convert('RGB')

# audio amplitude per frame
raw=subprocess.check_output(['ffmpeg','-v','error','-t','30','-i','/home/hatch/workspace/your_files/Lao-Hac/giong-15-phut/Lao-Hac-giong-15-phut.mp3','-ac','1','-ar','16000','-f','s16le','-'])
a=np.frombuffer(raw,dtype=np.int16).astype(float)/32768
FPS=30; DUR=30.0; N=int(FPS*DUR)
amp=[]
for i in range(N):
    s=a[int(i/FPS*16000):int((i+1)/FPS*16000)]
    amp.append(min(1.0,(np.sqrt((s**2).mean()) if len(s) else 0)*4))
amp=np.convolve(amp,np.ones(3)/3,mode='same')

SHOTS=[ # start,end,char,subtitle,speaking
 (0,5.6,'lao','Một ông lão bán con chó của mình\nrồi khóc như mất một đứa con.',False),
 (5.6,11.4,'dog','Mà gọi là con chó thì sai bét:\nnó là CẬU Vàng, thiếu gia bốn chân!',False),
 (11.4,16.8,'ong','Tôi là ông giáo làng,\nnhà cạnh nhà lão Hạc.',True),
 (16.8,21.8,'ong','Tôi cũng nghèo bền vững…\nví mỏng, ý kiến dày.',True),
 (21.8,26.2,'lao','Làng tôi ngày ấy,\nkhông có ruộng thì làm thuê theo ngày.',False),
 (26.2,30.0,'dog','Ốm nằm một ngày\nlà bụng trống một ngày.',False),
]
FONTS=['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
def font(sz): return ImageFont.truetype(FONTS[0],sz)

def feather_mask(w,h):
    m=Image.new('L',(w,h),0); d=ImageDraw.Draw(m); d.ellipse([2,2,w-2,h-2],fill=255)
    return m.filter(ImageFilter.GaussianBlur(min(w,h)*0.18))

def patch_move(img,cx,cy,rx,ry,dx,dy,angle=0):
    W,H=img.size; x0,y0=int((cx-rx)*W),int((cy-ry)*H); x1,y1=int((cx+rx)*W),int((cy+ry)*H)
    x0,y0=max(0,x0),max(0,y0); x1,y1=min(W,x1),min(H,y1)
    p=img.crop((x0,y0,x1,y1))
    if angle: p=p.rotate(angle,resample=Image.BICUBIC,center=(p.width/2,p.height*0.85))
    img.paste(p,(x0+int(dx),y0+int(dy)),feather_mask(p.width,p.height))

def frame(t,W,H):
    shot=[s for s in SHOTS if s[0]<=t<s[1]][0]
    _,_,name,sub,speaking=shot; c=CH[name]; src=c['img']
    prog=(t-shot[0])/(shot[1]-shot[0])
    # crop to aspect, slow push-in
    zoom=1.0+0.07*prog
    ar=W/H; sw,sh=src.size
    cw=int(min(sw,sh*ar)/zoom); ch=int(cw/ar)
    cx=int(c['cx']*sw); cy=int(sh*0.46)
    x0=min(max(0,cx-cw//2),sw-cw); y0=min(max(0,cy-ch//2),sh-ch)
    img=src.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.LANCZOS)
    # head tilt / bob (whole-frame slight rotate+bob, limited animation feel)
    ang=math.sin(t*1.4)*0.7
    img=img.rotate(ang,resample=Image.BICUBIC,center=(W/2,H*0.45))
    bob=int(math.sin(t*2.2)*H*0.004)
    img=img.transform((W,H),Image.AFFINE,(1,0,0,0,1,-bob),resample=Image.BICUBIC)
    # map src coords -> frame coords
    def mp(px,py): return ((px*sw-x0)/cw, (py*sh-y0)/ch)
    i=min(N-1,int(t*FPS)); av=float(amp[i])
    # jaw / mouth flap synced to voice amplitude (speaker) or small reaction
    mx,my=mp(*c['mouth']); mrx=c['mouth_r'][0]*sw/cw; mry=c['mouth_r'][1]*sh/ch
    flap=(av*H*0.012) if speaking else (math.sin(t*3)*H*0.002 if name=='dog' else 0)
    if flap>0.5: patch_move(img,mx,my,mrx,mry,0,flap)
    # hand / paw gesture
    hx,hy=mp(*c['hand']); hrx=c['hand_r'][0]*sw/cw; hry=c['hand_r'][1]*sh/ch
    gest=math.sin(t*2.6)*(3.5 if speaking or name=='dog' else 1.5)
    patch_move(img,hx,hy,hrx,hry,math.sin(t*2.6)*W*0.004,abs(math.cos(t*2.6))*H*0.004,angle=gest)
    # blink every ~3.4s
    ph=t%3.4
    if ph<0.14:
        k=math.sin(ph/0.14*math.pi)
        d=ImageDraw.Draw(img,'RGBA')
        for ex,ey in c['eyes']:
            fx,fy=mp(ex,ey); erx=c['eye_r'][0]*sw/cw*W; ery=c['eye_r'][1]*sh/ch*H
            d.ellipse([fx*W-erx,fy*H-ery*k,fx*W+erx,fy*H+ery*k],fill=c['skin']+(235,))
            d.line([fx*W-erx,fy*H,fx*W+erx,fy*H],fill=(60,40,30,255),width=max(2,int(H*0.004)))
    # subtitle upper area, dark backing, yellow like reference style (own text)
    d=ImageDraw.Draw(img,'RGBA'); fs=int(H*0.045) if W>H else int(W*0.052)
    lines=sub.split('\n')
    while fs>14 and max(d.textlength(l,font=font(fs)) for l in lines)>W*0.88: fs-=2
    f=font(fs)
    tw=max(d.textlength(l,font=f) for l in lines); th=fs*1.25*len(lines)
    bx=(W-tw)/2; by=H*0.045
    d.rounded_rectangle([bx-18,by-10,bx+tw+18,by+th+8],radius=14,fill=(20,15,10,165))
    for j,l in enumerate(lines):
        lw=d.textlength(l,font=f)
        d.text(((W-lw)/2,by+j*fs*1.25),l,font=f,fill=(255,220,90),stroke_width=2,stroke_fill=(40,25,10))
    return img

def render(W,H,out):
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
      '-t','30','-i','/home/hatch/workspace/your_files/Lao-Hac/giong-15-phut/Lao-Hac-giong-15-phut.mp3',
      '-map','0:v','-map','1:a','-c:v','libx264','-profile:v','high','-pix_fmt','yuv420p','-color_range','tv','-crf','18','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',out],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i/FPS,W,H).tobytes())
    p.stdin.close(); p.wait(); print(out,p.returncode)

if __name__=='__main__':
    import sys
    if sys.argv[1]=='test':
        for t in [2,8,14,24]:
            frame(t,1280,720).save(f'/tmp/v2frame{t}.jpg',quality=88)
            frame(t,720,1280).save(f'/tmp/v2frame{t}d.jpg',quality=88)
    else:
        render(1280,720,BASE+'Lao-Hac-2D-mau-nuoc-30s-ngang.mp4')
        render(720,1280,BASE+'Lao-Hac-2D-mau-nuoc-30s-doc.mp4')
