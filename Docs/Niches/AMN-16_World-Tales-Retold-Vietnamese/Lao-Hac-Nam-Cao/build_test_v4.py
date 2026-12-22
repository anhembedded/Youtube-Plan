#!/usr/bin/env python3
"""Test v2 30s Lao Hac: meme hai cuc diem -> bi. Ngang 1280x720 + doc 720x1280.
Giong: pipeline build_mau_giong.py (/opt/hatch/bin/tts vi, vai co dinh,
*nhan* -> CAPS vao TTS, ... ngat, speed/pitch rieng, adeclick/fade,
chuan hoa tung dong -18 LUFS, ghep + loudnorm 2-pass -14 LUFS).
Hinh: neo co san, crop 1 nhan vat (khong lo bang neo nhieu goc),
nen blur cung anh, zoom cham 1 chieu, dong bi giam bao hoa.
Phu de ASS vung TREN duoi header, mau theo nguoi noi, karaoke theo tu,
nen toi. Duration that tung dong khoa hinh/phu de.
"""
import subprocess, pathlib, json, re
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter, ImageEnhance, ImageDraw, ImageFont

ROOT = pathlib.Path.home() / "workspace/your_files/Lao-Hac"
NEO = ROOT / "neo"
RAW = ROOT / "raw-giong-v4"; RAW.mkdir(parents=True, exist_ok=True)
WORK = ROOT / ".test-v4"; WORK.mkdir(exist_ok=True)

VOICE = {"nguoi-dan": "avocado_v2:vd2_smoky_teacup",
         "lao-hac":   "avocado_v2:magnus"}
# (role, tag, speed, pitch, gain, text dung nguyen van; *...* = nhan vao TTS)
LINES = [
    ("nguoi-dan", "meme-genz-v4", 140, 1.12, 5,
     "Check var luôn nè: nhà lão Hạc có hai thành viên, một ông lão nghèo rớt mồng tơi, một *CẬU bốn chân* ăn chia suất, ngủ đúng chỗ, *vibe chủ tịch không cần họp*!"),
    ("lao-hac", "am-ap-v4", 138, 0.92, 5,
     "Cậu Vàng ăn đi, đầu cá này của cậu. Tôi cơm chan nước mắm, vậy là *sang rồi*!"),
    ("nguoi-dan", "meme-genz-v4b", 142, 1.14, 5,
     "Cậu góp *không đồng tiền nhà* mà flex *một trăm phần trăm độ đáng yêu*. Lão nhịn, cậu no, tình thương này *kế toán xem xong muốn xin nghỉ việc*!"),
    ("nguoi-dan", "tram-xuong-v4", 136, 0.98, 5,
     "Rồi lão phải đưa chính vị cậu ấy đi... và khóc như vừa *mất một đứa con*."),
    ("lao-hac", "nghen-v4", 128, 0.86, 6,
     "Ông giáo ơi... cậu Vàng *tin tôi lắm*. Tôi dắt nó đi, nó còn vẫy đuôi, *tưởng được đi chơi*..."),
]
BADGES = ["VIBE CHỦ TỊCH", "SUẤT CỦA CẬU VÀNG", "0 ĐỒNG • 100% ĐÁNG YÊU", None, None]
GAPS = [0.30, 0.30, 0.30, 0.30, 0.60]  # lang sau moi dong (dong cuoi = duoi)
# anh theo dong: (file, crop ngang, crop doc) - crop 1 nhan vat/vung neo
# 03-ong-giao khong dung: mat cuoi khong hop doan nghen cuoi; dung can mat Lao Hac.
IMAGES = [
    ("07-nha-tranh.jpg", (0, 150, 1274, 1100)),
    ("01-lao-hac.jpg",   (60, 10, 760, 1430)),
    ("02-cau-vang.jpg",  (40, 400, 715, 1320)),
    ("06-vuon-san.jpg",  (0, 220, 1274, 1280)),
    ("01-lao-hac.jpg",   (1520, 0, 2560, 1080)),
]
# face crop doc rieng cho dong 3 (mat cau Vang lon, khong lo panel trung)
IMAGES_DOC = [
    ("07-nha-tranh.jpg", (60, 150, 1214, 1250)),
    ("01-lao-hac.jpg",   (60, 10, 760, 1430)),
    ("02-cau-vang.jpg",  (660, 150, 1274, 1080)),
    ("06-vuon-san.jpg",  (60, 220, 1214, 1280)),
    ("01-lao-hac.jpg",   (1520, 0, 2560, 1200)),
]
SAD = {3, 4}  # chi so dong giam bao hoa (bi)

def run(c, **k): subprocess.run(c, check=True, **k)
def dur_of(p):
    return float(subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(p)]))
def plain(t): return t.replace("*", "")
def tts_text(t):
    t = re.sub(r"\*([^*]+)\*", lambda m: m.group(1).upper(), t)
    return re.sub(r"\s+", " ", t).strip()

# ---------------- giong ----------------
def build_one(job):
    i, (role, tag, speed, pitch, gain, text) = job
    mp3 = RAW / f"{i+1:02d}-{role}-{tag}-s{speed}.mp3"
    wav = RAW / f"{i+1:02d}-{role}-{tag}-s{speed}.wav"
    tts = tts_text(text)
    if not (mp3.exists() and mp3.stat().st_size > 3000):
        for _ in range(3):
            r = subprocess.run(["/opt/hatch/bin/tts", "speak", "--language", "vi",
                                "--voice", VOICE[role], "--speed", str(speed),
                                "--output", str(mp3), "--text-stdin"],
                               input=tts, text=True, capture_output=True, timeout=180)
            if r.returncode == 0 and mp3.exists() and mp3.stat().st_size > 3000:
                break
        else:
            raise RuntimeError(f"line{i+1} TTS fail: {(r.stderr or r.stdout)[-300:]}")
    trim = ("silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.03,"
            "areverse,silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05,areverse,")
    filt = (f"aresample=48000,{trim}adeclick,afade=t=in:st=0:d=0.035,"
            f"rubberband=pitch={pitch},"
            f"acompressor=threshold=-16dB:ratio=4:attack=3:release=90,volume={gain}dB,adeclick")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-af", filt,
         "-ar", "48000", "-ac", "1", str(wav)])
    for _ in range(2):
        meas = subprocess.run(["ffmpeg", "-i", str(wav), "-af",
                               "loudnorm=I=-18:TP=-6:LRA=11:print_format=json",
                               "-f", "null", "-"], capture_output=True, text=True).stderr
        mj = json.loads(meas[meas.rindex("{"):meas.rindex("}") + 1])
        ii = float(mj["input_i"])
        if ii == float("-inf") or ii < -60: break
        tmp = RAW / f"{i+1:02d}-norm.wav"
        run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
             f"volume={-18-ii:.2f}dB,alimiter=limit=0.5:attack=5:release=50:level=false,adeclick,aresample=48000",
             "-ar", "48000", "-ac", "1", str(tmp)])
        tmp.replace(wav)
    tmp = RAW / f"{i+1:02d}-fo.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", str(wav), "-af",
         "areverse,afade=t=in:st=0:d=0.03,areverse,adeclick",
         "-ar", "48000", "-ac", "1", str(tmp)])
    tmp.replace(wav)
    return dict(idx=i+1, role=role, tag=tag, voice=VOICE[role], speed=speed,
                pitch=pitch, gain_db=gain, text=plain(text), tts_text=tts,
                dur_s=round(dur_of(wav), 3), file=wav.name)

with ThreadPoolExecutor(max_workers=5) as ex:
    metas = list(ex.map(build_one, enumerate(LINES)))

# --- v4: chuan hoa nhip deu ~18.5 ky tu/giay moi dong (bi cham hon nhe 17.5) ---
for m in metas:
    target_cps = 17.5 if m["idx"]>=4 else 18.5
    target = len(m["text"]) / target_cps
    factor = m["dur_s"] / target  # >1 = tang toc
    factor = max(0.80, min(1.25, factor))
    if abs(factor-1) > 0.02:
        src = RAW / m["file"]; tmp = RAW / f"{m['idx']:02d}-tempo.wav"
        run(["ffmpeg","-y","-v","error","-i",str(src),"-af",f"rubberband=tempo={factor:.4f},adeclick,aresample=48000","-ar","48000","-ac","1",str(tmp)])
        tmp.replace(src)
        m["dur_s"] = round(dur_of(src),3)
    m["tempo_factor"] = round(factor,3)
    m["chars_per_sec"] = round(len(m["text"])/m["dur_s"],2)

starts, t = [], 0.0
for m, g in zip(metas, GAPS):
    starts.append(round(t, 3)); m["start_s"] = round(t, 3); m["gap_after_s"] = g
    t += m["dur_s"] + g
TOTAL = round(t, 3)
for m in metas: print(m["idx"], m["role"], m["tag"], m["dur_s"], "s @", m["start_s"])
print("TOTAL", TOTAL, "s")

# ghep tieng + loudnorm 2-pass -14 LUFS
lst = WORK / "audio.txt"
with open(lst, "w") as f:
    for i, m in enumerate(metas):
        f.write(f"file '{RAW/m['file']}'\n")
        sil = WORK / f"sil{i}.wav"
        run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i",
             "anullsrc=r=48000:cl=mono", "-t", str(GAPS[i]), str(sil)])
        f.write(f"file '{sil}'\n")
joined = WORK / "joined.wav"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
     "-i", str(lst), "-ar", "48000", "-ac", "1", str(joined)])

def loudnorm_measure(path):
    r = subprocess.run(["ffmpeg", "-i", str(path), "-af",
                        "loudnorm=I=-14:TP=-1:LRA=11:print_format=json",
                        "-f", "null", "-"], capture_output=True, text=True)
    m = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr, re.S)
    return json.loads(m.group(0))

meas = loudnorm_measure(joined)
audio = WORK / "audio-14lufs.wav"
filt = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={meas['input_i']}:measured_TP={meas['input_tp']}:"
        f"measured_LRA={meas['input_lra']}:measured_thresh={meas['input_thresh']}:"
        f"offset={meas['target_offset']}:linear=true")
run(["ffmpeg", "-y", "-v", "error", "-i", str(joined), "-af", filt,
     "-ar", "48000", "-ac", "2", str(audio)])

# ---------------- phu de ASS (vung tren, karaoke) ----------------
def ass_time(s):
    h = int(s // 3600); m = int(s % 3600 // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def chunks(text, maxlen):
    words, out, cur = text.split(), [], ""
    for w in words:
        if cur and len(cur) + 1 + len(w) > maxlen:
            out.append(cur); cur = w
        else:
            cur = f"{cur} {w}".strip()
        if cur.endswith((".", ":", "!", "?", "...")) and len(cur) > maxlen * 0.55:
            out.append(cur); cur = ""
    if cur: out.append(cur)
    return out

def make_ass(path, W, H, fontsize, maxlen, margin_v, header_size):
    # mau nguoi noi (ASS BGR): nguoi-dan vang, lao-hac xanh nhat; chua hat = trang
    color = {"nguoi-dan": "&H004FD5FF", "lao-hac": "&H00FFDB7F"}
    lines = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}",
        "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    ]
    for role in ("nguoi-dan", "lao-hac"):
        lines.append(
            f"Style: {role},Noto Sans,{fontsize},{color[role]},&H00FFFFFF,"
            f"&H00000000,&HA0000000,-1,0,0,0,100,100,0,0,3,10,0,8,{36 if W>H else 30},{36 if W>H else 118},{margin_v},1")
    lines.append(
        f"Style: header,Noto Sans,{header_size},&H00FFFFFF,&H00FFFFFF,"
        f"&H00000000,&HA0000000,-1,0,0,0,100,100,2,0,3,8,0,7,28,28,22,1")
    lines += ["", "[Events]",
              "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
              f"Dialogue: 0,{ass_time(0)},{ass_time(TOTAL)},header,,0,0,0,,LÃO HẠC"]
    for m in metas:
        ch = chunks(m["text"], maxlen)
        weights = [len(c) + 2 for c in ch]
        t0 = m["start_s"]
        for c, w in zip(ch, weights):
            dur = m["dur_s"] * w / sum(weights)
            words = c.split()
            ww = [len(x) + 1 for x in words]
            kara = "".join(
                f"{{\\k{max(1, round(dur * 100 * x / sum(ww)))}}}{word} "
                for word, x in zip(words, ww)).strip()
            lines.append(
                f"Dialogue: 1,{ass_time(t0)},{ass_time(t0 + dur)},{m['role']},,0,0,0,,{kara}")
            t0 += dur
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---- BO CUC CHUAN v3 (toa do 1x) ----
# NGANG 1280x720: header 0-52 | phu de 60-164 (toi da 2 dong) | anh 176-680 | day 680-720 trong (thanh tien trinh YT)
# DOC   720x1280: header 24-84 | phu de 92-252 | anh 264-1008, x<=612 (ne rail phai TikTok) | day 1020-1280 trong (caption/UI)
LAYOUT = {
 "ngang": dict(card=(40,176,1240,680), badge_xy="br"),
 "doc":   dict(card=(36,264,612,1008), badge_xy="bl"),
}
def font(sz):
    for f in ("/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        try: return ImageFont.truetype(f, sz)
        except Exception: pass
    return ImageFont.load_default()

# ---------------- hinh: canvas 2x, nen blur + crop neo ----------------
def cover(img, W, H):
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (img.width - W) // 2; y = (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))

def make_canvas(i, orient, W, H):
    # W,H = 2x kich thuoc dich; moi toa do zone nhan 2
    name, crop = (IMAGES if orient=="ngang" else IMAGES_DOC)[i]
    src = Image.open(NEO / name).convert("RGB")
    fg = src.crop(crop)
    bg = cover(src, W, H).filter(ImageFilter.GaussianBlur(46))
    bg = ImageEnhance.Brightness(bg).enhance(0.62)
    d = ImageDraw.Draw(bg, "RGBA")
    # band header+phu de: toi rieng, anh khong bao gio lot vao
    band_h = (168 if orient=="ngang" else 256) * 2
    d.rectangle([0,0,W,band_h], fill=(12,10,8,205))
    d.line([0,band_h,W,band_h], fill=(255,213,79,255), width=4)
    cx0,cy0,cx1,cy1 = [v*2 for v in LAYOUT[orient]["card"]]
    cw,ch = cx1-cx0, cy1-cy0
    # contain: toan bo chu the trong card, khong cover-cat mat/dau;
    # phan thua trong card la nen blur cung tranh, toi hon
    card = cover(fg, cw, ch).filter(ImageFilter.GaussianBlur(30))
    card = ImageEnhance.Brightness(card).enhance(0.55)
    sc = min(cw/fg.width, ch/fg.height)
    fit = fg.resize((round(fg.width*sc), round(fg.height*sc)), Image.LANCZOS)
    if i in SAD:
        fit = ImageEnhance.Color(fit).enhance(0.72)
        fit = ImageEnhance.Brightness(fit).enhance(0.97)
    card.paste(fit, ((cw-fit.width)//2, (ch-fit.height)//2))
    # bo goc card
    mask = Image.new("L",(cw,ch),0)
    ImageDraw.Draw(mask).rounded_rectangle([0,0,cw,ch], radius=36, fill=255)
    bg.paste(card,(cx0,cy0),mask)
    d.rounded_rectangle([cx0,cy0,cx1,cy1], radius=36, outline=(255,255,255,90), width=3)
    # inset badge meme: pill goc duoi card, khong che mat (mat o nua tren card)
    badge = BADGES[i]
    if badge:
        f = font(34 if orient=="ngang" else 30)
        tw = d.textlength(badge, font=f)
        bw, bh = tw+56, 64
        if LAYOUT[orient]["badge_xy"]=="br":
            bx1, by1 = cx1-28, cy1-28; bx0, by0 = bx1-bw, by1-bh
        else:
            bx0, by1 = cx0+28, cy1-28; bx1, by0 = bx0+bw, by1-bh
        d.rounded_rectangle([bx0,by0,bx1,by1], radius=32, fill=(20,14,6,225),
                            outline=(255,213,79,255), width=4)
        d.text(((bx0+bx1)/2,(by0+by1)/2), badge, font=f, fill=(255,213,79,255), anchor="mm")
    out = WORK / f"canvas-{orient}-{i+1}.jpg"
    bg.save(out, quality=92)
    return out

def render(orient, W, H, out_name):
    ass = WORK / f"sub-{orient}.ass"
    if orient == "ngang":
        make_ass(ass, W, H, fontsize=38, maxlen=42, margin_v=62, header_size=24)
    else:
        make_ass(ass, W, H, fontsize=40, maxlen=27, margin_v=100, header_size=28)
    seg_durs = [m["dur_s"] + g for m, g in zip(metas, GAPS)]
    xfade = 0.30
    seg_durs[-1] += xfade * (len(seg_durs) - 1)  # bu phan chong xfade
    inputs, filters = [], []
    for i, d in enumerate(seg_durs):
        canvas = make_canvas(i, orient, W * 2, H * 2)
        inputs += ["-loop", "1", "-framerate", "30", "-t", f"{d:.3f}",
                   "-i", str(canvas)]
        frames = max(1, round(d * 30))
        zoom = 0.022 if i in SAD else 0.032
        filters.append(
            f"[{i}:v]zoompan=z='1+{zoom}*on/{frames}':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps=30,"
            f"trim=end_frame={frames},fps=30,setpts=N/(30*TB),settb=AVTB,"
            f"format=yuv420p[v{i}]")
    # xfade chain
    prev, offset = "v0", seg_durs[0] - xfade
    for i in range(1, len(seg_durs)):
        label = f"x{i}" if i < len(seg_durs) - 1 else "vout"
        filters.append(
            f"[{prev}][v{i}]xfade=transition=fade:duration={xfade}:offset={offset:.3f}[{label}]")
        offset += seg_durs[i] - xfade
        prev = label
    filters.append(f"[vout]subtitles='{ass}'[vsub]")
    out = ROOT / out_name
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-i", str(audio),
         "-filter_complex", ";".join(filters),
         "-map", "[vsub]", "-map", f"{len(seg_durs)}:a",
         "-t", f"{TOTAL:.3f}", "-r", "30",
         "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-color_range", "tv", "-color_primaries", "bt709",
         "-color_trc", "bt709", "-colorspace", "bt709",
         "-crf", "18", "-preset", "medium",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000",
         "-movflags", "+faststart", str(out)])
    return out

outs = [render("ngang", 1280, 720, "test-v4-30s-ngang.mp4"),
        render("doc", 720, 1280, "test-v4-30s-doc.mp4")]

meta = dict(duration_s=TOTAL, lines=metas,
            files=[str(o) for o in outs],
            note="Chua QC nghe bang tai nguoi. 03-ong-giao khong dung (mat cuoi, khong hop doan nghen); dong cuoi can mat Lao Hac tu 01-lao-hac.")
(ROOT / "test-v4-meta.json").write_text(
    json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
for o in outs:
    print(o, o.stat().st_size, "bytes", round(dur_of(o), 2), "s")
