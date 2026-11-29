"""Isolate 8 bleed-overlap RGBA modular parts from gen_02_woman_skeleton2d_sheet.jpg.

Uses exterior white flood-fill + anti-aliased edge feathering so interior highlights
(white shirt highlights / basket straw / skin) stay 100% opaque while eliminating
exterior white halo. Outputs normalized PNGs into godot_bench/assets/woman_rig_v2/.
"""
from __future__ import annotations

import json
from collections import deque
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SRC_JPG = ROOT.parent / "assets" / "seed" / "gen_02_woman_skeleton2d_sheet.jpg"
OUT_DIR = ROOT / "assets" / "woman_rig_v2"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def _exterior_alpha_mask(rgb: np.ndarray, white_thresh: int = 240) -> np.ndarray:
    h, w = rgb.shape[:2]
    is_bright = (rgb[:, :, 0] >= white_thresh) & (rgb[:, :, 1] >= white_thresh) & (rgb[:, :, 2] >= white_thresh)
    visited = np.zeros((h, w), dtype=bool)
    q: deque[tuple[int, int]] = deque()
    for x in range(w):
        if is_bright[0, x]:
            visited[0, x] = True
            q.append((0, x))
        if is_bright[h - 1, x] and not visited[h - 1, x]:
            visited[h - 1, x] = True
            q.append((h - 1, x))
    for y in range(h):
        if is_bright[y, 0] and not visited[y, 0]:
            visited[y, 0] = True
            q.append((y, 0))
        if is_bright[y, w - 1] and not visited[y, w - 1]:
            visited[y, w - 1] = True
            q.append((y, w - 1))
    while q:
        cy, cx = q.popleft()
        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ny, nx = cy + dy, cx + dx
            if 0 <= ny < h and 0 <= nx < w and not visited[ny, nx] and is_bright[ny, nx]:
                visited[ny, nx] = True
                q.append((ny, nx))
    alpha = np.where(visited, 0, 255).astype(np.uint8)
    # Soft de-fringe 1px border touching exterior white
    ext = visited
    border = (
        np.roll(ext, 1, axis=0) | np.roll(ext, -1, axis=0) |
        np.roll(ext, 1, axis=1) | np.roll(ext, -1, axis=1)
    ) & (~ext)
    lum = rgb.mean(axis=2)
    defringe = border & (lum > 205)
    alpha[defringe] = np.clip((245 - lum[defringe]) * (255.0 / 40.0), 0, 255).astype(np.uint8)
    return alpha


def main() -> None:
    im = Image.open(SRC_JPG).convert("RGB")
    rgb = np.asarray(im)
    h, w = rgb.shape[:2]
    alpha = _exterior_alpha_mask(rgb)
    rgba = np.dstack([rgb, alpha])

    # Connected components via scipy-free BFS on non-transparent bounding clusters
    fg = alpha > 20
    def largest_cc_mask(a: np.ndarray) -> np.ndarray:
        """Keep only the largest connected foreground component to avoid stray slivers."""
        fg = a > 12
        hh, ww = fg.shape
        seen = np.zeros_like(fg)
        best_pts: list[tuple[int, int]] = []
        for yy in range(hh):
            for xx in range(ww):
                if fg[yy, xx] and not seen[yy, xx]:
                    comp = []
                    dq = deque([(yy, xx)])
                    seen[yy, xx] = True
                    while dq:
                        cy, cx = dq.popleft()
                        comp.append((cy, cx))
                        for dy, dx in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                            ny, nx = cy + dy, cx + dx
                            if 0 <= ny < hh and 0 <= nx < ww and fg[ny, nx] and not seen[ny, nx]:
                                seen[ny, nx] = True
                                dq.append((ny, nx))
                    if len(comp) > len(best_pts):
                        best_pts = comp
        out_m = np.zeros_like(fg)
        for cy, cx in best_pts:
            out_m[cy, cx] = True
        return out_m

    # Sheet layout has 8 clean separated regions in percentage boxes (verified white gap at y=0.396)
    regions = {
        "head": (0.00, 0.00, 0.30, 0.396),
        "torso": (0.00, 0.396, 0.30, 1.00),
        "arm_basket": (0.35, 0.08, 0.555, 0.96),
        "arm_front": (0.555, 0.08, 0.71, 0.68),
        "thigh_back": (0.69, 0.02, 0.84, 0.50),
        "thigh_front": (0.83, 0.02, 1.00, 0.50),
        "shin_back": (0.70, 0.50, 0.85, 0.99),
        "shin_front": (0.85, 0.50, 1.00, 0.99),
    }

    def soften_interior_cap_ink(cropped: np.ndarray, top: bool = False, bottom: bool = False) -> np.ndarray:
        """Replace horizontal closing ink outline on rounded joint bleed caps with trouser fabric brown so knee/hip doesn't show a black ring."""
        out = cropped.copy()
        ch, cw = out.shape[:2]
        # Estimate inner dark fabric color around middle of trouser piece
        mid = out[int(ch * 0.45):int(ch * 0.55), int(cw * 0.35):int(cw * 0.65)]
        valid = mid[mid[:, :, 3] > 240][:, :3]
        fab = np.median(valid, axis=0).astype(np.uint8) if len(valid) else np.array([62, 49, 40], dtype=np.uint8)
        dark = (out[:, :, 3] > 180) & (out[:, :, :3].mean(axis=2) < 50)
        xs_grid = np.broadcast_to(np.arange(cw)[None, :], (ch, cw))
        ys_grid = np.broadcast_to(np.arange(ch)[:, None], (ch, cw))
        inner_x = (xs_grid > cw * 0.16) & (xs_grid < cw * 0.84)
        if bottom:
            # Erase circular closing arc near knee bottom cap (bottom 18% inside left/right borders)
            cap = (ys_grid > ch * 0.80) & inner_x & dark
            out[cap, :3] = fab
        if top:
            cap = (ys_grid < ch * 0.18) & inner_x & dark
            out[cap, :3] = fab
        return out

    def clear_basket_handle_hole(cropped: np.ndarray) -> np.ndarray:
        """Punch out the enclosed white background hole inside the curved basket handle arch."""
        out = cropped.copy()
        ch, cw = out.shape[:2]
        # Inside handle arch band y=0.52..0.76*ch, x=0.18..0.82*cw: punch enclosed near-white neutral pixels
        ys_grid = np.broadcast_to(np.arange(ch)[:, None], (ch, cw))
        xs_grid = np.broadcast_to(np.arange(cw)[None, :], (ch, cw))
        roi = (ys_grid > ch * 0.50) & (ys_grid < ch * 0.78) & (xs_grid > cw * 0.16) & (xs_grid < cw * 0.84)
        rgb_part = out[:, :, :3].astype(np.int16)
        bright_white = (rgb_part.min(axis=2) >= 228) & ((rgb_part.max(axis=2) - rgb_part.min(axis=2)) <= 22)
        hole = roi & bright_white & (out[:, :, 3] > 0)
        out[hole, 3] = 0
        # Soft 1px feather around punched handle loop
        lum = rgb_part.mean(axis=2)
        ring = (
            np.roll(hole, 1, axis=0) | np.roll(hole, -1, axis=0) |
            np.roll(hole, 1, axis=1) | np.roll(hole, -1, axis=1)
        ) & (~hole) & (out[:, :, 3] > 0) & (lum > 185)
        out[ring, 3] = np.clip((235 - lum[ring]) * (255.0 / 50.0), 0, 255).astype(np.uint8)
        return out

    parts_meta = {}
    for name, (x0f, y0f, x1f, y1f) in regions.items():
        x0, y0, x1, y1 = int(x0f * w), int(y0f * h), int(x1f * w), int(y1f * h)
        sub = rgba[y0:y1, x0:x1].copy()
        keep = largest_cc_mask(sub[:, :, 3])
        sub[~keep, 3] = 0
        ys, xs = np.where(sub[:, :, 3] > 10)
        assert len(xs) > 100, f"Empty component for {name}"
        px0, py0, px1, py1 = int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1
        cropped = sub[py0:py1, px0:px1]
        if name.startswith("thigh_"):
            cropped = soften_interior_cap_ink(cropped, top=True, bottom=True)
        elif name.startswith("shin_"):
            cropped = soften_interior_cap_ink(cropped, top=True, bottom=False)
        elif name == "arm_basket":
            cropped = clear_basket_handle_hole(cropped)
        out_path = OUT_DIR / f"{name}.png"
        Image.fromarray(cropped, "RGBA").save(out_path)
        cw, ch = cropped.shape[1], cropped.shape[0]
        parts_meta[name] = {"file": out_path.name, "width": cw, "height": ch}

    # Assemble neutral standing & extreme swing check in 900x560 canvas
    t_h = parts_meta["torso"]["height"]
    norm_scale = 205.0 / float(t_h)
    leg_scale = 0.86

    rig_cfg = {
        "source_sheet": SRC_JPG.name,
        "sheet_size": [w, h],
        "base_scale": round(norm_scale, 5),
        "leg_scale_mul": leg_scale,
        "foot_ground_offset_y": 215.0,
        "parts": parts_meta,
    }
    (OUT_DIR / "rig_v2_meta.json").write_text(json.dumps(rig_cfg, indent=2), encoding="utf-8")

    preview = Image.new("RGBA", (900, 560), (242, 238, 228, 255))
    d = ImageDraw.Draw(preview)

    def place(name: str, pivot_norm: tuple[float, float], world_xy: tuple[float, float], angle_deg: float = 0.0, sc_mul: float = 1.0) -> None:
        pim = Image.open(OUT_DIR / f"{name}.png")
        nw = max(1, int(round(pim.width * norm_scale * sc_mul)))
        nh = max(1, int(round(pim.height * norm_scale * sc_mul)))
        pim = pim.resize((nw, nh), Image.Resampling.LANCZOS)
        px, py = pim.width * pivot_norm[0], pim.height * pivot_norm[1]
        if abs(angle_deg) > 0.01:
            rot = pim.rotate(angle_deg, resample=Image.Resampling.BICUBIC, expand=True)
            ocx, ocy = pim.width / 2.0, pim.height / 2.0
            vx, vy = px - ocx, py - ocy
            theta = np.deg2rad(angle_deg)
            rx = vx * np.cos(theta) + vy * np.sin(theta)
            ry = -vx * np.sin(theta) + vy * np.cos(theta)
            npx, npy = rot.width / 2.0 + rx, rot.height / 2.0 + ry
            preview.alpha_composite(rot, (int(round(world_xy[0] - npx)), int(round(world_xy[1] - npy))))
        else:
            preview.alpha_composite(pim, (int(round(world_xy[0] - px)), int(round(world_xy[1] - py))))

    def draw_woman(hx: float, hy: float, leg_a: float, knee_a: float, leg_b: float, knee_b: float, arm_f: float, arm_b: float) -> None:
        # Order: arm_front (far) -> thigh_back -> shin_back -> thigh_front -> shin_front -> head -> torso -> arm_basket
        place("arm_front", (0.36, 0.14), (hx + 6, hy - 110), arm_f)
        # Back leg (shin behind thigh so thigh trouser cleanly covers knee seam)
        kx_b = hx - 4 + np.sin(np.deg2rad(leg_b)) * 92
        ky_b = hy + 18 + np.cos(np.deg2rad(leg_b)) * 92
        place("shin_back", (0.50, 0.16), (kx_b, ky_b), leg_b + knee_b, leg_scale)
        place("thigh_back", (0.50, 0.16), (hx - 4, hy + 18), leg_b, leg_scale)
        # Front leg (shin behind thigh cleanly)
        kx_f = hx + 4 + np.sin(np.deg2rad(leg_a)) * 92
        ky_f = hy + 18 + np.cos(np.deg2rad(leg_a)) * 92
        place("shin_front", (0.50, 0.16), (kx_f, ky_f), leg_a + knee_a, leg_scale)
        place("thigh_front", (0.50, 0.16), (hx + 4, hy + 18), leg_a, leg_scale)
        # Head tucked cleanly inside shirt collar, torso on top of hip balls, basket arm on top
        place("head", (0.58, 0.90), (hx + 5, hy - 134))
        place("torso", (0.56, 0.78), (hx, hy))
        place("arm_basket", (0.48, 0.14), (hx - 6, hy - 110), arm_b)

    draw_woman(220.0, 280.0, 14.0, -8.0, -14.0, -6.0, 8.0, 4.0)
    draw_woman(620.0, 280.0, 24.0, -18.0, -24.0, -12.0, 26.0, -18.0)

    d.text((20, 12), "MODULAR RIG v2 - STRIDE A (CLEAN BLEED)", fill=(20, 20, 20, 255))
    d.text((480, 12), "MODULAR RIG v2 - EXTREME SWING B (NO TORN SEAMS)", fill=(20, 20, 20, 255))
    scratch = Path(r"C:\Users\hoang\.gemini\antigravity\brain\b592c028-2972-4278-8b05-5fe44f15be86\scratch\modular_rig_preview.png")
    preview.save(scratch)
    print("MODULAR_RIG_OK:", {k: (v["width"], v["height"]) for k, v in parts_meta.items()}, "norm_scale=", round(norm_scale, 4))


if __name__ == "__main__":
    main()
