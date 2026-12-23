#!/usr/bin/env python3
"""Doc FULL MAN HINH 1080x1920: hinh canh doc tran khung (khong card/nen mo),
phu de vung tren duoi UI TikTok, margin phai ne rail, inset/badge tren vung caption duoi.
Cau truc v3: hook SC01 -> gioi thieu Nam Cao 16.1s -> SC02-64, show sau SC27.
Audio lay tu ban doc v3 (giong cu + intro + nhac show). Chua dang."""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image

BASE = Path(__file__).resolve().parent
WORK = Path("/tmp/lh-doc-full"); WORK.mkdir(parents=True, exist_ok=True)
TL = json.loads((BASE / "timeline.json").read_text(encoding="utf-8"))
W, H, INTRO_DUR, HOOK_END = 1080, 1920, 16.099, 12.033
TOTAL = TL["duration_s"] + INTRO_DUR  # 931.47

def ts(s):
    h, m = int(s // 3600), int(s % 3600 // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"

def parse_ts(t):
    h, m, s = t.split(":"); return int(h) * 3600 + int(m) * 60 + float(s)

# ---- ASS 1080x1920: scale tu phu-de-doc.ass, shift sau hook, chen intro ----
def make_ass():
    src = (BASE / "phu-de-doc.ass").read_text(encoding="utf-8").splitlines()
    styles, events = [], []
    for line in src:
        if line.startswith("Style:"):
            f = line[6:].strip().split(",")
            # Name,Font,Size,Prim,Sec,Out,Back,Bold,It,U,S,SX,SY,Sp,Ang,BS,Outline,Shadow,Align,ML,MR,MV,Enc
            if f[0] == "header":
                f[2] = "40"; f[18] = "7"; f[19] = "40"; f[20] = "220"; f[21] = "172"; f[15] = "12"
            else:
                f[2] = "57"; f[18] = "8"; f[19] = "44"; f[20] = "205"; f[21] = "244"; f[15] = "14"
            styles.append("Style: " + ",".join(f))
        elif line.startswith("Dialogue:"):
            p = line.split(",", 9)
            st, en = parse_ts(p[1]), parse_ts(p[2])
            if p[3] == "header":
                # tat header trong doan show (clip show co san band chu tren)
                show_st, show_en = 364.084 + INTRO_DUR, 376.684 + INTRO_DUR
                for a, b in ((0, show_st), (show_en, TOTAL)):
                    q = list(p); q[1], q[2] = ts(a), ts(b); events.append(",".join(q))
                continue
            elif st >= HOOK_END - 0.01:
                st, en = st + INTRO_DUR, en + INTRO_DUR
                if 364.084 + INTRO_DUR - 0.05 <= st < 376.684 + INTRO_DUR:
                    continue  # clip show co chu chay san, khong chong phu de
                p[1], p[2] = ts(st), ts(en)
            events.append(",".join(p))
    intro = [
        (0.0, 4.56, "Câu chuyện ấy chính là Lão Hạc,\\Ntruyện ngắn của Nam Cao,\\Nđăng báo lần đầu năm 1943."),
        (4.91, 9.47, "Ông là cây bút hiện thực phê phán,\\Nchuyên viết về người nông dân nghèo\\Nbị vùi dập mà vẫn giữ nhân phẩm."),
        (9.82, 15.60, "Qua lời ông giáo: một ông lão nghèo,\\Ncậu Vàng, và lời hứa với con đi xa.\\NNghe thì hài đấy, càng nghe càng đau."),
    ]
    for st, en, txt in intro:
        events.append(f"Dialogue: 1,{ts(HOOK_END+st)},{ts(HOOK_END+en)},ong-giao-dan,,0,0,0,,{txt}")
    events.sort(key=lambda e: parse_ts(e.split(",")[1]))
    out = BASE / "phu-de-doc-full-1080.ass"
    out.write_text("\n".join([
        "[Script Info]", "; Doc full man hinh 1080x1920 - phu de vung tren ne UI TikTok (tren 150, rail phai 205, caption duoi trong)",
        "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        *styles, "", "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
        *events, ""]), encoding="utf-8")
    return out

# ---- blocks voi offset intro ----
def blocks():
    bs = []
    for b in TL["blocks"]:
        off = INTRO_DUR if b["index"] >= 2 else 0.0
        dur = b["render_dur_s"] + (0.3 if b["id"] in ("SC27", "SC64") else 0.0)
        bs.append(dict(b, start=b["start_s"] + off, dur=dur, kind=b["type"]))
        if b["id"] == "SC01":
            bs.append(dict(id="INTRO", index=100, start=HOOK_END, dur=INTRO_DUR + 0.3,
                           kind="image", asset_doc="../gioi-thieu-nam-cao/minh-hoa-nha-van-1940-lao-hac.jpg",
                           overlays=[], zoom=dict(amount_pct=4, direction="in"), crop_x=0.32))
    return bs

def overlay_geom(ov):
    img = Image.open((BASE / ov["file"]).resolve())
    if ov["kind"] == "inset":
        ow = 400; oh = round(ow * img.height / img.width) // 2 * 2
    else:
        oh = 74; ow = round(oh * img.width / img.height)
        if ow > 580: ow = 580; oh = round(ow * img.height / img.width) // 2 * 2
    # trai, day o y=1500: tren vung caption TikTok (~1560-1920), xa rail phai (x>=900)
    return ow, oh, 36, 1500 - oh

def render(out_name, limit=None):
    ass = make_ass(); BS = blocks()
    if limit:
        BS = [b for b in BS if b["start"] < limit]
    inputs, filters, block_in, overlay_in = [], [], {}, {}
    for b in BS:
        if b["kind"] == "video-show":
            inputs += ["-i", str((BASE / b["asset_doc"]).resolve())]
        else:
            inputs += ["-loop", "1", "-framerate", "30", "-t", f"{b['dur']+0.2:.3f}",
                       "-i", str((BASE / b["asset_doc"]).resolve())]
        block_in[b["id"]] = len(block_in) + len(overlay_in)
        for j, ov in enumerate(b["overlays"]):
            ow, oh, x, y = overlay_geom(ov)
            small = WORK / f"ov-{b['id']}-{j}.png"
            Image.open((BASE / ov["file"]).resolve()).convert("RGBA").resize((ow, oh), Image.LANCZOS).save(small)
            inputs += ["-loop", "1", "-framerate", "30", "-t", f"{b['dur']+0.2:.3f}", "-i", str(small)]
            overlay_in[(b["id"], j)] = len(block_in) + len(overlay_in)
    audio_src = BASE / "Lao-Hac-15-phut-test-doc-v3-hook-gioi-thieu.mp4"
    inputs += ["-i", str(audio_src)]; audio_in = len(block_in) + len(overlay_in)

    for b in BS:
        i = block_in[b["id"]]; frames = round(b["dur"] * 30); lbl = b["id"].replace("-", "")
        if b["kind"] == "video-show":
            filters.append(f"[{i}:v]scale={W}:{H}:flags=bicubic,trim=end_frame={frames},fps=30,"
                           f"setpts=N/(30*TB),settb=AVTB,format=yuv420p[v{lbl}]")
        else:
            amt = b["zoom"]["amount_pct"] / 100.0
            f = f"1+{amt}*n/{frames}" if b["zoom"]["direction"] == "in" else f"{1+amt}-{amt}*n/{frames}"
            cx = b.get("crop_x", 0.5)
            # cover 1080x1920 truoc (anh doc da dung ti le; intro ngang crop lech trai giu nha van+den),
            # zoom cham bang crop co lai, tam crop hoi cao de nhan vat khong bi phu de tren che
            filters.append(
                f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase:flags=bicubic,"
                f"crop={W}:{H}:x='(iw-{W})*{cx}':y='(ih-{H})*0.35',"
                f"crop=w='trunc(iw/({f})/2)*2':h='trunc(ih/({f})/2)*2'"
                f":x='(iw-ow)*{cx}':y='(ih-oh)*0.42',scale={W}:{H}:flags=bicubic,"
                f"drawbox=x=0:y=0:w={W}:h=520:color=black@0.30:t=fill,"
                f"trim=end_frame={frames},fps=30,setpts=N/(30*TB),settb=AVTB,format=yuv420p[v{lbl}]")
        cur = f"v{lbl}"
        for j, ov in enumerate(b["overlays"]):
            oi = overlay_in[(b["id"], j)]
            off = INTRO_DUR if b["index"] >= 2 else 0.0
            ls = max(0.0, ov["start_s"] + off - b["start"]); le = ov["end_s"] + off - b["start"]
            ow, oh, x, y = overlay_geom(ov)
            scale = f"pad={ow+6}:{oh+6}:3:3:color=0xFFD54F@0.95" if ov["kind"] == "inset" else "null"
            filters.append(
                f"[{oi}:v]{scale},format=yuva420p,"
                f"fade=t=in:st={ls:.3f}:d=0.25:alpha=1,fade=t=out:st={max(ls,le-0.25):.3f}:d=0.25:alpha=1[ov{lbl}_{j}];"
                f"[{cur}][ov{lbl}_{j}]overlay={x}:{y}:enable='between(t,{ls:.3f},{le:.3f})'[v{lbl}o{j}]")
            cur = f"v{lbl}o{j}"
        filters.append(f"[{cur}]null[blk{lbl}]")

    def chain(bs, label):
        if not bs: return None
        prev = f"blk{bs[0]['id'].replace('-','')}"
        if len(bs) == 1:
            filters.append(f"[{prev}]null[{label}]"); return label
        for k in range(1, len(bs)):
            offset = bs[k]["start"] - bs[0]["start"] - 0.3  # xfade ket thuc dung moc canh moi
            out = label if k == len(bs) - 1 else f"{label}x{k}"
            filters.append(f"[{prev}][blk{bs[k]['id'].replace('-','')}]xfade=transition=fade:duration=0.3:offset={offset:.3f}[{out}]")
            prev = out
        return label

    show_idx = next((k for k, b in enumerate(BS) if b["kind"] == "video-show"), None)
    if show_idx is None:
        chain(BS, "vcat")
    else:
        chain(BS[:show_idx], "chainA"); chain(BS[show_idx:show_idx+1], "chainS"); chain(BS[show_idx+1:], "chainB")
        filters.append("[chainA][chainS][chainB]concat=n=3:v=1:a=0[vcat]")
    filters.append(f"[vcat]tpad=stop_mode=clone:stop_duration=1,subtitles={ass.name},format=yuv420p[vout]")
    dur = limit or TOTAL
    out = BASE / out_name
    cmd = ["ffmpeg", "-y", "-v", "error", "-stats", *inputs,
           "-filter_complex", ";".join(filters),
           "-map", "[vout]", "-map", f"{audio_in}:a", "-t", f"{dur:.3f}", "-r", "30",
           "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-color_range", "tv",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
           "-crf", "20", "-preset", "superfast",
           "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
           "-movflags", "+faststart", str(out)]
    print("RENDER", out, flush=True)
    subprocess.run(cmd, check=True, cwd=BASE)
    print("DONE", out.stat().st_size, flush=True)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "preview":
        render("preview-doc-full-man-hinh-75s.mp4", limit=75)
    else:
        render("Lao-Hac-doc-full-man-hinh-1080x1920.mp4")
