import cv2,numpy as np,time
from PIL import Image
rng=np.random.default_rng(1)
def t(fn,n=20):
    fn(); t0=time.perf_counter()
    for _ in range(n): fn()
    return (time.perf_counter()-t0)/n*1000
for (W,H) in ((854,480),(1920,1080)):
    base=np.array(Image.open("m1/f100.png").convert("RGBA").resize((W,H)))
    # particles: N sprites 24px with alpha, additive; Pillow paste vs numpy vectorised splat
    sprite=Image.new("RGBA",(24,24),(255,230,180,120))
    def part(N):
        def f():
            im=Image.fromarray(base)
            for i in range(N): im.alpha_composite(sprite,(int(rng.integers(0,W-24)),int(rng.integers(0,H-24))))
            return im
        return f
    # puppet / mesh warp: 12x20 mesh -> dense remap
    gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    def warp():
        dx=(6*np.sin(gy/40)).astype(np.float32); return cv2.remap(base,gx+dx,gy,cv2.INTER_LINEAR)
    # DOF: 5 depth bins, blur each by CoC, composite with masks
    depth=np.tile(np.linspace(0,1,W,dtype=np.float32),(H,1))
    def dof():
        out=np.zeros(base.shape,np.float32)
        for k in range(5):
            m=(np.abs(depth-k/4)<0.125).astype(np.float32)[...,None]
            b=cv2.GaussianBlur(base,(0,0),1+k*3).astype(np.float32); out+=b*m
        return out
    # 16-bit linear: sRGB->linear->blend->sRGB on whole frame with LUTs (float32)
    lut_in=((np.arange(256)/255)**2.2).astype(np.float32); 
    def lin16():
        a=lut_in[base[...,:3]]; b=lut_in[base[...,:3]]*0.5; c=a*0.6+b*0.4
        return (np.power(np.clip(c,0,1),1/2.2)*255).astype(np.uint8)
    def plain8():
        return cv2.addWeighted(base,0.6,base,0.4,0)
    print(f"{W}x{H}: particles100 {t(part(100)):.1f}ms  particles500 {t(part(500)):.1f}ms  meshwarp {t(warp):.1f}ms  dof5 {t(dof):.1f}ms  linear-blend {t(lin16):.1f}ms vs 8-bit blend {t(plain8):.1f}ms")
