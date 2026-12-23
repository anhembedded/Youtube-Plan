#!/usr/bin/env python3
"""Agent 4/10: ghep TEST ngang 1280x720 + doc 720x1280 tu timeline.json (agent 3).
Anh tinh contain trong card safe-zone (nen blur cung tranh), zoom cham mot chieu
crop tu canvas 1x (TEST toc do; final dung canvas lon hon), xfade 0.30s ket thuc dung moc canh moi, show meme hard-cut
sau canh 27 (tat tieng clip, nhac+giong trong MP3 chinh), inset/badge overlay
khoa dung dong thoai, phu de ASS vung tren. Chua final.
"""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

BASE = Path(__file__).resolve().parent
WORK = Path("/tmp/lh4-build"); WORK.mkdir(parents=True, exist_ok=True)
TL = json.loads((BASE / "timeline.json").read_text(encoding="utf-8"))
BLOCKS = TL["blocks"]; DUR = TL["duration_s"]

ORIENT = {
    "ngang": dict(W=1280, H=720, card=(40, 176, 1240, 680), band=168,
                  ass="phu-de-ngang-v2.ass", out="Lao-Hac-15-phut-test-ngang-v2-show-moi.mp4", asset="asset_ngang",
                  inset_w=340, badge_h=46, badge_maxw=460),
    "doc": dict(W=720, H=1280, card=(36, 264, 612, 1008), band=256,
                ass="phu-de-doc.ass", out="test-doc.mp4", asset="asset_doc",
                inset_w=280, badge_h=40, badge_maxw=260),
}

def cover(img, W, H):
    s = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * s), round(img.height * s)), Image.LANCZOS)
    x = (img.width - W) // 2; y = (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))

def make_canvas(block, o, orient):
    """Canvas 1.5x: nen blur + band toi tren + card contain bo goc (chuan test v4)."""
    out = WORK / f"canvas1-{orient}-{block['id']}.jpg"
    if out.exists():
        return out
    S = 1.0; W, H = int(o["W"] * S), int(o["H"] * S)
    src = Image.open((BASE / block[o["asset"]]).resolve()).convert("RGB")
    bg = ImageEnhance.Brightness(cover(src, W, H).filter(ImageFilter.GaussianBlur(23))).enhance(0.62)
    d = ImageDraw.Draw(bg, "RGBA")
    band = int(o["band"] * S)
    d.rectangle([0, 0, W, band], fill=(12, 10, 8, 205))
    d.line([0, band, W, band], fill=(255, 213, 79, 255), width=2)
    cx0, cy0, cx1, cy1 = [int(v * S) for v in o["card"]]
    cw, ch = cx1 - cx0, cy1 - cy0
    card = ImageEnhance.Brightness(cover(src, cw, ch).filter(ImageFilter.GaussianBlur(15))).enhance(0.55)
    sc = min(cw / src.width, ch / src.height)
    fit = src.resize((round(src.width * sc), round(src.height * sc)), Image.LANCZOS)
    card.paste(fit, ((cw - fit.width) // 2, (ch - fit.height) // 2))
    mask = Image.new("L", (cw, ch), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw, ch], radius=18, fill=255)
    bg.paste(card, (cx0, cy0), mask)
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=18, outline=(255, 255, 255, 90), width=2)
    bg.save(out, quality=92)
    return out

def overlay_geom(ov, o, orient):
    cx0, cy0, cx1, cy1 = o["card"]
    img = Image.open((BASE / ov["file"]).resolve())
    if ov["kind"] == "inset":
        ow = o["inset_w"]; oh = round(ow * img.height / img.width) // 2 * 2
        x = cx1 - 14 - (ow + 4) if orient == "ngang" else cx0 + 14
        return ow, oh, x, cy1 - 14 - (oh + 4)
    oh = o["badge_h"]; ow = round(oh * img.width / img.height)
    if ow > o["badge_maxw"]:
        ow = o["badge_maxw"]; oh = round(ow * img.height / img.width)
    x = cx0 + 14 if orient == "ngang" else cx1 - 14 - ow
    return ow, oh, x, cy1 - 14 - oh

def eff_dur(b):
    # Khoi bi xfade VAO an 0.3s dau; timeline chi cong bu o khoi co xfade_to_next.
    # SC27 (hard-cut sang show) va SC64 (khoi cuoi) thieu bu -> cong 0.3, neu khong
    # show va toan bo phan sau lech som 0.3s so voi giong/phu de.
    return b["render_dur_s"] + (0.3 if b["id"] in ("SC27", "SC64") else 0.0)

def render(orient):
    o = ORIENT[orient]; W, H = o["W"], o["H"]
    cx0, cy0, cx1, cy1 = o["card"]; cw, ch = cx1 - cx0, cy1 - cy0
    inputs, filters = [], []
    # inputs: 65 khoi hinh, roi overlay tung khoi, cuoi cung MP3
    block_in, overlay_in = {}, {}
    for b in BLOCKS:
        if b["type"] == "video-show":
            inputs += ["-i", str((BASE / b[o["asset"]]).resolve())]  # khong map tieng clip
        else:
            canvas = make_canvas(b, o, orient)
            inputs += ["-loop", "1", "-framerate", "30", "-t", f"{eff_dur(b) + 0.2:.3f}",
                       "-i", str(canvas)]
        block_in[b["id"]] = len(block_in) + len(overlay_in)
        for j, ov in enumerate(b["overlays"]):
            ow, oh, x, y = overlay_geom(ov, o, orient)
            small = WORK / f"ov-{orient}-{b['id']}-{j}.png"
            if not small.exists():
                Image.open((BASE / ov["file"]).resolve()).convert("RGBA").resize((ow, oh), Image.LANCZOS).save(small)
            inputs += ["-loop", "1", "-framerate", "30", "-t", f"{eff_dur(b) + 0.2:.3f}",
                       "-i", str(small)]
            overlay_in[(b["id"], j)] = len(block_in) + len(overlay_in)
    audio_in = len(block_in) + len(overlay_in)
    inputs += ["-i", str((BASE / TL["audio"]["file"]).resolve())]

    for b in BLOCKS:
        i = block_in[b["id"]]; frames = round(eff_dur(b) * 30)
        if b["type"] == "video-show":
            # show contain trong card, nen blur tu chinh clip, band toi + ke vang tren
            src_w, src_h = (1280, 720) if orient == "ngang" else (1080, 1920)
            sc = min(cw / src_w, ch / src_h)
            fw, fh = int(src_w * sc) // 2 * 2, int(src_h * sc) // 2 * 2
            fx, fy = cx0 + (cw - fw) // 2, cy0 + (ch - fh) // 2
            if "show-cau-vang-moi" in b[o["asset"]]:
                filters.append(f"[{i}:v]scale={W}:{H}:flags=bicubic,trim=end_frame={frames},fps=30,setpts=N/(30*TB),settb=AVTB,format=yuv420p[v{b['index']}]")
            else:
              filters.append(
                f"[{i}:v]split=2[shbg][shfg];"
                f"[shbg]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                f"gblur=sigma=18,eq=brightness=-0.18:saturation=0.8[shb];"
                f"[shfg]scale={fw}:{fh}:flags=bicubic[shf];"
                f"[shb][shf]overlay={fx}:{fy},"
                f"drawbox=x=0:y=0:w={W}:h={o['band']}:color=0x0C0A08@0.92:t=fill,"
                f"drawbox=x=0:y={o['band']}:w={W}:h=2:color=0xFFD54F:t=fill,"
                f"trim=end_frame={frames},fps=30,setpts=N/(30*TB),settb=AVTB,format=yuv420p[v{b['index']}]")
        else:
            amt = b["zoom"]["amount_pct"] / 100.0
            f = (f"1+{amt}*n/{frames}" if b["zoom"]["direction"] == "in"
                 else f"{1 + amt}-{amt}*n/{frames}")
            filters.append(
                f"[{i}:v]crop=w='trunc(iw/({f})/2)*2':h='trunc(ih/({f})/2)*2'"
                f":x='(iw-ow)/2':y='(ih-oh)/2',scale={W}:{H}:flags=bicubic,"
                f"trim=end_frame={frames},fps=30,setpts=N/(30*TB),settb=AVTB,format=yuv420p[v{b['index']}]")
        # overlay inset/badge khoa theo dong thoai (thoi gian cuc bo trong khoi)
        cur = f"v{b['index']}"
        for j, ov in enumerate(b["overlays"]):
            oi = overlay_in[(b["id"], j)]
            ls = max(0.0, ov["start_s"] - b["start_s"]); le = ov["end_s"] - b["start_s"]
            ow, oh, x, y = overlay_geom(ov, o, orient)
            scale = (f"pad={ow + 4}:{oh + 4}:2:2:color=0xFFD54F@0.9" if ov["kind"] == "inset" else "null")
            filters.append(
                f"[{oi}:v]{scale},format=yuva420p,"
                f"fade=t=in:st={ls:.3f}:d=0.25:alpha=1,fade=t=out:st={max(ls, le - 0.25):.3f}:d=0.25:alpha=1"
                f"[ov{b['index']}_{j}];"
                f"[{cur}][ov{b['index']}_{j}]overlay={x}:{y}:enable='between(t,{ls:.3f},{le:.3f})'"
                f"[v{b['index']}o{j}]")
            cur = f"v{b['index']}o{j}"
        if cur != f"v{b['index']}":
            filters.append(f"[{cur}]null[blk{b['index']}]")
        else:
            filters.append(f"[{cur}]null[blk{b['index']}]")

    # 3 chain xfade: SC01-27, SHOW (hard-cut), SC28-64 -> concat
    def chain(blocks, label):
        prev = f"blk{blocks[0]['index']}"
        if len(blocks) == 1:
            filters.append(f"[{prev}]null[{label}]"); return
        for k in range(1, len(blocks)):
            b = blocks[k]
            offset = blocks[k - 1]["xfade_to_next"]["offset_s"] - blocks[0]["start_s"]
            out = label if k == len(blocks) - 1 else f"{label}x{k}"
            filters.append(f"[{prev}][blk{b['index']}]xfade=transition=fade:duration=0.3"
                           f":offset={offset:.3f}[{out}]")
            prev = out
    chain(BLOCKS[:27], "chainA"); chain(BLOCKS[27:28], "chainS"); chain(BLOCKS[28:], "chainB")
    filters.append("[chainA][chainS][chainB]concat=n=3:v=1:a=0[vcat]")
    filters.append(f"[vcat]tpad=stop_mode=clone:stop_duration=1,subtitles={o['ass']},format=yuv420p[vout]")

    out = Path(os.environ.get("OUTDIR", BASE)) / o["out"]  # OUTDIR khi workspace het quota
    cmd = ["ffmpeg", "-y", "-v", "error", "-stats", *inputs,
           "-filter_complex", ";".join(filters),
           "-map", "[vout]", "-map", f"{audio_in}:a",
           "-t", f"{DUR:.3f}", "-r", "30",
           "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
           "-color_range", "tv", "-color_primaries", "bt709",
           "-color_trc", "bt709", "-colorspace", "bt709",
           "-crf", "18", "-preset", "superfast",  # TEST: veryfast 0.74x; ultrafast ra Constrained Baseline nen dung superfast (High)
           "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-ac", "2",
           "-movflags", "+faststart", str(out)]
    print("RENDER", orient, "->", out, flush=True)
    subprocess.run(cmd, check=True, cwd=BASE)
    print("DONE", orient, out.stat().st_size, "bytes", flush=True)

if __name__ == "__main__":
    for orient in (sys.argv[1:] or ["ngang", "doc"]):
        render(orient)
