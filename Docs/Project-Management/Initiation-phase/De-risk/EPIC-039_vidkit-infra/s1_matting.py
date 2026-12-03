import sys,time,glob,os
from PIL import Image
from rembg import new_session, remove
img=sorted(glob.glob("Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-025_vi/images/VA-0[23]*.png"))+sorted(glob.glob("Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/who-controlled-the-village/produce/VP-025_vi/images/VA-30*"))
img=img[:3]; print([os.path.basename(i) for i in img])
for model in ["u2net","isnet-general-use","birefnet-general-lite"]:
    try:
        t=time.perf_counter(); s=new_session(model); load=time.perf_counter()-t
        ts=[]
        for f in img:
            im=Image.open(f).convert("RGB"); im.thumbnail((1024,1024))
            t=time.perf_counter(); out=remove(im,session=s); ts.append(time.perf_counter()-t)
            out.save("matte_%s_%s.png"%(model,os.path.basename(f)[:5]))
        mp=[os.path.getsize(p) for p in glob.glob(os.path.expanduser("~/.rembg/models/%s/*.onnx"%model))]
        print(model,"load_s",round(load,1),"per_image_s",[round(x,2) for x in ts],"model_MB",[round(m/1e6) for m in mp],flush=True)
    except Exception as e: print(model,"FAILED",str(e)[:120],flush=True)
