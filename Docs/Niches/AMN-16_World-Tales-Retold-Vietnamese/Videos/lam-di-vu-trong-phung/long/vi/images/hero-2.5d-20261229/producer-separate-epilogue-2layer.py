#!/usr/bin/env python3
"""Producer: separate 5 Epilogue 2-layer portraits (2026-12-30 round).

Composition per frame: large close-up right (subject layer), small back-view
figure left-center stays in the background plate (so close-up and distant
figure parallax against each other), blurred foreground bokeh/edges (fg layer).

Mechanism (same as producer-separate.py + fix-bg-ghost.py):
- ISNet-general-use alpha (onnxruntime) -> largest component = close-up only;
  the distant back figure is not segmented and remains in bg.
- fg = hand polygons over the blurred foreground, subtracted from subject
  where ISNet merged bokeh lanterns into the close-up; subject wins overlap.
- VidKit `video-depth-prep` (mask + fg-mask) emits subject/fg/mask/sheet/report.
- bg replaced by harmonic inpaint (boundary colours only + synthetic painterly
  texture, NO original pixels / high-pass inside the dilated hole) so no
  ghost face/body remains. Outside the hole bg pixels are the original plate,
  including the distant figure.
Old END layers are backed up to _backup-epilogue-pre2layer/ before overwrite.
Producer round only -- not a QA PASS.

2026-12-30 producer fix (END-03 fg Major from independent QA): the three
hand polygons cut straight edges through the red lanterns, visible in
preview-shift. END-03 fg is now redness-gated soft ellipses following each
lantern + its halo (see lantern_fg), feathered ~50-100px, so no straight
polygon edge can appear under parallax; subject hair under the halo is kept
(cut only where fg is near-opaque lantern), bg hole re-inpainted as before.
Usage: producer-separate-epilogue-2layer.py [CODE ...]  (default: all five;
filtered runs merge epilogue-2layer-separate-report.json and regenerate the
contact sheets from the existing previews of the other codes).
Deps: numpy, Pillow, scipy, onnxruntime (no cv2).
"""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.expanduser(
    "~/workspace/repos/Youtube-Plan/Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese"
    "/Videos/lam-di-vu-trong-phung/long/vi")
REPO = os.path.expanduser("~/workspace/repos/Youtube-Plan")
OUT = os.path.join(ROOT, "images/hero-2.5d-20261229")
BACKUP = os.path.join(OUT, "_backup-epilogue-pre2layer")
MODEL = next(p for p in (os.path.expanduser("~/workspace/.models/isnet-general-use.onnx"),
                         os.path.expanduser("~/workspace/.tmp-hero/isnet-general-use.onnx"))
             if os.path.exists(p))
TMP = "/tmp/depthprep-epilogue"

# code, src, fg polygons (normalized). Polygons avoid the distant figure band.
H = [
    ("END-01", "images/epilogue-20261229/END-01-v2.png",
     [[(0, 0), (.34, 0), (.22, .14), (0, .22)],
      [(0, .22), (.07, .30), (.05, .86), (0, .86)],
      [(0, .86), (.30, .90), (.28, 1), (0, 1)]]),
    ("END-03", "images/epilogue-20261229/END-03-v6.png",
     [[(.60, 0), (.92, 0), (.90, .10), (.68, .09)],
      [(.905, .16), (1, .14), (1, .52), (.93, .48)],
      [(.73, .80), (1, .76), (1, 1), (.74, 1)]]),
    ("END-05", "images/epilogue-20261229/END-05-v2.png",
     [[(0, 0), (.075, 0), (.06, 1), (0, 1)],
      [(.935, 0), (1, 0), (1, 1), (.95, 1)],
      [(.06, .90), (.14, .92), (.14, 1), (.06, 1)]]),
    ("END-07", "images/epilogue-20261229/END-07-v2.png",
     [[(.72, .76), (1, .70), (1, 1), (.76, 1)],
      [(.95, 0), (1, 0), (1, .68), (.96, .62)]]),
    ("END-09", "images/epilogue-20261229/END-09-v2.png",
     [[(.78, 0), (1, 0), (1, .22), (.86, .16)],
      [(.82, .88), (1, .86), (1, 1), (.84, 1)]]),
]

spec = importlib.util.spec_from_file_location(
    "fixbg", os.path.join(OUT, "fix-bg-ghost.py"))
fixbg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fixbg)

import onnxruntime as ort
sess = ort.InferenceSession(MODEL, providers=["CPUExecutionProvider"])


def person_alpha(img):
    w, h = img.size
    im = np.array(img.resize((1024, 1024))).astype(np.float32) / 255.0
    x = (im - 0.5).transpose(2, 0, 1)[None]
    y = sess.run(None, {sess.get_inputs()[0].name: x})[0][0, 0]
    y = (y - y.min()) / (y.max() - y.min() + 1e-8)
    return np.array(Image.fromarray((y * 255).astype(np.uint8))
                    .resize((w, h), Image.BILINEAR)).astype(np.float32) / 255.0


def poly_mask(shape, polys):
    h, w = shape
    m = Image.new("L", (w, h), 0)
    dr = ImageDraw.Draw(m)
    for p in polys:
        dr.polygon([(x * w, y * h) for x, y in p], fill=255)
    return np.array(m).astype(np.float32) / 255.0


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


# END-03 lanterns: (cx, cy, rx, ry, red_lo, red_hi) normalized; ellipses cover
# the red core (red = R - max(G,B) > 110) plus halo, feather band d 0.85-1.18.
END03_LANTERNS = [(.745, -.045, .165, .135, 45, 115),    # top
                  (1.005, .30, .145, .225, 45, 115),     # right
                  (.875, 1.04, .175, .23, 65, 135)]      # bottom-right (lace guard)


def lantern_fg(rgb):
    """Fg alpha = soft ellipse x redness gate per lantern, blurred sigma 8.

    The gate keeps dark hair/skin inside the ellipse out of fg (only lantern
    red + halo enters), so the feather follows the glow, never a straight cut.
    Ellipses stay clear of the red-lit cheek (x .63-.71, y .28-.51).
    """
    h, w = rgb.shape[:2]
    red = rgb[..., 0].astype(np.float32) - np.maximum(rgb[..., 1], rgb[..., 2])
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    xx /= w
    yy /= h
    fg = np.zeros((h, w), np.float32)
    for cx, cy, rx, ry, lo, hi in END03_LANTERNS:
        d = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
        gate = smoothstep(lo, hi, red) * smoothstep(80, 150, rgb[..., 0].astype(np.float32))
        fg = np.maximum(fg, (1 - smoothstep(.85, 1.18, d)) * gate)
    fg = ndimage.gaussian_filter(fg, 8).astype(np.float32)
    return np.clip(fg * 1.06, 0, 1)  # restore core alpha lost to the blur


def shift_edge(a, dx):
    pad = abs(dx) + 2
    p = np.pad(a, ((0, 0), (pad, pad)) + ((0, 0),) * (a.ndim - 2), mode="edge")
    return p[:, pad + dx: pad + dx + a.shape[1]]


only = sys.argv[1:]
results = []
os.makedirs(TMP, exist_ok=True)
for code, src, fg_polys in H:
    if only and code not in only:
        continue
    p = os.path.join(ROOT, src)
    img = Image.open(p).convert("RGB")
    rgb = np.array(img)
    h, w = rgb.shape[:2]
    alpha = person_alpha(img)
    # largest component only (the close-up); distant figure stays in bg
    lab, n = ndimage.label(alpha > 0.5)
    sizes = ndimage.sum(alpha > 0.5, lab, range(1, n + 1))
    biggest = 1 + int(np.argmax(sizes))
    sub = np.where(lab == biggest, alpha, 0).astype(np.float32)
    if code == "END-03":
        # lantern fg (QA Major fix): feathered redness-gated ellipses; keep
        # subject hair under the halo, cut only near-opaque lantern core so
        # ISNet-merged lantern red does not stay behind as a ghost fringe.
        fg_f = lantern_fg(rgb)
        sub = (sub * (1 - smoothstep(.80, .97, fg_f))).astype(np.float32)
    else:
        fg = poly_mask((h, w), fg_polys)
        # foreground bokeh merged into ISNet subject -> move it to fg layer
        sub = np.where(fg > 0.5, np.minimum(sub, 0.0), sub)
        fg_f = ndimage.gaussian_filter(fg, 1.4).astype(np.float32)
        fg_f = np.maximum(fg_f, fg * 0.98)
        fg_f = np.where(sub > 0.5, 0, fg_f).astype(np.float32)

    mask_path = os.path.join(TMP, f"{code}-mask-in.png")
    fgmask_path = os.path.join(TMP, f"{code}-fg-mask-in.png")
    Image.fromarray((np.clip(sub, 0, 1) * 255).astype(np.uint8)).save(mask_path)
    Image.fromarray((np.clip(fg_f, 0, 1) * 255).astype(np.uint8)).save(fgmask_path)
    master_tmp = os.path.join(TMP, f"{code}.png")  # stem -> END-xx layer names
    shutil.copy2(p, master_tmp)

    d = os.path.join(OUT, code)
    if os.path.isdir(d) and not os.path.isdir(os.path.join(BACKUP, code)):
        os.makedirs(BACKUP, exist_ok=True)
        shutil.copytree(d, os.path.join(BACKUP, code))
    if code == "END-03":  # keep the QA-Major polygon version for comparison
        fix_backup = os.path.join(OUT, "_backup-end03-prefgfix-20261230")
        if os.path.isdir(d) and not os.path.isdir(fix_backup):
            shutil.copytree(d, fix_backup)
    os.makedirs(d, exist_ok=True)
    # drop stale previews of the previous take so they cannot be mistaken
    for stale in (f"{code}-preview-shift.jpg", f"{code}-preview-shift-v2.jpg",
                  f"{code}-bg-alone-v2.jpg"):
        sp = os.path.join(d, stale)
        if os.path.exists(sp):
            os.remove(sp)

    r = subprocess.run(
        [os.path.join(REPO, "vidkit"), "video-depth-prep", master_tmp,
         "--mask", mask_path, "--fg-mask", fgmask_path, "--out", d,
         "--background-fill", "blur-fill", "--json"],
        capture_output=True, text=True, cwd=REPO)
    print(code, "depth-prep rc", r.returncode)
    if r.returncode != 0:
        print(r.stdout[-2000:], r.stderr[-2000:])
        sys.exit(1)
    # vidkit does not emit fg-mask; keep ours beside the layers (prior layout)
    shutil.copy2(fgmask_path, os.path.join(d, f"{code}-fg-mask.png"))

    # bg: harmonic inpaint, no original detail inside dilated subject+fg hole
    hole = ndimage.binary_dilation((sub > 0.05) | (fg_f > 0.05), iterations=15)
    seed = int(hashlib.md5((code + "-2layer").encode()).hexdigest()[:8], 16)
    filled = fixbg.harmonic(rgb, hole) + fixbg.painterly_texture(hole.shape, hole, seed)
    bg = np.clip(filled, 0, 255).astype(np.uint8)
    bg[~hole] = rgb[~hole]
    Image.fromarray(np.dstack([bg, np.full(hole.shape, 255, np.uint8)]), "RGBA").save(
        os.path.join(d, f"{code}-bg.png"))

    # shifted composite preview bg-12/sub+10/fg+22 + bg alone
    comp = shift_edge(bg.astype(np.float32), -12)
    for suf, dx in [("subject", 10), ("fg", 22)]:
        layer = np.array(Image.open(os.path.join(d, f"{code}-{suf}.png"))
                         .convert("RGBA")).astype(np.float32)
        layer = shift_edge(layer, dx)
        a = layer[:, :, 3:4] / 255.0
        comp = comp * (1 - a) + layer[:, :, :3] * a
    comp_img = Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8))
    comp_img.crop((60, 30, w - 60, h - 30)).resize((960, 518)).save(
        os.path.join(d, f"{code}-preview-shift.jpg"), quality=88)
    Image.fromarray(bg).resize((960, 540)).save(
        os.path.join(d, f"{code}-bg-alone.jpg"), quality=88)

    rec = dict(code=code, src=src, size=f"{w}x{h}",
               sub_cov=round(float((sub > 0.5).mean()), 3),
               fg_cov=round(float((fg_f > 0.5).mean()), 3),
               hole_cov=round(float(hole.mean()), 3))
    results.append(rec)
    print(rec, flush=True)

# contact sheets: shifted composites + bg alone (all five codes; filtered
# runs reuse the existing previews of the codes they did not re-separate)
sheet_codes = [{"code": c} for c, _, _ in H]
for suffix, out_name, label in [
        ("preview-shift.jpg", "contact-sheet-epilogue-2layer-shift.jpg",
         "shifted bg-12/sub+10/fg+22"),
        ("bg-alone.jpg", "contact-sheet-epilogue-2layer-bg-alone.jpg", "bg alone")]:
    cols, tw, th = 2, 960, 518
    rows = (len(sheet_codes) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 22)), "white")
    dr = ImageDraw.Draw(sheet)
    for i, e in enumerate(sheet_codes):
        im = Image.open(os.path.join(OUT, e["code"], f"{e['code']}-{suffix}")).convert("RGB")
        im = im.resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 22)
        dr.text((x + 6, y + 5), f"{e['code']} {label}", fill="black")
        sheet.paste(im, (x, y + 22))
    sheet.save(os.path.join(OUT, out_name), quality=88)

report_path = os.path.join(OUT, "epilogue-2layer-separate-report.json")
if only and os.path.exists(report_path):  # merge, keep untouched codes' rows
    merged = {e["code"]: e for e in json.load(open(report_path))}
    merged.update({e["code"]: e for e in results})
    results = [merged[c] for c, _, _ in H if c in merged]
json.dump(results, open(report_path, "w"), ensure_ascii=False, indent=1)
print("ALL DONE", len(results))
