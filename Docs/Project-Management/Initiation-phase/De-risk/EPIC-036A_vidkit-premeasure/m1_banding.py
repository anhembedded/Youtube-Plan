import sys,glob,numpy as np
from PIL import Image
S=sys.argv[1]
def lin(x): return np.where(x<=0.04045,x/12.92,((x+0.055)/1.055)**2.4)
def enc(x): return np.where(x<=0.0031308,x*12.92,1.055*np.power(np.clip(x,1e-9,1),1/2.4)-0.055)
def chain8(img):  # 8-bit chain: darken grade, vignette, 60% overlay of a dark tint, each step rounds to 8 bit
    a=img.astype(np.float64)
    a=np.round(a*0.55)                      # night grade darken
    h,w,_=a.shape; yy,xx=np.mgrid[0:h,0:w]; v=1-0.5*(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)/2
    a=np.round(a*v[...,None])               # vignette
    a=np.round(a*0.6+np.array([8,10,14])*0.4) # tint overlay
    a=np.round(a*1.8)                        # lift back (final grade)
    return np.clip(a,0,255)
def chain16(img):
    a=img.astype(np.float64)/255
    a=a*0.55
    h,w,_=a.shape; yy,xx=np.mgrid[0:h,0:w]; v=1-0.5*(((xx-w/2)/(w/2))**2+((yy-h/2)/(h/2))**2)/2
    a=a*v[...,None]
    a=a*0.6+(np.array([8,10,14])/255)*0.4
    a=a*1.8
    return np.clip(np.round(a*255),0,255)
def score(a):  # banding: fraction of dark pixels (<64) sitting in flat runs >=8 px horizontally that differ by exactly 1 level from neighbour run
    g=a.mean(axis=2).round().astype(int)
    dark=g<64
    d=np.diff(g,axis=1)
    # distinct levels used in dark range
    lv=len(np.unique(g[dark])) if dark.any() else 0
    # count of 1-level steps between long runs
    steps=(np.abs(d)==1)&dark[:,1:]
    return lv,steps.sum()/max(1,dark.sum())
rows=[]
for f in sorted(glob.glob(S+'/f*.png')):
    im=np.array(Image.open(f).convert('RGB'))
    if np.mean(im)>90: continue
    a8,a16=chain8(im),chain16(im)
    ref=chain16(im)  # float reference
    err8=np.abs(a8-ref).mean(); 
    l8,s8=score(a8);l16,s16=score(a16)
    rows.append((f.split('/')[-1],round(im.mean(),1),l8,l16,round(s8,4),round(s16,4),round(err8,3)))
for r in rows: print(r)
