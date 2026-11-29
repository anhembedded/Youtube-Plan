"""Normalize and verify RGBA Spike-01 assets with BiRefNet + PyMatting (EPIC-027B)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from pymatting import estimate_foreground_ml
from rembg import new_session, remove


def matte_rgba(src_path: Path, dst_path: Path, session, preserve_core: bool = True) -> dict:
    """Extract clean straight RGBA cutout using BiRefNet + PyMatting foreground estimation."""
    orig = Image.open(src_path).convert("RGB")
    raw_cut = remove(orig, session=session)
    orig_arr = np.asarray(orig, dtype=np.float64) / 255.0
    alpha = np.asarray(raw_cut.getchannel("A"), dtype=np.float64) / 255.0

    # Clean tiny noise specks in background and core
    alpha = np.where(alpha < 0.04, 0.0, alpha)
    alpha = np.where(alpha > 0.96, 1.0, alpha)

    fg = estimate_foreground_ml(orig_arr, alpha)
    if preserve_core:
        core_mask = (alpha >= 0.98)[..., None]
        fg = np.where(core_mask, orig_arr, fg)

    rgba = np.dstack([
        np.clip(fg * 255.0, 0, 255).astype(np.uint8),
        np.clip(alpha * 255.0, 0, 255).astype(np.uint8),
    ])
    out_img = Image.fromarray(rgba, mode="RGBA")
    bbox = out_img.getbbox()
    if bbox:
        pad = 8
        x0 = max(0, bbox[0] - pad)
        y0 = max(0, bbox[1] - pad)
        x1 = min(out_img.width, bbox[2] + pad)
        y1 = min(out_img.height, bbox[3] + pad)
        out_img = out_img.crop((x0, y0, x1, y1))

    dst_path.parent.mkdir(parents=True, exist_ok=True)
    out_img.save(dst_path, format="PNG")
    return verify_rgba(dst_path)


def verify_rgba(png_path: Path) -> dict:
    """Verify real RGBA transparency and compute non-empty coverage + bottom anchor."""
    img = Image.open(png_path)
    if img.mode != "RGBA":
        raise ValueError(f"{png_path.name}: expected RGBA, got {img.mode}")
    arr = np.asarray(img)
    alpha = arr[..., 3]
    min_a, max_a = int(alpha.min()), int(alpha.max())
    if min_a != 0 or max_a == 0:
        raise ValueError(f"{png_path.name}: invalid alpha range [{min_a}, {max_a}]")
    opaque = alpha > 25
    ys, xs = np.where(opaque)
    coverage = float(opaque.mean())
    bottom_y = int(ys.max()) if len(ys) else img.height - 1
    bottom_xs = xs[ys >= bottom_y - 4] if len(ys) else np.array([img.width // 2])
    anchor_x = int(np.median(bottom_xs))
    return {
        "width": img.width,
        "height": img.height,
        "alpha_verified": True,
        "min_alpha": min_a,
        "max_alpha": max_a,
        "alpha_coverage": round(coverage, 4),
        "bottom_anchor_px": [anchor_x, bottom_y],
        "bottom_anchor_norm": [round(anchor_x / img.width, 4), round(bottom_y / img.height, 4)],
        "bytes": png_path.stat().st_size,
    }


def make_16x9_layer(src_path: Path, dst_path: Path, crop_box: tuple[float, float, float, float] | None = None) -> dict:
    """Resize/convert full 16:9 background or sky layer to 1920x1080 PNG."""
    img = Image.open(src_path).convert("RGBA")
    if crop_box is not None:
        w, h = img.size
        img = img.crop((int(crop_box[0] * w), int(crop_box[1] * h), int(crop_box[2] * w), int(crop_box[3] * h)))
    out = img.resize((1920, 1080), Image.Resampling.LANCZOS)
    dst_path.parent.mkdir(parents=True, exist_ok=True)
    out.save(dst_path, format="PNG")
    return {"width": out.width, "height": out.height, "alpha_verified": False, "bytes": dst_path.stat().st_size}


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent / "assets"
    seed_dir, norm_dir = root / "seed", root / "normalized"
    if "--verify-only" in sys.argv:
        for p in sorted(norm_dir.glob("*.png")):
            if p.name.startswith("bg_") or p.name.startswith("sky_"):
                im = Image.open(p)
                print(p.name, im.size, im.mode)
            else:
                print(p.name, verify_rgba(p))
        sys.exit(0)

    session = new_session("birefnet-general")
    results = {}
    results["bg_village_16x9"] = make_16x9_layer(seed_dir / "seed_02_bg_village-dirt-road-sunset.jpg", norm_dir / "bg_village_16x9.png")
    results["prop_stilt_huts"] = matte_rgba(seed_dir / "seed_04_prop_stilt-huts-cluster.jpg", norm_dir / "prop_stilt_huts.png", session)
    results["char_woman_walk_f01"] = matte_rgba(seed_dir / "seed_06_char_woman-walking-basket-right.jpg", norm_dir / "char_woman_walk_f01.png", session)
    results["char_woman_buckets_idle"] = matte_rgba(seed_dir / "seed_08_char_woman-walking-buckets-left.jpg", norm_dir / "char_woman_buckets_idle.png", session)
    results["veg_coconut_palm"] = matte_rgba(seed_dir / "seed_11_veg_coconut-palm-banana.jpg", norm_dir / "veg_coconut_palm.png", session)
    print(json.dumps(results, indent=2))
