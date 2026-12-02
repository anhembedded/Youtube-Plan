import cv2,numpy as np,time,sys,glob
S=sys.argv[1]
rng=np.random.default_rng(7)
res={}
def run(name,img,track):
    h,w=img.shape[:2]; pts=[]; frames=[]
    # known path: sinusoidal pan 120px + zoom 1.0->1.25 + rotation 6deg, 60 frames, with noise and blur
    for i in range(60):
        u=i/59; dx=120*np.sin(u*3.1); dy=40*u; s=1+0.25*u; a=6*u
        M=cv2.getRotationMatrix2D((w/2,h/2),a,s); M[:,2]+=(dx,dy)
        f=cv2.warpAffine(img,M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        f=cv2.GaussianBlur(f,(0,0),1.2); f=np.clip(f.astype(np.float32)+rng.normal(0,3,f.shape),0,255).astype(np.uint8)
        frames.append(f); pts.append(M@np.array([cx,cy,1.0]))
    t0=time.time(); est=track(frames,(cx,cy)); dt=(time.time()-t0)/60*1000
    err=np.linalg.norm(np.array(est)-np.array(pts),axis=1)
    return err,dt
def lk(frames,p0):
    g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in frames]
    # track 25 points around p0 with pyramidal LK; median displacement
    ys,xs=np.mgrid[-40:41:20,-40:41:20]; P=np.float32(np.stack([xs.ravel()+p0[0],ys.ravel()+p0[1]],1)).reshape(-1,1,2)
    c0=np.array(p0); out=[tuple(c0)]; cur=P; 
    for i in range(1,len(g)):
        nxt,st,_=cv2.calcOpticalFlowPyrLK(g[i-1],g[i],cur,None,winSize=(31,31),maxLevel=4)
        ok=st.ravel()==1
        if ok.sum()<4: out.append(out[-1]);cur=nxt;continue
        # similarity transform of the patch fit -> move centre
        A,_=cv2.estimateAffinePartial2D(cur[ok],nxt[ok]); c=A@np.array([*out[-1],1.0]); out.append(tuple(c)); cur=nxt
    return out
def tmpl(frames,p0):
    g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in frames]; r=40
    out=[p0]; t=g[0][int(p0[1])-r:int(p0[1])+r,int(p0[0])-r:int(p0[0])+r]; c=np.array(p0)
    for i in range(1,len(g)):
        x0,y0=int(c[0])-r-30,int(c[1])-r-30; win=g[i][max(0,y0):y0+2*r+60,max(0,x0):x0+2*r+60]
        m=cv2.matchTemplate(win,t,cv2.TM_CCOEFF_NORMED); _,_,_,l=cv2.minMaxLoc(m); c=np.array([max(0,x0)+l[0]+r,max(0,y0)+l[1]+r],float); out.append(tuple(c))
        t=g[i][int(c[1])-r:int(c[1])+r,int(c[0])-r:int(c[0])+r]  # update template
    return out
for f in sorted(glob.glob(S+'/../m1/f*.png'))[:12]:
    img=cv2.imread(f); h,w=img.shape[:2]; cx,cy=w//2,h//2
    for n,tr in (("LK",lk),("template",tmpl)):
        e,dt=run(n,img,tr); res.setdefault(n,[]).append((e.mean(),e.max(),e[-1],dt))
for n,v in res.items():
    v=np.array(v); print(n,"mean err px %.2f  worst-max %.2f  median final %.2f  ms/frame %.1f"%(v[:,0].mean(),v[:,1].max(),np.median(v[:,2]),v[:,3].mean()),"frames with final>10px:",(v[:,2]>10).sum(),"/",len(v))
