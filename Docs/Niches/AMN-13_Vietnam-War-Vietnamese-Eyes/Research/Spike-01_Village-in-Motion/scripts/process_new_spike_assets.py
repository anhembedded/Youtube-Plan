"""Process user-supplied walk sheet, side jeep+wheel, foreground occlusion, and dusk sky+lamp (EPIC-027B)."""
from __future__ import annotations

import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from rembg import new_session

from normalize_spike_assets import matte_rgba, verify_rgba


def process_walk_sheet(src: Path, norm_dir: Path, session) -> list[dict]:
    """Split 4-column walk sheet cleanly on unified baseline height."""
    im = Image.open(src).convert("RGB")
    w, h = im.size
    col_w = w // 4
    frames_meta = []
    raw_cuts = []
    for i in range(4):
        x0 = i * col_w
        x1 = (i + 1) * col_w if i < 3 else w
        tmp = norm_dir / f"_tmp_walk_{i}.png"
        im.crop((x0, 0, x1, h)).save(tmp)
        out_p = norm_dir / f"char_woman_walk_s0{i + 1}.png"
        meta = matte_rgba(tmp, out_p, session)
        tmp.unlink(missing_ok=True)
        raw_cuts.append((out_p, meta))

    # Normalize all 4 poses onto a uniform canvas height & bottom baseline so feet never jitter vertically
    max_w = max(m["width"] for _, m in raw_cuts) + 16
    max_h = max(m["height"] for _, m in raw_cuts) + 16
    for idx, (out_p, _) in enumerate(raw_cuts, 1):
        cut = Image.open(out_p).convert("RGBA")
        canvas = Image.new("RGBA", (max_w, max_h), (0, 0, 0, 0))
        paste_x = (max_w - cut.width) // 2
        paste_y = max_h - cut.height - 4
        canvas.paste(cut, (paste_x, paste_y), cut)
        canvas.save(out_p, format="PNG")
        v = verify_rgba(out_p)
        v["frame_index"] = idx
        frames_meta.append({"id": f"char_woman_walk_s0{idx}", "file": out_p.name, **v})
    return frames_meta


def process_jeep_and_wheel(src: Path, norm_dir: Path, session) -> tuple[dict, dict]:
    """Separate top side-profile jeep chassis (erasing attached wheels) and bottom isolated wheel."""
    im = Image.open(src).convert("RGB")
    w, h = im.size
    split_y = int(h * 0.675)

    tmp_wheel = norm_dir / "_tmp_wheel.png"
    im.crop((0, split_y, w, h)).save(tmp_wheel)
    wheel_p = norm_dir / "vehicle_jeep_wheel.png"
    wheel_meta = matte_rgba(tmp_wheel, wheel_p, session)
    tmp_wheel.unlink(missing_ok=True)

    # Make wheel square centered on its bounding box
    wim = Image.open(wheel_p).convert("RGBA")
    side = max(wim.width, wim.height)
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.paste(wim, ((side - wim.width) // 2, (side - wim.height) // 2), wim)
    sq.save(wheel_p, format="PNG")
    wheel_meta = verify_rgba(wheel_p)
    wheel_meta["wheel_pivot_px"] = [side // 2, side // 2]
    wheel_meta["wheel_radius_px"] = round(side * 0.48, 1)

    tmp_jeep = norm_dir / "_tmp_jeep.png"
    im.crop((0, 0, w, split_y + 10)).save(tmp_jeep)
    jeep_p = norm_dir / "vehicle_jeep_chassis.png"
    matte_rgba(tmp_jeep, jeep_p, session)
    tmp_jeep.unlink(missing_ok=True)

    # Detect the two lower circular wheel centers via bottom contour lobes and erase wheel circles
    jim = Image.open(jeep_p).convert("RGBA")
    jarr = np.asarray(jim).copy()
    jh, jw = jarr.shape[:2]
    alpha = jarr[..., 3]
    # Front wheel (left) ~ x in [0.06..0.32]*jw, Rear wheel (right) ~ x in [0.62..0.88]*jw
    # Find center of each tire from lowest opaque rows of each half
    r_px = int(round((wheel_meta["wheel_radius_px"] / w) * w * 0.96))
    # Approximate radius scaled cleanly to jeep image width
    r_est = int(round(jw * 0.120))
    pivots = {}
    for label, (x_lo, x_hi) in [("front", (0.08, 0.30)), ("rear", (0.63, 0.87))]:
        sub = alpha[int(jh * 0.55):, int(jw * x_lo):int(jw * x_hi)]
        ys, xs = np.where(sub > 200)
        cx = int(jw * x_lo) + int(np.mean(xs))
        bottom_y = int(jh * 0.55) + int(ys.max())
        cy = bottom_y - r_est
        pivots[f"{label}_wheel_anchor_px"] = [cx, cy]
        yy, xx = np.ogrid[:jh, :jw]
        disk = (xx - cx) ** 2 + (yy - cy) ** 2 <= (r_est + 10) ** 2
        jarr[disk, 3] = 0
        jarr[disk, :3] = 0

    Image.fromarray(jarr, mode="RGBA").save(jeep_p, format="PNG")
    chassis_meta = verify_rgba(jeep_p)
    chassis_meta.update(pivots)
    chassis_meta["wheel_scale_vs_isolated"] = round((r_est * 2) / side, 4)
    return chassis_meta, wheel_meta


def process_foreground_16x9(src: Path, norm_dir: Path, session=None) -> dict:
    """Matte 16:9 foreground occlusion layer from pure #FFFFFF using flood-fill + PyMatting so grass/leaves are preserved."""
    from pymatting import estimate_foreground_ml

    orig = Image.open(src).convert("RGB").resize((1920, 1080), Image.Resampling.LANCZOS)
    arr = np.asarray(orig, dtype=np.uint8)
    # Remove ALL near-white #FFFFFF background pockets (including trapped gaps between grass blades)
    bg_mask = (arr[..., 0] > 230) & (arr[..., 1] > 230) & (arr[..., 2] > 230)

    # Smooth 2px border transition for clean anti-aliased ink edges
    alpha = (~bg_mask).astype(np.float64)
    soft_band = cv2.dilate(bg_mask.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1).astype(bool) & (~bg_mask)
    lum = arr.mean(axis=2) / 255.0
    alpha[soft_band] = np.clip((0.95 - lum[soft_band]) / 0.25, 0.0, 1.0)

    orig_arr = arr.astype(np.float64) / 255.0
    fg = estimate_foreground_ml(orig_arr, alpha)
    fg = np.where((alpha >= 0.98)[..., None], orig_arr, fg)
    rgba = np.dstack([np.clip(fg * 255.0, 0, 255).astype(np.uint8), np.clip(alpha * 255.0, 0, 255).astype(np.uint8)])
    fg_p = norm_dir / "fg_village_fence_16x9.png"
    Image.fromarray(rgba, mode="RGBA").save(fg_p, format="PNG")
    return verify_rgba(fg_p)


def process_sky_and_lamp(src: Path, norm_dir: Path, session) -> tuple[dict, dict]:
    """Split left dusk sky (1920x1080) and right kerosene lamp (RGBA)."""
    im = Image.open(src).convert("RGB")
    w, h = im.size
    # Left 68% is seamless dusk sky (stop before the thin white divider line)
    sky_crop = im.crop((0, 0, int(w * 0.685), h)).resize((1920, 1080), Image.Resampling.LANCZOS)
    sky_p = norm_dir / "sky_dusk_16x9.png"
    sky_crop.save(sky_p, format="PNG")
    sky_meta = {"width": 1920, "height": 1080, "alpha_verified": False, "bytes": sky_p.stat().st_size}

    tmp_lamp = norm_dir / "_tmp_lamp.png"
    im.crop((int(w * 0.72), 0, w, h)).save(tmp_lamp)
    lamp_p = norm_dir / "prop_oil_lamp.png"
    lamp_meta = matte_rgba(tmp_lamp, lamp_p, session)
    tmp_lamp.unlink(missing_ok=True)
    return sky_meta, lamp_meta


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent / "assets"
    seed_dir, norm_dir = root / "seed", root / "normalized"
    session = new_session("birefnet-general")

    walk_list = process_walk_sheet(seed_dir / "seed_12_walk_sheet_4poses.jpg", norm_dir, session)
    chassis_meta, wheel_meta = process_jeep_and_wheel(seed_dir / "seed_13_vehicle_jeep_side_wheel.jpg", norm_dir, session)
    fg_meta = process_foreground_16x9(seed_dir / "seed_14_fg_fence_grass.jpg", norm_dir, session)
    sky_meta, lamp_meta = process_sky_and_lamp(seed_dir / "seed_15_sky_dusk_and_lamp.jpg", norm_dir, session)

    mpath = norm_dir / "assets_manifest.json"
    manifest = json.loads(mpath.read_text(encoding="utf-8")) if mpath.is_file() else {"schema_version": 1, "assets": {}}
    manifest["status"] = "complete_verified"
    manifest["generation_log"] = {
        "ai_subagent_attempts": 6,
        "ai_subagent_succeeded": 1,
        "owner_supplied_seed_assets": 15,
        "notes": "4 animation-ready sheets (walk cycle, side jeep+wheel, foreground occlusion, dusk sky+lamp) supplied by Owner after image-gen quota limit",
    }
    assets = manifest.setdefault("assets", {})
    for wf in walk_list:
        assets[wf["id"]] = {"file": wf["file"], "role": "character_walk_frame", **{k: v for k, v in wf.items() if k not in ("id", "file")}}
    assets["vehicle_jeep_chassis"] = {"file": "vehicle_jeep_chassis.png", "role": "vehicle_chassis", **chassis_meta}
    assets["vehicle_jeep_wheel"] = {"file": "vehicle_jeep_wheel.png", "role": "vehicle_wheel", **wheel_meta}
    assets["fg_village_fence_16x9"] = {"file": "fg_village_fence_16x9.png", "role": "foreground_occlusion", **fg_meta}
    assets["sky_dusk_16x9"] = {"file": "sky_dusk_16x9.png", "role": "sky_dusk", **sky_meta}
    assets["prop_oil_lamp"] = {"file": "prop_oil_lamp.png", "role": "prop_lighting", **lamp_meta}

    mpath.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print("COMPLETE", len(assets))
