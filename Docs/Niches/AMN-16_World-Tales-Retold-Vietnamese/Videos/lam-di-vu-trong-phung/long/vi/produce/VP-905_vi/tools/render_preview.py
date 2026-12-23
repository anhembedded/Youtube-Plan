#!/usr/bin/env python3
"""Chunk renderer for VP-905 preview (vidkit timeline is canonical; this renders
preview frames when vidkit video-make OOMs on 528 full-size images).

Anti-blank contract (owner bug 2026-12-23):
- frame 0 already carries title plate + first panel at full opacity;
- every transition overlaps the previous beat's art (crossfade FX-11 0.35s /
  wipe FX-13 0.55s), panel enter slide/scale happens over that art;
- beats are contiguous, no gaps. Paper-only exposure: 0s by construction.
"""
import argparse, bisect, json, os, subprocess, sys
from PIL import Image, ImageDraw

ROOT = os.path.expanduser("~/workspace/your_files/amn16-lam-di")
PROJ = f"{ROOT}/full-ui/VP-905_vi"
W, H, FPS = 854, 480, 6
tl = json.load(open(f"{PROJ}/timeline.json"))
pics = tl["pictures"]
video = next(t for t in tl["tracks"] if t["name"] == "video")["clips"]
overlays = next(t for t in tl["tracks"] if t["name"] == "overlay")["clips"]
starts = [c["start"] for c in video]
paper = Image.open(f"{PROJ}/assets/ui/paper.webp").convert("RGB").resize((W, H), Image.BILINEAR)

_cache = {}
def load_pic(pid):
    if pid not in _cache:
        if len(_cache) > 24: _cache.clear()
        _cache[pid] = Image.open(os.path.join(PROJ, pics[pid]["file"])).convert("RGB")
    return _cache[pid]

def panel_frame(clip, t):
    """Compose one beat (paper + panel) at absolute time t."""
    layers = clip["layer"]["layers"]
    lay = layers[1]
    poly = [(x * W, y * H) for x, y in lay["polygon"]]
    x0 = min(p[0] for p in poly); x1 = max(p[0] for p in poly)
    y0 = min(p[1] for p in poly); y1 = max(p[1] for p in poly)
    bw, bh = int(x1 - x0), int(y1 - y0)
    dur = max(clip["end"] - clip["start"], 0.01)
    prog = min(max((t - clip["start"]) / dur, 0.0), 1.0)
    keys = lay.get("keys") or [{"scale": 1.0}, {"scale": 1.08}]
    s0, s1 = keys[0].get("scale", 1.0), keys[-1].get("scale", 1.08)
    zoom = s0 + (s1 - s0) * prog
    src = load_pic(lay["picture"])
    # cover-crop source to panel aspect, then zoom window
    sa, ba = src.width / src.height, bw / bh
    fx0, fy0 = lay.get("focal", [0.5, 0.5])
    if sa > ba:
        cw = int(src.height * ba)
        cx = min(max(int(src.width * fx0 - cw / 2), 0), src.width - cw)
        box = (cx, 0, cx + cw, src.height)
    else:
        ch = int(src.width / ba)
        # focal-aware vertical crop: portrait panels keep head/face (review 1fps)
        cy = min(max(int(src.height * fy0 - ch / 2), 0), src.height - ch)
        box = (0, cy, src.width, cy + ch)
    img = src.crop(box)
    zw, zh = int(img.width / zoom), int(img.height / zoom)
    fx, fy = lay.get("focal", [0.5, 0.5])
    zx = min(max(int(img.width * fx - zw / 2), 0), img.width - zw)
    zy = min(max(int(img.height * fy - zh / 2), 0), img.height - zh)
    img = img.crop((zx, zy, zx + zw, zy + zh)).resize((bw, bh), Image.BILINEAR)
    # enter slide/scale (over previous art during transition; never from blank)
    enter = lay.get("enter_seconds", 0.55)
    ep = min(max((t - clip["start"]) / enter, 0.0), 1.0) if clip is not video[0] else 1.0
    ease = 1 - (1 - ep) ** 3
    off = lay.get("enter_offset", [0, 0])
    dx, dy = int(off[0] * W * (1 - ease)), int(off[1] * H * (1 - ease))
    es = lay.get("enter_scale", 1.0)
    scale = es + (1 - es) * ease
    if scale != 1.0:
        img = img.resize((max(int(bw * scale), 2), max(int(bh * scale), 2)), Image.BILINEAR)
    frame = paper.copy()
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon([(x + dx, y + dy) for x, y in poly], fill=255)
    layer = Image.new("RGB", (W, H), (243, 234, 214))
    layer.paste(img, (int(x0 + dx + (bw - img.width) / 2), int(y0 + dy + (bh - img.height) / 2)))
    frame.paste(layer, (0, 0), mask)
    ImageDraw.Draw(frame).polygon([(x + dx, y + dy) for x, y in poly],
                                  outline=(38, 30, 26), width=2)
    return frame

_plate_cache = {}
def apply_overlays(frame, t):
    for o in overlays:
        if not (o["start"] <= t < o["end"]):
            continue
        pid = o["layer"]["picture"]
        if pid not in _plate_cache:
            _plate_cache[pid] = Image.open(os.path.join(PROJ, pics[pid]["file"])) \
                .convert("RGBA").resize((W, H), Image.BILINEAR)
        plate = _plate_cache[pid]
        enter = o["layer"].get("enter_seconds", 0.6)
        # title visible at full opacity on frame 0 (anti-blank)
        p = 1.0 if o["id"] == "UI-TITLE" else min(max((t - o["start"]) / enter, 0.0), 1.0)
        ease = 1 - (1 - p) ** 3
        off = o["layer"].get("enter_offset", [0, 0])
        dx, dy = int(off[0] * W * (1 - ease)), int(off[1] * H * (1 - ease))
        if p < 1.0:
            a = plate.getchannel("A").point(lambda v: int(v * min(1.0, ease * 1.6)))
            plate = plate.copy(); plate.putalpha(a)
        frame.paste(plate, (dx, dy), plate)
    return frame

def frame_at(t):
    i = bisect.bisect_right(starts, t) - 1
    i = min(max(i, 0), len(video) - 1)
    clip = video[i]
    cur = panel_frame(clip, t)
    tr = clip.get("transition")
    if tr and i > 0 and t - clip["start"] < tr["seconds"]:
        prev = panel_frame(video[i - 1], video[i - 1]["end"] - 0.001)
        p = (t - clip["start"]) / tr["seconds"]
        if tr["fx"] == "FX-13":  # wipe: current reveals over previous art
            cut = int(W * p)
            prev.paste(cur.crop((0, 0, cut, H)), (0, 0))
            cur = prev
        else:  # FX-11 crossfade over previous art
            cur = Image.blend(prev, cur, p)
    return apply_overlays(cur, t)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=float, required=True)
    ap.add_argument("--end", type=float, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ass", default=None)
    a = ap.parse_args()
    vf = f"subtitles={a.ass}" if a.ass else "null"
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-vf", vf, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-r", str(FPS), a.out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(round((a.end - a.start) * FPS))
    for f in range(n):
        t = a.start + f / FPS
        proc.stdin.write(frame_at(min(t, a.end - 0.001)).tobytes())
    proc.stdin.close(); proc.wait()
    print(a.out, "frames", n, "rc", proc.returncode)
    sys.exit(proc.returncode)

if __name__ == "__main__":
    main()
