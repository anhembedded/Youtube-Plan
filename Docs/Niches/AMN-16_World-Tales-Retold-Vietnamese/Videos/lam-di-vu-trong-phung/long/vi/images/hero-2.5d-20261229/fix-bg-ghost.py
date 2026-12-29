#!/usr/bin/env python3
"""Fix bg ghost 17 hero 2.5D: strong harmonic inpaint of bg only.

Root cause of ghost: producer-separate.py fill_bg() added back
0.3 * high-pass of the ORIGINAL image inside the hole, re-injecting
eyes/face/lace detail into the background plate.

This fix never uses original pixels inside the dilated subject+fg mask:
multigrid Laplace (harmonic) fill from boundary colours only, plus
synthetic multi-scale painterly blotch/grain (random, seeded per code)
inside the hole to break the flat fog silhouette. Outside the hole the
original pixels are kept byte-identical. Subject/fg layers untouched.
"""
import hashlib, json, os, shutil, sys
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage

ROOT = os.path.expanduser(
    "~/workspace/repos/Youtube-Plan/Docs/Niches/AMN-16_World-Tales-Retold-Vietnamese"
    "/Videos/lam-di-vu-trong-phung/long/vi")
OUT = os.path.join(ROOT, "images/hero-2.5d-20261229")
BACKUP = os.path.join(OUT, "_backup-ghost-v1")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def resize_rgb(a, w, h):
    return np.array(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
                    .resize((w, h), Image.BILINEAR)).astype(np.float32)


def resize_mask(m, w, h):
    return np.array(Image.fromarray((m * 255).astype(np.uint8))
                    .resize((w, h), Image.BILINEAR)) > 25


def harmonic(rgb, hole):
    H, W = hole.shape
    cur = None
    for s, iters in [(32, 500), (16, 350), (8, 220), (4, 140), (2, 80), (1, 50)]:
        w, h = max(8, W // s), max(8, H // s)
        small = resize_rgb(rgb, w, h) if s > 1 else rgb.astype(np.float32)
        m = resize_mask(hole, w, h) if s > 1 else hole
        if cur is None:
            cur = np.empty_like(small)
            cur[:] = small[~m].mean(axis=0)
            cur[~m] = small[~m]
        else:
            cur = resize_rgb(cur, w, h)
            cur[~m] = small[~m]
        for _ in range(iters):
            b = ndimage.uniform_filter(cur, size=(5, 5, 1), mode="nearest")
            cur[m] = b[m]
    return cur


def painterly_texture(shape, hole, seed):
    """Synthetic blotch+grain, zero at hole boundary, no source detail."""
    rng = np.random.default_rng(seed)
    dist = ndimage.distance_transform_edt(hole)
    feather = np.clip(dist / 35.0, 0, 1)
    tex = np.zeros(shape + (3,), np.float32)
    for sigma, amp in [(26.0, 5.0), (7.0, 3.2), (1.7, 1.9)]:
        base = ndimage.gaussian_filter(rng.normal(0, 1, shape).astype(np.float32), sigma)
        base /= np.abs(base).mean() + 1e-6
        for c in range(3):
            ch = ndimage.gaussian_filter(rng.normal(0, 1, shape).astype(np.float32), sigma)
            ch /= np.abs(ch).mean() + 1e-6
            tex[:, :, c] += (0.75 * base + 0.45 * ch) * amp
    return tex * feather[:, :, None]


def shift_edge(a, dx):
    """Shift horizontally with edge replication (no wrap)."""
    pad = abs(dx) + 2
    p = np.pad(a, ((0, 0), (pad, pad)) + ((0, 0),) * (a.ndim - 2), mode="edge")
    return p[:, pad + dx: pad + dx + a.shape[1]]


def process(entry):
    code, src = entry["code"], entry["src"]
    d = os.path.join(OUT, code)
    rgb = np.array(Image.open(os.path.join(ROOT, src)).convert("RGB"))
    mask = np.array(Image.open(os.path.join(d, f"{code}-mask.png")))
    fgmask = np.array(Image.open(os.path.join(d, f"{code}-fg-mask.png")))
    hole = ndimage.binary_dilation((mask > 10) | (fgmask > 10), iterations=15)

    before = {s: sha256(os.path.join(d, f"{code}-{s}.png")) for s in ("subject", "fg")}
    os.makedirs(BACKUP, exist_ok=True)
    backup_path = os.path.join(BACKUP, f"{code}-bg-ghost-v1.png")
    if not os.path.exists(backup_path):
        shutil.copy2(os.path.join(d, f"{code}-bg.png"), backup_path)

    seed = int(hashlib.md5(code.encode()).hexdigest()[:8], 16)
    filled = harmonic(rgb, hole) + painterly_texture(hole.shape, hole, seed)
    bg = np.clip(filled, 0, 255).astype(np.uint8)
    bg[~hole] = rgb[~hole]  # outside hole: original pixels exact
    rgba = np.dstack([bg, np.full(hole.shape, 255, np.uint8)])
    Image.fromarray(rgba, "RGBA").save(os.path.join(d, f"{code}-bg.png"))

    # shifted composite preview bg-12/sub+10/fg+22, centre crop
    comp = shift_edge(bg.astype(np.float32), -12)
    for suf, dx in [("subject", 10), ("fg", 22)]:
        layer = np.array(Image.open(os.path.join(d, f"{code}-{suf}.png"))
                         .convert("RGBA")).astype(np.float32)
        layer = shift_edge(layer, dx)
        a = layer[:, :, 3:4] / 255.0
        comp = comp * (1 - a) + layer[:, :, :3] * a
    comp_img = Image.fromarray(np.clip(comp, 0, 255).astype(np.uint8))
    w, h = comp_img.size
    comp_img.crop((60, 30, w - 60, h - 30)).resize((960, 518)).save(
        os.path.join(d, f"{code}-preview-shift-v2.jpg"), quality=88)
    Image.fromarray(bg).resize((960, 540)).save(
        os.path.join(d, f"{code}-bg-alone-v2.jpg"), quality=88)

    after = {s: sha256(os.path.join(d, f"{code}-{s}.png")) for s in ("subject", "fg")}
    return {
        "code": code,
        "hole_cov": round(float(hole.mean()), 3),
        "outside_hole_max_diff_vs_src": int(np.abs(
            bg[~hole].astype(int) - rgb[~hole].astype(int)).max()),
        "subject_fg_unchanged": before == after,
    }


def contact_sheet(entries, suffix, out_name, label):
    cols, tw, th = 3, 640, 360
    rows = (len(entries) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 22)), "white")
    dr = ImageDraw.Draw(sheet)
    for i, e in enumerate(entries):
        code = e["code"]
        im = Image.open(os.path.join(OUT, code, f"{code}-{suffix}")).convert("RGB")
        im = im.resize((tw, th))
        x, y = (i % cols) * tw, (i // cols) * (th + 22)
        dr.text((x + 6, y + 5), f"{code} {label}", fill="black")
        sheet.paste(im, (x, y + 22))
    sheet.save(os.path.join(OUT, out_name), quality=85)


if __name__ == "__main__":
    entries = json.load(open(os.path.join(OUT, "manifest.json")))
    only = set(sys.argv[1:])
    if only:
        entries = [e for e in entries if e["code"] in only]
    with Pool(3) as pool:
        results = pool.map(process, entries)
    for r in results:
        print(r, flush=True)
    if not only:
        contact_sheet(entries, "bg-alone-v2.jpg", "contact-sheet-bg-alone-v2.jpg", "bg alone v2")
        contact_sheet(entries, "preview-shift-v2.jpg", "contact-sheet-shift-v2.jpg",
                      "shifted bg-12/sub+10/fg+22")
        json.dump(results, open(os.path.join(OUT, "fix-bg-ghost-report.json"), "w"),
                  ensure_ascii=False, indent=1)
    print("ALL DONE", len(results))
