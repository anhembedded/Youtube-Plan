"""EPIC-039C: the full-frame affine warp of `vidkit` (Pillow AFFINE BICUBIC, `core/impl/affine.py`) against OpenCV warpAffine on a real picture (CR-1, CR-2). Usage: python3 s1_affine.py <picture.png>"""
import json,statistics,sys,time
import cv2,numpy as np
from PIL import Image
sys.path.insert(0,"tools/vidkit")
from vidkit.core.impl.affine import Affine
src=Image.open(sys.argv[1]).convert("RGBA"); size=(1920,1080); arr=np.asarray(src)
def med(fn,n=7):
    fn(); t=[]
    for _ in range(n):
        s=time.perf_counter(); fn(); t.append((time.perf_counter()-s)*1000)
    return round(statistics.median(t),1)
def cvw(m):
    f=int(1/abs(m.a*m.e-m.b*m.d)**0.5); mm=m; pre=arr
    if f>=2: pre=cv2.resize(arr,(arr.shape[1]//f,arr.shape[0]//f),interpolation=cv2.INTER_AREA); mm=Affine.scale(f).then(m)
    i=mm.inverse(); M=np.array([[i.a,i.b,i.c],[i.d,i.e,i.f]])
    w=cv2.warpAffine(cv2.cvtColor(pre,cv2.COLOR_RGBA2mRGBA),M,size,flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    return cv2.cvtColor(w,cv2.COLOR_mRGBA2RGBA)
out={}
for name,s in {"pan_zoom_0.99":1920/(src.size[0]*0.95),"scale_0.5":0.5,"scale_0.3":0.3}.items():
    m=Affine.scale(s).then(Affine.translate(-30.4,-12.7))
    a=np.asarray(m.warp(src,size)).astype(int); b=cvw(m).astype(int); d=np.abs(a-b)
    out[name]={"pillow_ms":med(lambda:m.warp(src,size)),"opencv_u8_ms":med(lambda:cvw(m)),"mean_abs_diff":round(float(d.mean()),3),"max":int(d.max()),"pct_over_3":round(float((d>3).mean()*100),3)}
print(json.dumps(out,indent=1))
