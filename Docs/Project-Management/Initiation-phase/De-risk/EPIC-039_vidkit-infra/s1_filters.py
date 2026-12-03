import time,statistics,json,numpy as np,cv2,skia
from PIL import Image,ImageFilter,ImageEnhance,ImageChops
W,H=1920,1080
rng=np.random.default_rng(1)
frame=rng.integers(0,255,(H,W,4),dtype=np.uint8); frame[...,3]=255
layer=rng.integers(0,255,(100,300,4),dtype=np.uint8); layer[...,3]=200
def med(f,n=5):
    f(); ts=[]
    for _ in range(n):
        t=time.perf_counter(); f(); ts.append((time.perf_counter()-t)*1000)
    return round(statistics.median(ts),2)
R={}
# 1 adjust (brightness 1.2, contrast 1.1) on the 300x100 layer, composited onto the frame
def pil_adj():
    im=Image.fromarray(layer); im=ImageEnhance.Brightness(im).enhance(1.2); im=ImageEnhance.Contrast(im).enhance(1.1)
    base=Image.fromarray(frame); base.alpha_composite(im,(800,400)); return base
def np_adj():
    l=layer.astype(np.float32); l[...,:3]=np.clip((l[...,:3]*1.2-128)*1.1+128,0,255)
    a=l[...,3:]/255; roi=frame[400:500,800:1100].astype(np.float32)
    out=frame.copy(); out[400:500,800:1100,:3]=(l[...,:3]*a+roi[...,:3]*(1-a)).astype(np.uint8); return out
def cv_adj():
    l=cv2.convertScaleAbs(layer[...,:3],alpha=1.2*1.1,beta=-128*1.1+128)
    a=layer[...,3:4].astype(np.float32)/255; roi=frame[400:500,800:1100,:3]
    out=frame.copy(); out[400:500,800:1100,:3]=(l*a+roi*(1-a)).astype(np.uint8); return out
def sk_adj():
    surf=skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(W,H)); c=surf.getCanvas()
    c.drawImage(skia.Image.fromarray(frame,colorType=skia.kRGBA_8888_ColorType) ,0,0)
    cf=skia.ColorFilters.Matrix([1.32,0,0,0,-0.1,0,1.32,0,0,-0.1,0,0,1.32,0,-0.1,0,0,0,1,0])
    p=skia.Paint(ColorFilter=cf); c.drawImage(skia.Image.fromarray(layer,colorType=skia.kRGBA_8888_ColorType),800,400,skia.SamplingOptions(),p)
    return surf.makeImageSnapshot().toarray()
R['adjust']={k:med(f) for k,f in dict(pillow=pil_adj,numpy=np_adj,opencv=cv_adj,skia=sk_adj).items()}
# 2 glow: blur radius 12 of layer, add over frame
def pil_glow():
    im=Image.fromarray(layer); g=im.filter(ImageFilter.GaussianBlur(12)); base=Image.fromarray(frame); base.alpha_composite(g,(800,400)); base.alpha_composite(im,(800,400)); return base
def cv_glow():
    g=cv2.GaussianBlur(layer,(0,0),12); out=frame.copy(); roi=out[400:500,800:1100]; out[400:500,800:1100]=cv2.add(roi,g); return out
def sk_glow():
    surf=skia.Surface.MakeRaster(skia.ImageInfo.MakeN32Premul(W,H)); c=surf.getCanvas()
    c.drawImage(skia.Image.fromarray(frame,colorType=skia.kRGBA_8888_ColorType),0,0)
    img=skia.Image.fromarray(layer,colorType=skia.kRGBA_8888_ColorType)
    p=skia.Paint(ImageFilter=skia.ImageFilters.Blur(12,12)); c.drawImage(img,800,400,skia.SamplingOptions(),p); c.drawImage(img,800,400)
    return surf.makeImageSnapshot().toarray()
R['glow']={k:med(f) for k,f in dict(pillow=pil_glow,opencv=cv_glow,skia=sk_glow).items()}
# 3 full-frame LUT (gamma)
lut=np.array([(i/255)**0.9*255 for i in range(256)],dtype=np.uint8)
def pil_lut(): return Image.fromarray(frame).convert('RGB').point(list(lut)*3)
def np_lut(): return lut[frame[...,:3]]
def cv_lut(): return cv2.LUT(frame[...,:3],lut)
R['full_lut']={k:med(f) for k,f in dict(pillow=pil_lut,numpy=np_lut,opencv=cv_lut).items()}
# 4 full-frame blur radius 8 + resize 2000->1920 (camera pan work)
big=rng.integers(0,255,(1200,2000,4),dtype=np.uint8)
def pil_rs(): return Image.fromarray(big).resize((W,H),Image.BICUBIC)
def cv_rs(): return cv2.resize(big,(W,H),interpolation=cv2.INTER_CUBIC)
def pil_bl(): return Image.fromarray(frame).filter(ImageFilter.GaussianBlur(8))
def cv_bl(): return cv2.GaussianBlur(frame,(0,0),8)
R['resize_cubic']={k:med(f) for k,f in dict(pillow=pil_rs,opencv=cv_rs).items()}
R['blur_full']={k:med(f) for k,f in dict(pillow=pil_bl,opencv=cv_bl).items()}
print(json.dumps(R,indent=1))
