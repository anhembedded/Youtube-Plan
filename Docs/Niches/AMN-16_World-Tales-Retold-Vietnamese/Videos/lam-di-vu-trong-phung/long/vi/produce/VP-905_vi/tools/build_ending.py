#!/usr/bin/env python3
"""Ending FINAL (aligned): original portrait set, full-bleed, no slide UI.
Portraits feather-blended over their own era backgrounds with parallax,
foreground bokeh/light, object inserts, grain/vignette/letterbox.
Music: original A-F-D-E motif synth, layers strip away in reverse.
"""
import subprocess, math, os, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))          # produce/VP-905_vi/tools
PROJ = os.path.dirname(HERE)                                # produce/VP-905_vi
CROPS = os.path.join(PROJ, "assets", "ending")
OUTDIR = os.path.join(PROJ, "build")
os.makedirs(OUTDIR, exist_ok=True)
# Drive asset names (ENDING.md section 2) -> local prototype names fallback
FILEMAP = {
    "portrait-present.jpg": "END-portrait-present.jpg",
    "portrait-red.jpg": "END-portrait-red.jpg",
    "portrait-bride.jpg": "END-portrait-bride.jpg",
    "portrait-modern.jpg": "END-portrait-modern.jpg",
    "portrait-school.jpg": "END-portrait-school.jpg",
    "estab-4.jpg": "END-bg-present.jpg", "estab-3.jpg": "END-bg-red.jpg",
    "estab-2.jpg": "END-bg-bride.jpg", "estab-1.jpg": "END-bg-modern.jpg",
    "estab-0.jpg": "END-bg-school.jpg",
    "insert-5.jpg": "END-insert-diary.jpg", "insert-3.jpg": "END-insert-ledger.jpg",
    "insert-2.jpg": "END-insert-ring.jpg", "insert-1.jpg": "END-insert-chair.jpg",
}
os.makedirs(os.path.join(OUTDIR, "stills"), exist_ok=True)
W = int(os.environ.get("ENDING_W", 854)); H = int(os.environ.get("ENDING_H", 480))
FPS = int(os.environ.get("ENDING_FPS", 24)); S = W / 854.0  # geometry scale
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"

def load(name):
    for cand in (FILEMAP.get(name, name), name):
        p = os.path.join(CROPS, cand)
        if os.path.exists(p):
            return Image.open(p).convert("RGB")
    raise FileNotFoundError(f"ending asset {name} not in {CROPS} (see ENDING.md)")

PORTRAITS = {k: load(f"portrait-{k}.jpg") for k in
             ["present", "red", "bride", "modern", "school"]}
INSERTS = [load(f"insert-{i}.jpg") for i in range(6)]
ESTABS = [load(f"estab-{i}.jpg") for i in range(6)]

def cover(img, w, h, fy=0.4, fx=0.5):
    iw, ih = img.size; s = max(w/iw, h/ih)
    nw, nh = int(iw*s+0.5), int(ih*s+0.5)
    im = img.resize((nw, nh), Image.LANCZOS)
    x = int((nw-w)*fx); y = int((nh-h)*fy)
    return im.crop((x, y, x+w, y+h))

# ---------- precomputed layers ----------
def bg_layer(img, tint, dark=0.62):
    im = cover(img, int(1180*S), int(660*S), fy=0.45).filter(ImageFilter.GaussianBlur(2.2))
    im = ImageEnhance.Brightness(im).enhance(dark)
    im = ImageEnhance.Color(im).enhance(1.08)
    ov = Image.new("RGB", im.size, tint)
    return Image.blend(im, ov, 0.16)

def feather_mask(w, h, lx=None, rx=None, ty=None, by=None):
    lx, rx, ty, by = [max(2, int(v*S)) for v in (lx or 90, rx or 70, ty or 60, by or 90)]
    ax = np.ones(w, dtype=np.float32)
    ax[:lx] = np.linspace(0, 1, lx)**1.5
    ax[-rx:] = np.linspace(1, 0, rx)**1.5
    ay = np.ones(h, dtype=np.float32)
    ay[:ty] = np.linspace(0, 1, ty)**1.5
    ay[-by:] = np.linspace(1, 0, by)**1.5
    m = np.outer(ay, ax)
    return Image.fromarray((m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6))

# Landmarks measured on the original crops (fractions of image):
# key: (eye_x, eye_y, head_top_y, chin_y). Owner: subject position/angle
# jumped between frames -> align all five to one eye line / chin / head size.
LANDMARKS = {
    "present": (0.545, 0.245, 0.055, 0.365),
    "red":     (0.495, 0.335, 0.075, 0.495),
    "bride":   (0.500, 0.335, 0.075, 0.490),
    "modern":  (0.525, 0.335, 0.085, 0.495),
    "school":  (0.555, 0.325, 0.055, 0.475),
}
TARGET_HEAD_H = 252.0 * S   # px, crown->chin, identical every stage
TARGET_EYE = (525.0 * S, 198.0 * S)  # face centre x, eye line y in 854x480

def portrait_layer(key, img):
    ex, ey, top, chin = LANDMARKS[key]
    scale = TARGET_HEAD_H / ((chin - top) * img.height)
    im = img.resize((round(img.width*scale), round(img.height*scale)), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(1.05)
    im = ImageEnhance.Sharpness(im).enhance(1.12)
    rgba = im.convert("RGBA")
    rgba.putalpha(feather_mask(im.width, im.height))
    eye_px = (ex * im.width, ey * im.height)
    return rgba, eye_px

STAGES = [
    # key, bg, tint, bg pan dir, fx kind, title, line (exact owner-approved text)
    ("present", ESTABS[4], (70, 84, 88), 1, "dust", "HIỆN TẠI", "Cuốn nhật ký còn ở đây."),
    ("red",     ESTABS[3], (96, 26, 22), -1, "lantern", "PHỐ ĐÈN ĐỎ", "Tên thật nằm trong sổ nợ."),
    ("bride",   ESTABS[2], (92, 52, 34), 1, "candle", "LẤY CHỒNG", "Đám cưới không chú rể."),
    ("modern",  ESTABS[1], (86, 54, 62), -1, "bokeh", "TÂN THỜI", "Người chịu nghe đã đến."),
    ("school",  ESTABS[0], (96, 88, 44), 1, "dapple", "ÁO TRẮNG", "Câu hỏi mẹ không trả lời."),
]
LAYERS = {}
for key, bg, tint, *_ in STAGES:
    LAYERS[key] = (bg_layer(bg, tint),) + portrait_layer(key, PORTRAITS[key])
INSERT_LAYERS = {i: cover(INSERTS[i], int(1180*S), int(660*S), fy=0.45) for i in range(6)}

# vignette + grain + bokeh foregrounds
def make_vignette():
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x-W/2)/(W*0.62))**2 + ((y-H/2)/(H*0.62))**2)
    a = np.clip((d-0.55)*0.85, 0, 0.62)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im.putalpha(Image.fromarray((a*255).astype(np.uint8)))
    return im
VIGNETTE = make_vignette()
rng = np.random.default_rng(42)
GRAINS = []
for _ in range(8):
    n = rng.normal(128, 26, (H, W)).clip(0, 255).astype(np.uint8)
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    rgb = Image.fromarray(np.dstack([n]*3))
    g.paste(rgb, (0, 0)); g.putalpha(Image.new("L", (W, H), 14))
    GRAINS.append(g)

def bokeh_layer(color, seed, n=16, rmin=14, rmax=54, alpha=52):
    r = np.random.default_rng(seed)
    im = Image.new("RGBA", (W+int(240*S), H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for _ in range(n):
        cx, cy = r.integers(0, W+int(240*S)), r.integers(0, H)
        rad = max(2, int(r.integers(rmin, rmax)*S))
        d.ellipse([cx-rad, cy-rad, cx+rad, cy+rad], fill=color+(int(alpha*r.uniform(0.4, 1)),))
    return im.filter(ImageFilter.GaussianBlur(13))
BOKEH = {
    "dust":    bokeh_layer((255, 238, 200), 1, 22, 3, 9, 66),
    "lantern": bokeh_layer((255, 92, 48), 2, 13, 22, 62, 58),
    "candle":  bokeh_layer((255, 196, 110), 3, 11, 16, 46, 54),
    "bokeh":   bokeh_layer((255, 176, 150), 4, 18, 14, 50, 50),
    "dapple":  bokeh_layer((255, 244, 190), 5, 15, 26, 76, 46),
}

def ease(k): return k*k*(3-2*k)

SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
def stage_text(frame, idx, local):
    """Owner-approved stage title + line, lower-left dark area, no plate."""
    _, _, _, _, _, title, line = STAGES[idx]
    a = min(1.0, max(0.0, (local-0.12)/0.16)) * min(1.0, max(0.0, (0.97-local)/0.10))
    if a <= 0: return frame
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    # soft scrim bottom-left so text reads on bright school frame too
    for i in range(int(150*S)):
        alpha = int(120 * a * (i/(150*S))**1.6)
        d.line([(0, H-int(150*S)+i), (int(470*S)-int(i*0.9), H-int(150*S)+i)], fill=(8, 6, 5, alpha))
    f1 = ImageFont.truetype(SANS_B, max(10, int(17*S))); f2 = ImageFont.truetype(SERIF_I, max(12, int(25*S)))
    d.rectangle([54*S, 300*S, 86*S, 302*S], fill=(196, 64, 48, int(235*a)))
    d.text((54*S, 310*S), title, font=f1, fill=(240, 232, 214, int(245*a)))
    d.text((54*S, 336*S), line, font=f2, fill=(244, 238, 226, int(245*a)))
    base = frame.convert("RGBA"); base.alpha_composite(ov)
    return base.convert("RGB")

def stage_frame(idx, local, t):
    key, _, _, pan, fx = STAGES[idx][:5]
    bg, port, eye_px = LAYERS[key]
    e = ease(local)
    # background: slow pan opposite portrait drift (parallax) + gentle scale feel via crop window
    bw = int(1180*S) - int(46*S*e) if idx % 2 == 0 else int(1134*S) + int(46*S*e)  # push-in / pull-back
    bh = int(bw * H / W)
    bx = int((1180*S-bw)/2 + pan*26*S*(e-0.5)*2)
    by = int((660*S-bh)*0.42)
    bx = max(0, min(int(1180*S)-bw, bx)); by = max(0, min(int(660*S)-bh, by))
    frame = bg.crop((bx, by, bx+bw, by+bh)).resize((W, H), Image.LANCZOS).convert("RGBA")
    # portrait micro push/pull anchored AT THE EYE POINT: eye line, chin,
    # crown and face centre stay locked across all five stages (owner fix
    # for subject jumping between frames). Only +-5px breathing drift.
    scale = 1.0 + (0.030*e if idx % 2 == 0 else -0.024*e)
    pw, ph = int(port.width*scale), int(port.height*scale)
    p = port.resize((pw, ph), Image.LANCZOS)
    drift = (e-0.5) * (10*S if idx % 2 == 0 else -10*S)
    px = int(TARGET_EYE[0] + drift - eye_px[0]*scale)
    pyy = int(TARGET_EYE[1] - eye_px[1]*scale)
    frame.alpha_composite(p, (px, pyy))
    # foreground bokeh drifting against camera
    bk = BOKEH[fx]
    off = int(-pan*70*S*e - 60*S + 14*S*math.sin(t*0.5+idx))
    frame.alpha_composite(bk.crop((max(0, -off), 0, max(0, -off)+W, H)), (0, 0))
    # light flicker / breathing
    if fx in ("lantern", "candle"):
        f = 1.0 + 0.028*math.sin(t*7.3+idx) + 0.02*math.sin(t*13.7)
        frame = ImageEnhance.Brightness(frame.convert("RGB")).enhance(f).convert("RGBA")
    elif fx == "dapple":
        f = 1.0 + 0.022*math.sin(t*1.7)
        frame = ImageEnhance.Brightness(frame.convert("RGB")).enhance(f).convert("RGBA")
    return stage_text(frame.convert("RGB"), idx, local)

def insert_frame(i, local, pan=1):
    img = INSERT_LAYERS[i]; e = ease(local)
    bw = int(1140*S) - int(60*S*e); bh = int(bw*H/W)
    bx = max(0, min(int(1180*S)-bw, int((1180*S-bw)/2 + pan*30*S*(e-0.5)*2)))
    by = int((660*S-bh)*0.45)
    fr = img.crop((bx, by, bx+bw, by+bh)).resize((W, H), Image.LANCZOS)
    fr = ImageEnhance.Brightness(fr).enhance(0.92)
    return fr

# timeline: (kind, arg, dur)  kind: stage/insert/black-text handled at end
SEQ = [
    ("stage", 0, 6.0), ("insert", 5, 1.5),    # present -> diary hand
    ("stage", 1, 6.0), ("insert", 3, 1.5),    # red -> ledger
    ("stage", 2, 6.0), ("insert", 2, 1.5),    # bride -> ring + wilted flower
    ("stage", 3, 6.0), ("insert", 1, 1.5),    # modern -> hand on chair
    ("stage", 4, 7.5),                        # school, held long
]
FADE_BLACK = 1.4
TEXT_DUR = 4.2
TOTAL = sum(d for _, _, d in SEQ) + FADE_BLACK + TEXT_DUR
TRANS = 0.55

def seg_frame(kind, arg, local, t):
    return stage_frame(arg, local, t) if kind == "stage" else insert_frame(arg, local, pan=1 if arg % 2 else -1)

def text_frame(local):
    im = Image.new("RGB", (W, H), (4, 4, 5)); d = ImageDraw.Draw(im)
    a1 = min(1.0, local/0.9)
    txt = "Đừng kết tội em khi chưa đọc hết."
    f = ImageFont.truetype(SERIF_I, max(14, int(31*S)))
    tw = d.textlength(txt, font=f)
    c = tuple(int(v*a1) for v in (238, 230, 214))
    d.text(((W-tw)/2, H//2-int(34*S)), txt, font=f, fill=c)
    a2 = max(0.0, min(1.0, (local-1.1)/0.9))
    if a2 > 0:
        t2 = "LÀM ĐĨ  ·  Vũ Trọng Phụng  ·  1936–1939"
        f2 = ImageFont.truetype(SANS, max(10, int(16*S)))
        tw2 = d.textlength(t2, font=f2)
        c2 = tuple(int(v*a2) for v in (168, 156, 138))
        d.text(((W-tw2)/2, H//2+int(26*S)), t2, font=f2, fill=c2)
    return im

def frame_at(t, fi):
    bounds = []; acc = 0.0
    for kind, arg, d in SEQ:
        bounds.append((acc, acc+d, kind, arg)); acc += d
    if t >= acc:  # fade to black then text
        lt = t - acc
        if lt < FADE_BLACK:
            last = seg_frame("stage", 4, 1.0, t)
            k = ease(lt/FADE_BLACK)
            frame = Image.blend(last, Image.new("RGB", (W, H), (4, 4, 5)), k)
        else:
            frame = text_frame(lt-FADE_BLACK)
    else:
        idx = max(i for i, (a, b, _, _) in enumerate(bounds) if t >= a)
        a, b, kind, arg = bounds[idx]
        frame = seg_frame(kind, arg, (t-a)/(b-a), t)
        if idx+1 < len(bounds) and t > b-TRANS:
            k = ease((t-(b-TRANS))/TRANS)
            _, _, nk, na = bounds[idx+1]
            nxt = seg_frame(nk, na, 0.0, t)
            frame = Image.blend(frame, nxt, k)
    # letterbox bars ease in over first 1.2s, out during fade-black
    bar = int(34*S)
    if t < 1.2: bar = int(34*S*ease(t/1.2))
    if t > acc: bar = int(34*S*(1-ease(min(1, (t-acc)/FADE_BLACK))))
    rgba = frame.convert("RGBA")
    rgba.alpha_composite(VIGNETTE)
    rgba.alpha_composite(GRAINS[fi % 8])
    frame = rgba.convert("RGB")
    if bar > 0:
        d = ImageDraw.Draw(frame)
        d.rectangle([0, 0, W, bar], fill=(0, 0, 0))
        d.rectangle([0, H-bar, W, H], fill=(0, 0, 0))
    return frame

# ---------- music ----------
SR = 44100
def nf(m): return 440*2**((m-69)/12)
def piano(m, dur=2.4, vel=0.34):
    t = np.arange(int(SR*dur))/SR; f = nf(m)
    y = sum((vel/k**1.6)*np.sin(2*np.pi*f*k*t)*np.exp(-t*(2.0+0.9*k)) for k in range(1, 6))
    return y*(1-np.exp(-t*180))
def cello(m, dur=4.0, vel=0.26):
    t = np.arange(int(SR*dur))/SR; f = nf(m)
    ph = 2*np.pi*f*np.cumsum(1+0.004*np.sin(2*np.pi*5.2*t))/SR
    y = sum((vel/k)*np.sin(k*ph) for k in range(1, 7))
    return y*np.minimum(1, t/0.35)*np.minimum(1, (dur-t)/0.7)
def reed(m, dur=2.8, vel=0.13):  # distant jazz reed-ish
    t = np.arange(int(SR*dur))/SR; f = nf(m)
    ph = 2*np.pi*f*np.cumsum(1+0.006*np.sin(2*np.pi*4.6*t))/SR
    y = sum((vel/k**1.3)*np.sin(k*ph) for k in (1, 2, 3, 5))
    return y*np.minimum(1, t/0.22)*np.minimum(1, (dur-t)/0.8)
def pad(chord, dur=6.0, vel=0.07):
    t = np.arange(int(SR*dur))/SR; y = np.zeros_like(t)
    for m in chord:
        f = nf(m)
        y += vel*np.sin(2*np.pi*f*t) + vel*0.35*np.sin(2*np.pi*f*2*t+0.7)
    return y*np.minimum(1, t/1.0)*np.minimum(1, (dur-t)/1.4)
def bell(m=86, dur=4.0, vel=0.13):
    t = np.arange(int(SR*dur))/SR; f = nf(m)
    return sum(vel*a*np.sin(2*np.pi*f*r*t)*np.exp(-t*d)
               for r, a, d in [(1, 1, 1.3), (2.76, .5, 2.3), (5.4, .2, 3.8)])
def brush(dur=0.16, vel=0.05, seed=1):
    rng = np.random.default_rng(seed); n = int(SR*dur)
    y = np.convolve(rng.normal(0, 1, n), np.ones(90)/90, mode='same')
    return y*np.sin(np.pi*np.arange(n)/n)**1.5*vel*7
def place(buf, sig, at, pan=0.0):
    i = int(at*SR); n = min(len(sig), len(buf)-i)
    if n <= 0: return
    l = math.sqrt((1-pan)/2)*1.414; r = math.sqrt((1+pan)/2)*1.414
    buf[i:i+n, 0] += sig[:n]*l; buf[i:i+n, 1] += sig[:n]*r

MOTIF = [69, 65, 62, 64]  # A F D E, unresolved
CHORDS = [[50, 57, 62, 65], [46, 53, 58, 62], [43, 50, 55, 58], [45, 52, 57, 61], [50, 57, 62, 65]]
STARTS = [0.0, 7.5, 15.0, 22.5, 30.0]  # stage starts in SEQ

def music(dur):
    buf = np.zeros((int(SR*dur), 2))
    for si, s in enumerate(STARTS):
        lvl = 1 - si*0.16
        place(buf, pad(CHORDS[si], 7.4, 0.075*lvl), s)
        if si <= 2: place(buf, cello([38, 41, 43][si], 6.4, 0.24), s+0.1)
        if si == 1:  # red: distant reed + brush pulse, restless
            for j, m in enumerate(MOTIF):
                place(buf, reed(m, 2.6, 0.11), s+0.4+j*1.35, pan=0.35)
            for k in range(12):
                place(buf, brush(seed=20+k), s+0.3+k*0.55, pan=-0.3)
        if si == 3:  # modern: faster pulse
            for k in range(14):
                place(buf, piano(57, 0.7, 0.10), s+0.3+k*0.46, pan=-0.2)
        gap = [1.15, 1.3, 1.2, 0.95, 1.35][si]
        for j, m in enumerate(MOTIF):
            place(buf, piano(m+12, 2.6, 0.30*lvl+0.06), s+0.35+j*gap, pan=-0.28+0.17*j)
    # school resolution-that-isn't: piano + bell, unresolved E hangs, then silence
    place(buf, bell(86, 5.0, 0.12), 31.2, pan=0.3)
    place(buf, piano(76, 5.5, 0.27), 35.6)
    place(buf, cello(40, 4.6, 0.19), 35.6)   # E over Dm colour: unresolved
    place(buf, bell(81, 4.5, 0.07), 36.4, pan=-0.3)
    buf = np.tanh(buf*1.12)
    peak = np.max(np.abs(buf)); buf *= (10**(-1.5/20))/peak * 0.72  # ~-14.5 LUFS
    # hard musical stop: fade everything out by 38.6s -> silence before text
    cut = int(SR*37.2); end = int(SR*38.6)
    buf[cut:end] *= np.linspace(1, 0, end-cut)[:, None]
    buf[end:] = 0
    return buf

def write_wav(path, buf):
    pcm = (np.clip(buf, -1, 1)*32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())

def main():
    wav = os.path.join(OUTDIR, "music-ending.wav")
    write_wav(wav, music(TOTAL))
    out = os.path.join(OUTDIR, "ending-final.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-preset", "medium",
           "-c:a", "aac", "-b:a", "160k", "-t", f"{TOTAL:.3f}", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(TOTAL*FPS)
    for fi in range(n):
        proc.stdin.write(np.asarray(frame_at(fi/FPS, fi)).tobytes())
    proc.stdin.close(); proc.wait()
    print(out, "dur", round(TOTAL, 2), "rc", proc.returncode)
    # 5-frame sheet from rendered video
    times = [3.0, 10.5, 18.0, 25.5, 34.0]
    sheet = Image.new("RGB", (5*340, 232), (12, 12, 12))
    for i, tt in enumerate(times):
        p = os.path.join(OUTDIR, "stills", f"qc-{tt}.jpg")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(tt), "-i", out,
                        "-frames:v", "1", "-q:v", "3", p], check=True)
        im = Image.open(p).resize((332, 187))
        sheet.paste(im, (4+i*340, 4))
        d = ImageDraw.Draw(sheet)
        d.text((8+i*340, 198), f"t={tt}s", fill=(240, 232, 214))
    sheet.save(os.path.join(OUTDIR, "stills", "frames-5-stages.jpg"), quality=92)
    # transition QC frames
    for tt in [6.7, 14.2, 21.7, 29.2, 38.2, 41.0]:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(tt), "-i", out,
                        "-frames:v", "1", "-q:v", "3",
                        os.path.join(OUTDIR, "stills", f"qc-{tt}.jpg")], check=True)
    print("stills done")

if __name__ == "__main__":
    main()
