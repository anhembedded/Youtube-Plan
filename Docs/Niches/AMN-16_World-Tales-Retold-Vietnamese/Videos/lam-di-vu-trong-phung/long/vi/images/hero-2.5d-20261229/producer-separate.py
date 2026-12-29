import os, json, cv2, numpy as np
from PIL import Image
import onnxruntime as ort

ROOT=os.path.expanduser("~/workspace/repos/Youtube-Plan/Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese/Videos/lam-di-vu-trong-phung/long/vi")
OUT=os.path.join(ROOT,"images/hero-2.5d-20261229")
# code, src rel, parallax, qc, subject_boxes(normalized, person components whose centroid inside), fg_polys, fg_person_boxes, sub_poly(optional non-person subject)
H=[
 ("SC01-KF01a","images/sc01-20261229/SC01-KF01a-v3.png","Push-in nhẹ","QC viền tóc & khung cửa",[(.50,.05,.75,1.0)],[[(0,0),(.27,0),(.27,1),(0,1)]],[],None),
 ("SC01-KF06a","images/sc01-20261229/SC01-KF06a-v6.png","Reveal chậm","cấm ghost mép tay; take v6 giữ nguyên",[(.72,.02,.96,1.0)],[[(.93,0),(1,0),(1,1),(.93,1)],[(0,.52),(.34,.60),(.34,1),(0,1)]],[],None),
 ("SC02-KF01a","images/sc02-20261229/SC02-KF01a.png","Drift ngang dịu","dust nhẹ ngoài mặt; fg tán lá",[(.30,.20,.55,.90)],[[(0,0),(1,0),(1,.16),(0,.22)],[(0,0),(.30,0),(.24,.55),(0,.55)]],[],None),
 ("SC03-KF01a","images/sc03-20261229/SC03-KF01a.png","Push-in ngắn 3s","fg cạnh bàn/báo",[(.52,.18,.70,.92)],[[(0,.66),(.44,.74),(.44,1),(0,1)]],[],None),
 ("SC05-KF01a","images/sc05-20261229/SC05-KF01a-v2.png","Drift ngang chậm","sub Huyền&Lưu; fg phong bì/mép bàn",[(.22,.15,.48,.75),(.58,.20,.82,.80)],[[(.18,.80),(.82,.80),(.82,1),(.18,1)]],[],None),
 ("SC07-KF01a","images/sc07-20261229/SC07-KF01a.png","Hold vi mô","cấm halo xanh quanh tóc Lưu; fg gồm lưng Huyền/ghế tiền cảnh + mép cửa phải",[(.65,.10,.85,.80)],[[(.95,0),(1,0),(1,1),(.95,1)]],[(0,.15,.50,1.0)],None),
 ("SC08-KF12a","images/sc08-20261229/SC08-KF12a-v2.png","Quiet-hold ≤1.04","0 particle; fg khe/cánh cửa trái",[(.30,.20,.65,1.0)],[[(0,0),(.17,0),(.17,1),(0,1)]],[],None),
 ("SC09-KF01a","images/sc09-20261229/SC09-KF01a-v4.png","Push-in chậm","sub Huyền+Kim (tránh lỗ); fg ly/hoa mờ",[(.36,.18,.80,1.0)],[[(0,.42),(.40,.55),(.40,1),(0,1)],[(0,.86),(1,.86),(1,1),(0,1)]],[],None),
 ("SC11-KF01a","images/sc11-20261229/SC11-KF01a.png","Drift thoáng gió núi","sub xe+Huyền+Tân cạnh xe; fg cỏ dưới",[(.45,.30,.65,.90),(.10,.30,.30,.75)],[[(0,.80),(1,.74),(1,1),(0,1)],[(0,.35),(.17,.45),(.17,1),(0,1)]],[],None),
 ("SC13-KF12a","images/sc13-20261229/SC13-KF12a.png","Pull-back chậm","Huyền cao hơn đám đông là chủ ý owner; fg khách tiền cảnh dưới",[(.48,.40,.62,.95)],[[(0,.82),(1,.82),(1,1),(0,1)]],[],None),
 ("SC15-KF07a","images/sc15-20261229/SC15-KF07a.png","Quiet-hold ≤1.04","sub Huyền nhỏ lưng ôm va ly; fg mép cổng hai rìa",[(.40,.55,.58,.95)],[[(0,0),(.15,0),(.15,1),(0,1)],[(.90,0),(1,0),(1,1),(.90,1)]],[],None),
 ("SC20-KF01a","images/sc20-20261229/SC20-KF01a.png","Quiet-hold sáng trong","sub cửa sổ/phố; fg rèm trái + người/vở phải-dưới",[],[[(0,0),(.52,0),(.52,1),(0,1)],[(0,.82),(.60,.82),(.60,1),(0,1)],[(.88,0),(1,0),(1,1),(.88,1)]],[],[(.55,.02),(.86,.02),(.86,.88),(.55,.88)]),
 ("END-03","images/epilogue-20261229/END-03-v5.png","Parallax ngược 2 lớp","owner duyệt; fg bokeh đèn hai rìa",[(.34,.02,.88,1.0)],[[(0,0),(.16,0),(.16,1),(0,1)],[(.90,0),(1,0),(1,1),(.90,1)]],[],None),
 ("END-01","images/epilogue-20261229/END-01-v1.png","Parallax ngược; push-in neo mắt","chờ owner duyệt; fg tối rìa trái/dưới",[(.34,.02,.92,1.0)],[[(0,0),(.14,0),(.14,1),(0,1)],[(0,.88),(1,.88),(1,1),(0,1)]],[],None),
 ("END-05","images/epilogue-20261229/END-05-v1.png","Parallax ngược; push-in","chờ owner duyệt; fg bokeh nến hai rìa",[(.36,.10,.92,1.0)],[[(0,0),(.15,0),(.15,1),(0,1)],[(.88,0),(1,0),(1,1),(.88,1)]],[],None),
 ("END-07","images/epilogue-20261229/END-07-v1.png","Parallax ngược; pull-back","chờ owner duyệt; fg lan can dưới + cột phải",[(.30,.15,.82,1.0)],[[(0,.84),(1,.80),(1,1),(0,1)],[(.87,0),(1,0),(1,1),(.87,1)]],[],None),
 ("END-09","images/epilogue-20261229/END-09-v1.png","Parallax ngược; push-in ≤1.05, giữ 10s","chờ owner duyệt; fg lá nắng rìa trên",[(.36,.12,.86,1.0)],[[(0,0),(1,0),(1,.15),(0,.20)]],[],None),
]
sess=ort.InferenceSession(os.path.expanduser("~/workspace/.models/isnet-general-use.onnx"),providers=["CPUExecutionProvider"])

def person_alpha(img):
    w,h=img.size; im=np.array(img.resize((1024,1024))).astype(np.float32)/255.0
    im=(im-0.5)/1.0; x=im.transpose(2,0,1)[None]
    y=sess.run(None,{sess.get_inputs()[0].name:x})[0][0,0]
    y=(y-y.min())/(y.max()-y.min()+1e-8)
    return cv2.resize(y.astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR)

def components(alpha):
    m=(alpha>0.5).astype(np.uint8)
    n,lab,stats,cents=cv2.connectedComponentsWithStats(m,8)
    comps=[]
    for i in range(1,n):
        if stats[i,cv2.CC_STAT_AREA]<800: continue
        comps.append((i,cents[i],stats[i]))
    return lab,comps

def in_boxes(c,w,h,boxes):
    x,y=c[0]/w,c[1]/h
    return any(b[0]<=x<=b[2] and b[1]<=y<=b[3] for b in boxes)

def poly_mask(shape,polys):
    m=np.zeros(shape,np.uint8); h,w=shape
    for p in polys:
        pts=np.array([(x*w,y*h) for x,y in p],np.int32); cv2.fillPoly(m,[pts],1)
    return m.astype(np.float32)

def feather(a,px=2):
    k=px*2+1; return cv2.GaussianBlur(a,(k,k),0)

def decontaminate(rgb,alpha):
    # erode colour fringe: replace edge band colours with eroded interior colours
    m=(alpha>0.5).astype(np.uint8)
    er=cv2.erode(m,np.ones((5,5),np.uint8))
    band=(m-er)>0
    # fill band by inpainting from interior
    filled=cv2.inpaint(rgb,band.astype(np.uint8)*255,3,cv2.INPAINT_TELEA)
    out=rgb.copy(); out[band]=filled[band]; return out

def fill_bg(rgb,hole):
    mask=hole>0
    img=rgb.astype(np.float32)
    # pyramid diffusion: solve at coarse scales first, then refine
    cur=img.copy()
    for scale,iters in [(16,300),(8,200),(4,120),(2,60),(1,30)]:
        if scale>1:
            small=cv2.resize(cur,None,fx=1/scale,fy=1/scale,interpolation=cv2.INTER_AREA)
            m=cv2.resize(mask.astype(np.uint8),(small.shape[1],small.shape[0]),interpolation=cv2.INTER_AREA)>0.2
            known=cv2.resize(img,None,fx=1/scale,fy=1/scale,interpolation=cv2.INTER_AREA)
            small[~m]=known[~m]
        else:
            small=cur.copy(); m=mask; small[~m]=img[~m]
        for _ in range(iters):
            b=cv2.blur(small,(5,5)); small[m]=b[m]
        cur=cv2.resize(small,(rgb.shape[1],rgb.shape[0]),interpolation=cv2.INTER_LINEAR) if scale>1 else small
    out=cur.copy()
    hp=img-cv2.GaussianBlur(img,(0,0),6)
    out[mask]+=(hp*0.3)[mask]
    out=np.clip(out,0,255).astype(np.uint8); out[~mask]=rgb[~mask]; return out

def save_layer(rgb,alpha,path):
    a=np.clip(alpha,0,1)
    rgba=np.dstack([rgb,(a*255).astype(np.uint8)])
    Image.fromarray(rgba,'RGBA').save(path)

manifest=[]
import sys
ONLY=set(sys.argv[1:])
for code,src,par,qc,sub_boxes,fg_polys,fg_boxes,sub_poly in H:
    if ONLY and code not in ONLY: continue
    p=os.path.join(ROOT,src); img=Image.open(p).convert('RGB'); rgb=np.array(img); h,w=rgb.shape[:2]
    alpha=person_alpha(img)
    lab,comps=components(alpha)
    sub=np.zeros((h,w),np.float32); fg=np.zeros((h,w),np.float32)
    for i,c,st in comps:
        comp=np.where(lab==i,alpha,0)
        if in_boxes(c,w,h,sub_boxes): sub=np.maximum(sub,comp)
        elif in_boxes(c,w,h,fg_boxes): fg=np.maximum(fg,comp)
    if sub_poly: sub=np.maximum(sub,poly_mask((h,w),[sub_poly]))
    if code=="SC11-KF01a": # Tan standing by car, missed by ISNet component
        sub=np.maximum(sub,poly_mask((h,w),[[(.235,.33),(.345,.33),(.345,.74),(.235,.74)]]))
        fg=np.where(sub>0.5,0,fg)
    if code=="SC13-KF12a":
        # sub = component nearest centre among tall ones; fg = bottom crowd components (already), remove sub from fg
        fg=np.where(sub>0.5,0,fg)
    fg=np.maximum(fg,poly_mask((h,w),fg_polys))
    fg=np.where(sub>0.5,0,fg)  # subject wins overlap
    # feather 2px, keep interior solid
    sub_f=np.maximum(feather(sub,2), (sub>0.98).astype(np.float32))
    fg_f=np.maximum(feather(fg,3), (fg>0.98).astype(np.float32)*0.98)
    fg_f=np.where(sub>0.5,0,fg_f)
    hole=np.maximum((sub>0.3).astype(np.float32),(fg>0.3).astype(np.float32))
    hole=cv2.dilate(hole,np.ones((15,15),np.uint8))
    bg=fill_bg(rgb,hole)
    d=os.path.join(OUT,code); os.makedirs(d,exist_ok=True)
    save_layer(bg,np.ones((h,w),np.float32),os.path.join(d,f"{code}-bg.png"))
    save_layer(decontaminate(rgb,sub),sub_f,os.path.join(d,f"{code}-sub.png"))
    save_layer(decontaminate(rgb,fg),fg_f,os.path.join(d,f"{code}-fg.png"))
    # shifted composite preview: bg -8, sub +6, fg +14 (x), crop centre to hide edges
    def shift(a,dx):
        M=np.float32([[1,0,dx],[0,1,0]]); return cv2.warpAffine(a,M,(w,h),borderMode=cv2.BORDER_REPLICATE)
    comp=shift(bg,-8).astype(np.float32)
    for layer,dx in [(np.dstack([decontaminate(rgb,sub),sub_f*255]),6),(np.dstack([decontaminate(rgb,fg),fg_f*255]),14)]:
        L=shift(layer.astype(np.float32),dx); a=L[:,:,3:4]/255.0; comp=comp*(1-a)+L[:,:,:3]*a
    prev=Image.fromarray(comp.astype(np.uint8)).crop((40,20,w-40,h-20)); prev.thumbnail((1024,576))
    # side-by-side original | shifted
    orig=img.crop((40,20,w-40,h-20)); orig.thumbnail((1024,576))
    sheet=Image.new('RGB',(orig.width,orig.height+prev.height+22),'white')
    from PIL import ImageDraw; dr=ImageDraw.Draw(sheet)
    dr.text((6,4),f"{code} original (top) | shifted composite bg-8/sub+6/fg+14 (bottom)",fill='black')
    sheet.paste(orig,(0,22)); sheet.paste(prev,(0,22+orig.height))
    sheet.save(os.path.join(d,f"{code}-preview-shift.jpg"),quality=88)
    manifest.append(dict(code=code,src=src,size=f"{w}x{h}",parallax=par,qc=qc,sub_cov=round(float((sub>0.5).mean()),3),fg_cov=round(float((fg>0.5).mean()),3)))
    print(code,"done sub",manifest[-1]['sub_cov'],"fg",manifest[-1]['fg_cov'],flush=True)
json.dump(manifest,open(os.path.join(OUT,'manifest.json'),'w'),ensure_ascii=False,indent=1)
print("ALL DONE")
