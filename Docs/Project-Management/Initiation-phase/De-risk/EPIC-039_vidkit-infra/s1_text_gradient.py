"""EPIC-039C: text, dark gradient, blur and glow drawn with Pillow and Skia, saved side by side (CR-2). Run with a venv that has skia-python and Pillow."""
import sys,time,statistics,numpy as np,skia
from PIL import Image,ImageDraw,ImageFont,ImageFilter
FONT=sys.argv[1]; OUT=sys.argv[2]
W,H=960,270
def med(f,n=7):
    f(); t=[]
    for _ in range(n):
        s=time.perf_counter(); f(); t.append((time.perf_counter()-s)*1000)
    return round(statistics.median(t),2)
TXT="Ai kiểm soát ngôi làng? Làng Bến Tre, 1967"
def pil_text():
    im=Image.new("RGB",(W,H),(20,20,24)); d=ImageDraw.Draw(im); d.text((30,90),TXT,font=ImageFont.truetype(FONT,44),fill=(240,240,240)); return im
def sk_text():
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.Color(20,20,24))
    c.drawString(TXT,30,125,skia.Font(skia.Typeface.MakeFromFile(FONT),44),skia.Paint(Color=skia.Color(240,240,240),AntiAlias=True))
    return Image.fromarray(s.makeImageSnapshot().toarray()[...,:3])
def pil_grad():
    y=np.linspace(8,40,H)[:,None,None]; a=np.broadcast_to(y,(H,W,3)).astype(np.uint8); return Image.fromarray(a)
def sk_grad():
    s=skia.Surface(W,H); c=s.getCanvas()
    sh=skia.GradientShader.MakeLinear([(0,0),(0,H)],[skia.Color(8,8,8),skia.Color(40,40,40)])
    c.drawRect(skia.Rect(0,0,W,H),skia.Paint(Shader=sh)); return Image.fromarray(s.makeImageSnapshot().toarray()[...,:3])
def pil_glow():
    base=pil_text(); g=base.filter(ImageFilter.GaussianBlur(10)); return Image.blend(base,Image.eval(g,lambda v:min(255,v*2)),0.5)
def sk_glow():
    s=skia.Surface(W,H); c=s.getCanvas(); c.clear(skia.Color(20,20,24))
    f=skia.Font(skia.Typeface.MakeFromFile(FONT),44)
    c.drawString(TXT,30,125,f,skia.Paint(Color=skia.Color(240,240,240),AntiAlias=True,ImageFilter=skia.ImageFilters.Blur(10,10)))
    c.drawString(TXT,30,125,f,skia.Paint(Color=skia.Color(240,240,240),AntiAlias=True)); return Image.fromarray(s.makeImageSnapshot().toarray()[...,:3])
rows=[("text",pil_text,sk_text),("dark gradient",pil_grad,sk_grad),("glow",pil_glow,sk_glow)]
canvas=Image.new("RGB",(2*W,3*H))
for r,(n,p,s) in enumerate(rows):
    canvas.paste(p(),(0,r*H)); canvas.paste(s(),(W,r*H)); print(n,"pillow_ms",med(p),"skia_ms",med(s))
canvas.save(OUT)
# banding: distinct levels along the dark gradient column
for n,f in (("pillow",pil_grad),("skia",sk_grad)):
    col=np.asarray(f())[:,0,0]; print(n,"distinct_levels",len(set(col.tolist())),"of",H,"rows")
