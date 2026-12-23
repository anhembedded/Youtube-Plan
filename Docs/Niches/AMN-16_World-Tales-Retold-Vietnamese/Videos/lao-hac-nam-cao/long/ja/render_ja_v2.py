#!/usr/bin/env python3
"""Lao Hac JA v2 - ban dia hoa khac ban VI, bam rule/skill, chua dang.
Khac VI: script/meme JP rieng, 5 giong JP, timing/tempo rieng, lat 1/3 canh,
crop/zoom dao chieu, inset goc doi (ngang duoi-trai), badge chu Nhat,
show 6 meme tinh thu tu khac + caption Nhat (khong clip chu Viet chay),
header/palette/karaoke Nhat, credits 2 cot cuoi, thumbnail/tieu de rieng.
Ngang 1920x1080 full-frame inset 660 vien vang; doc 1080x1920 full man hinh
ne UI TikTok inset 560 trai day 1480. Phu de vung tren mau theo nguoi noi.
FFmpeg (chua vidkit), H.264 High/yuv420p, 30fps.
"""
import json, subprocess, sys, re, textwrap
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path.home() / "workspace/your_files/Lao-Hac"
JA = ROOT / "ban-nhat"
WORK = Path("/tmp/lh-ja-v2"); WORK.mkdir(parents=True, exist_ok=True)
TEMPO = 1.20
CREDITS_DUR = 6.0
timing_raw = json.loads((JA / "timing-ja.json").read_text(encoding="utf-8"))
TL = json.loads((ROOT / "video-15-phut/timeline.json").read_text(encoding="utf-8"))
timing = []
for r in timing_raw:
    r = dict(r); r["start"] /= TEMPO; r["end"] /= TEMPO; r["dur"] /= TEMPO; timing.append(r)
VOICE_END = timing[-1]["end"]
TOTAL = VOICE_END + CREDITS_DUR
by_scene = {}
for r in timing: by_scene.setdefault(str(r["scene"]), []).append(r)
asset = {b["scene"]: b for b in TL["blocks"] if isinstance(b.get("scene"), int)}

def ts(s): return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
def run(cmd, **kw): subprocess.run(cmd, check=True, **kw)

# ---------- JP badges + credits (PIL) ----------
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def badge_png(name, text):
    p = WORK / name
    if p.exists(): return p
    f = ImageFont.truetype(FONT, 54)
    tmp = Image.new("RGBA", (10, 10)); d = ImageDraw.Draw(tmp)
    box = d.textbbox((0, 0), text, font=f); w, h = box[2]-box[0]+56, box[3]-box[1]+36
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([3, 3, w-4, h-4], radius=34, fill=(20, 16, 10, 225), outline=(255, 213, 79, 255), width=5)
    d.text(((w-(box[2]-box[0]))/2-box[0], (h-(box[3]-box[1]))/2-box[1]), text, font=f, fill=(255, 240, 200, 255))
    img.save(p); return p

BADGES = {
    "BADGE01": badge_png("badge-ja-01.png", "ヴァン様、若様！"),
    "BADGE02": badge_png("badge-ja-02.png", "ヴァン様の分"),
    "BADGE03": badge_png("badge-ja-03.png", "0円でも愛情満点"),
    "BADGE04": badge_png("badge-ja-04.png", "家族の一員"),
}
def credits_png(orient):
    W, H = (1920, 1080) if orient == "ngang" else (1080, 1920)
    p = WORK / f"credits-ja-{orient}.png"
    img = Image.new("RGB", (W, H), (24, 18, 12)); d = ImageDraw.Draw(img)
    ft = ImageFont.truetype(FONT, 64 if orient == "ngang" else 56)
    fb = ImageFont.truetype(FONT, 40 if orient == "ngang" else 38)
    d.text((W//2, H*0.16), "ラオ・ハック", font=ft, fill=(255, 213, 79), anchor="mm")
    d.text((W//2, H*0.16+90), "原作：ナム・カオ（1943）", font=fb, fill=(240, 230, 210), anchor="mm")
    left = ["語り・先生", "ラオ・ハック", "先生の妻", "ビン・トゥー", "近所の人"]
    right = ["AI日本語音声", "AI日本語音声", "AI日本語音声", "AI日本語音声", "AI日本語音声"]
    y = H*0.38
    for a, b in zip(left, right):
        d.text((W*0.30, y), a, font=fb, fill=(240, 230, 210), anchor="mm")
        d.text((W*0.70, y), b, font=fb, fill=(200, 220, 255), anchor="mm"); y += 84
    d.text((W//2, y+50), "イラストと音声はAIで生成しています", font=fb, fill=(255, 240, 200), anchor="mm")
    d.text((W//2, y+140), "世界の童話", font=fb, fill=(255, 213, 79), anchor="mm")
    img.save(p); return p

# ---------- blocks ----------
MEME_ORDER = [2, 1, 4, 3, 6, 5]
MEME_CAPS = ["レッドカーペットの若様", "竹のDJブース", "ミラーボールでダンス",
             "サングラスは額の上", "スーパースターのお辞儀", "おうちでごはん"]
def blocks(orient):
    bs = []
    def add(id_, img, start, end, scene=None, overlays=()):
        bs.append(dict(id=id_, img=img, start=start, end=end, scene=scene, overlays=list(overlays)))
    def overlays_for(scene):
        # inset/badge dung dong thoai: vo_code VI -> dong JA (intro chen sau SC01 nen +1)
        out = []
        for ov in asset[scene].get("overlays", []):
            vo = int(ov["vo_code"].split("-")[1])
            ja_idx = vo if vo == 1 else vo  # timing idx: 0=SC01,1=intro,2=VO002 -> idx=vo
            r = timing[ja_idx]
            if ov["kind"] == "badge" and scene >= 45: continue
            out.append(dict(kind=ov["kind"], code=ov["code"], file=ov["file"],
                            start=r["start"]+0.15, end=r["end"]-0.1))
        return out
    add("SC01", ROOT/"canh-ngang-64/SC01-hai-suat-com-hook-2560x1440.jpg" if orient=="ngang"
        else ROOT/"canh-doc-64/canh-01-doc-1080x1920.jpg",
        by_scene["1"][0]["start"], by_scene["1"][-1]["end"], 1, overlays_for(1))
    add("INTRO", ROOT/"gioi-thieu-nam-cao/minh-hoa-nha-van-1940-lao-hac.jpg",
        by_scene["intro"][0]["start"], by_scene["intro"][-1]["end"])
    for sc in range(2, 65):
        rows = by_scene[str(sc)]
        img = (ROOT/"video-15-phut"/(asset[sc]["asset_ngang"] if orient=="ngang" else asset[sc]["asset_doc"])).resolve()
        add(f"SC{sc:02d}", img, rows[0]["start"], rows[-1]["end"], sc, overlays_for(sc))
        if sc == 27:
            sr = by_scene["27-show-meme"][0]; d = (sr["end"]-sr["start"])/6
            for k, m in enumerate(MEME_ORDER):
                add(f"SHOW{k+1}", ROOT/f"meme-cau-vang-moi/0{m}-cau-vang-quay-bar.jpg",
                    sr["start"]+k*d, sr["start"]+(k+1)*d)
    add("CREDITS", credits_png(orient), VOICE_END, TOTAL)
    return bs

# ---------- ASS: header + karaoke vung tren, mau theo nguoi noi, khong cat chu ----------
COLORS = {"Ông giáo (dẫn)": "&H00E5FF", "Ông giáo": "&H00E5FF", "Ông giáo (dẫn, trên nhạc)": "&H00E5FF",
          "Ông giáo (dẫn, rất nhẹ)": "&H00E5FF", "Lão Hạc": "&H7CFC00",
          "Vợ ông giáo": "&HFF8FE3", "Binh Tư": "&H8FB4FF", "Hàng xóm": "&HFFFFFF"}
def split_cues(text, maxlen):
    parts = re.split(r"(?<=[。！？…])", text)
    cues, cur = [], ""
    for p in parts:
        if not p: continue
        if len(cur)+len(p) <= maxlen*2: cur += p
        else:
            if cur: cues.append(cur)
            while len(p) > maxlen*2:
                cues.append(p[:maxlen*2]); p = p[maxlen*2:]
            cur = p
    if cur: cues.append(cur)
    return cues or [text]
def make_ass(orient):
    if orient == "ngang":
        W, H, wrap, size, mv, mr = 1920, 1080, 26, 54, 96, 70
        hdr_mv, hdr_size = 34, 36
    else:
        W, H, wrap, size, mv, mr = 1080, 1920, 17, 56, 250, 215
        hdr_mv, hdr_size = 176, 40
    ev = []
    show = by_scene["27-show-meme"][0]
    ev.append(f"Dialogue: 2,{ts(0)},{ts(show['start'])},Header,,0,0,0,,世界の童話　|　ラオ・ハック")
    ev.append(f"Dialogue: 2,{ts(show['end'])},{ts(TOTAL)},Header,,0,0,0,,世界の童話　|　ラオ・ハック")
    for r in timing:
        cues = split_cues(r["text_ja"], wrap)
        total_chars = sum(len(c) for c in cues) or 1
        t = r["start"]
        for c in cues:
            d = r["dur"]*len(c)/total_chars
            wrapped = "\\N".join(textwrap.wrap(c, wrap, break_long_words=True, break_on_hyphens=False))
            col = COLORS.get(r["speaker_vi"], "&HFFFFFF")
            ev.append(f"Dialogue: 1,{ts(t)},{ts(t+d)},Sub,,0,0,0,,{{\\c{col}\\kf{int(d*100)}}}{wrapped}")
            t += d
    # caption show Nhat (duoi, khong de phu de tren)
    d = (show["end"]-show["start"])/6
    for k, cap in enumerate(MEME_CAPS):
        ev.append(f"Dialogue: 3,{ts(show['start']+k*d)},{ts(show['start']+(k+1)*d)},ShowCap,,0,0,0,,{cap}")
    ass = JA / f"phu-de-Nhat-v2-{orient}.ass"
    ass.write_text("\n".join([
        "[Script Info]", "; Lao Hac JA v2 karaoke uoc luong theo ky tu trong dong",
        "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2",
        "ScaledBorderAndShadow: yes", "", "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Sub,Noto Sans CJK JP,{size},&HFFFFFF,&H555555,&H000000,&HAA000000,-1,0,0,0,100,100,0,0,3,3,0,8,60,{mr},{mv},1",
        f"Style: Header,Noto Sans CJK JP,{hdr_size},&HFFD54F,&HFFD54F,&H000000,&HAA000000,-1,0,0,0,100,100,0,0,3,2,0,7,42,{mr},{hdr_mv},1",
        f"Style: ShowCap,Noto Sans CJK JP,{64 if orient=='ngang' else 58},&HFFD54F,&HFFD54F,&H000000,&HAA000000,-1,0,0,0,100,100,0,0,3,3,0,2,60,{mr},{120 if orient=='ngang' else 430},1",
        "", "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
        *ev, ""]), encoding="utf-8")
    return ass

# ---------- audio: giong tempo 1.20 + nhac nen tu tao duck + nhac show ----------
def make_audio():
    out = JA / "audio-ja-v2.m4a"
    if out.exists(): return out
    show = by_scene["27-show-meme"][0]
    show_ms = int(show["start"]*1000)
    fc = (
        f"[0:a]rubberband=tempo={TEMPO},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[voice];"
        # pad ngu cung tu tao: 4 sine chong, lowpass, rat nho, fade cuoi
        f"sine=frequency=220:duration={TOTAL:.2f},sine=frequency=330:duration={TOTAL:.2f},"
        f"sine=frequency=440:duration={TOTAL:.2f},sine=frequency=554:duration={TOTAL:.2f},"
        f"amix=inputs=4:normalize=0,lowpass=f=900,tremolo=f=0.15:d=0.4,volume=0.035,"
        f"afade=t=out:st={TOTAL-8:.2f}:d=8[pad];"
        f"[2:a]aresample=48000,atrim=0:{show['end']-show['start']:.2f},volume=0.22,"
        f"adelay={show_ms}|{show_ms}[showmus];"
        f"[voice][pad][showmus]amix=inputs=3:normalize=0,alimiter=limit=0.89[aout]"
    )
    # amix voi sine inputs: dung anoisesrc thay the neu loi -> build rieng pad file truoc
    pad = WORK / "pad.wav"
    if not pad.exists():
        run(["ffmpeg", "-y", "-v", "error",
             "-f", "lavfi", "-i", f"sine=frequency=220:duration={TOTAL:.2f}",
             "-f", "lavfi", "-i", f"sine=frequency=330:duration={TOTAL:.2f}",
             "-f", "lavfi", "-i", f"sine=frequency=440:duration={TOTAL:.2f}",
             "-f", "lavfi", "-i", f"sine=frequency=554:duration={TOTAL:.2f}",
             "-filter_complex", "[0][1][2][3]amix=inputs=4:normalize=0,lowpass=f=900,tremolo=f=0.15:d=0.4,volume=0.035,"
             f"afade=t=out:st={TOTAL-8:.2f}:d=8[a]", "-map", "[a]", "-ar", "48000", str(pad)])
    fc2 = (f"[0:a]rubberband=tempo={TEMPO},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,apad=pad_dur={CREDITS_DUR}[voice];"
           f"[2:a]aresample=48000,atrim=0:{show['end']-show['start']:.2f},volume=0.20,adelay={show_ms}|{show_ms}[showmus];"
           f"[voice][1:a][showmus]amix=inputs=3:normalize=0,alimiter=limit=0.89[aout]")
    run(["ffmpeg", "-y", "-v", "error", "-i", str(JA/"Lao-Hac-giong-Nhat.mp3"),
         "-i", str(pad), "-i", str(ROOT/"meme-cau-vang/nhac-meme-cau-vang-quay-bar.wav"),
         "-filter_complex", fc2, "-map", "[aout]", "-t", f"{TOTAL:.3f}",
         "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", str(out)])
    return out

# ---------- segment render (cache) ----------
def seg_path(orient, b): return WORK / f"seg-{orient}-{b['id']}.mp4"
def render_seg(orient, b):
    out = seg_path(orient, b)
    if out.exists() and out.stat().st_size > 20000:
        try:
            d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration", "-of", "csv=p=0", str(out)]))
            if abs(d-(b["end"]-b["start"]+0.3)) < 0.6: return out
        except Exception: pass
    W, H = (1920, 1080) if orient == "ngang" else (1080, 1920)
    dur = b["end"]-b["start"]+0.3; frames = round(dur*30)
    flip = ",hflip" if (b["scene"] and b["scene"] % 3 == 0) else ""
    # zoom dao chieu so VI; crop lech trai/phai theo canh (khac VI 0.5)
    cx = 0.35 if (b["scene"] or 0) % 2 == 0 else 0.65
    if b["id"] == "INTRO": cx = 0.32
    amt = 0.022 if (b["scene"] or 0) >= 45 else 0.032
    f = f"{1+amt}-{amt}*n/{frames}" if (b["scene"] or 0) % 2 == 0 else f"1+{amt}*n/{frames}"
    band = f"drawbox=x=0:y=0:w={W}:h=560:color=black@0.30:t=fill," if orient == "doc" else ""
    inputs = ["-loop", "1", "-framerate", "30", "-t", f"{dur:.3f}", "-i", str(b["img"])]
    filters = [f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=bicubic{flip},"
               f"crop={W}:{H}:x='(iw-{W})*{cx}':y='(ih-{H})*0.35',"
               f"crop=w='trunc(iw/({f})/2)*2':h='trunc(ih/({f})/2)*2':x='(iw-ow)*{cx}':y='(ih-oh)*0.42',"
               f"scale={W}:{H}:flags=bicubic,{band}trim=end_frame={frames},fps=30,setpts=N/(30*TB),format=yuv420p[v0]"]
    cur = "v0"
    for j, ov in enumerate(b["overlays"]):
        if ov["kind"] == "inset":
            src = (ROOT/"video-15-phut"/ov["file"]).resolve()
            ow = 660 if orient == "ngang" else 560
            im = Image.open(src); oh = round(ow*im.height/im.width)//2*2
            x, y = (54, H-54-(oh+18)) if orient == "ngang" else (36, 1480-(oh+12))
            pad = 9 if orient == "ngang" else 6
            scale = f"scale={ow}:{oh},pad={ow+2*pad}:{oh+2*pad}:{pad}:{pad}:color=0xFFD54F@0.95"
        else:
            src = BADGES[ov["code"]]; im = Image.open(src)
            oh = 84; ow = round(oh*im.width/im.height)
            if ow > (900 if orient == "ngang" else 700):
                ow = 900 if orient == "ngang" else 700; oh = round(ow*im.height/im.width)//2*2
            # badge doi dien inset: ngang duoi-phai, doc tren inset trai
            x, y = (W-54-ow, H-54-oh) if orient == "ngang" else (36, 1480-oh-560)
            scale = f"scale={ow}:{oh}"
        inputs += ["-loop", "1", "-framerate", "30", "-t", f"{dur:.3f}", "-i", str(src)]
        ls = max(0.0, ov["start"]-b["start"]); le = min(dur, ov["end"]-b["start"])
        filters.append(f"[{j+1}:v]{scale},format=yuva420p,fade=t=in:st={ls:.3f}:d=0.25:alpha=1,"
                       f"fade=t=out:st={max(ls, le-0.25):.3f}:d=0.25:alpha=1[ov{j}];"
                       f"[{cur}][ov{j}]overlay={x}:{y}:enable='between(t,{ls:.3f},{le:.3f})'[v{j+1}]")
        cur = f"v{j+1}"
    filters.append(f"[{cur}]null[vout]")
    run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[vout]", "-t", f"{dur:.3f}", "-r", "30", "-c:v", "libx264",
         "-profile:v", "high", "-pix_fmt", "yuv420p", "-color_range", "tv",
         "-crf", "19", "-preset", "ultrafast", "-an", str(out)])
    print("seg", orient, b["id"], flush=True)
    return out

def assemble(orient, bs, out_name, dur_limit=None):
    ass = make_ass(orient); audio = make_audio()
    segs = [render_seg(orient, b) for b in bs]
    inputs = []
    for s in segs: inputs += ["-i", str(s)]
    inputs += ["-i", str(audio)]
    filters = []
    # xfade chain; SHOW hard-cut: van xfade 0.3 cho muot (nhac trong audio rieng)
    cur = "0:v"; offset = bs[0]["end"]-bs[0]["start"]-0.3
    for i in range(1, len(bs)):
        out = "vx" if i == len(bs)-1 else f"x{i}"
        filters.append(f"[{cur}][{i}:v]xfade=transition=fade:duration=0.3:offset={offset:.3f}[{out}]")
        cur = out; offset += (bs[i]["end"]-bs[i]["start"])-0.3
    filters.append(f"[{cur}]subtitles={ass}:fontsdir=/usr/share/fonts/opentype/noto,format=yuv420p[vout]")
    total = dur_limit or TOTAL
    out = JA / out_name
    run(["ffmpeg", "-y", "-v", "error", "-stats", *inputs, "-filter_complex", ";".join(filters),
         "-map", "[vout]", "-map", f"{len(bs)}:a", "-t", f"{total:.3f}", "-r", "30",
         "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-color_range", "tv",
         "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
         "-crf", "20", "-preset", "superfast", "-c:a", "aac", "-b:a", "192k",
         "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(out)])
    print("DONE", out, out.stat().st_size, flush=True)
    return out

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    print("total", round(TOTAL, 2), "voice_end", round(VOICE_END, 2), flush=True)
    if mode == "preview":
        for orient in ("ngang", "doc"):
            bs = [b for b in blocks(orient) if b["id"] in ("SC01", "INTRO", "SC02", "SC03", "SC04", "SC05")]
            assemble(orient, bs, f"preview-Nhat-v2-{orient}-90s.mp4", dur_limit=bs[-1]["end"])
    elif mode in ("ngang", "doc"):
        assemble(mode, blocks(mode), f"Lao-Hac-tieng-Nhat-v2-{mode}.mp4")
    elif mode == "both":
        for orient in ("ngang", "doc"):
            assemble(orient, blocks(orient), f"Lao-Hac-tieng-Nhat-v2-{orient}.mp4")
