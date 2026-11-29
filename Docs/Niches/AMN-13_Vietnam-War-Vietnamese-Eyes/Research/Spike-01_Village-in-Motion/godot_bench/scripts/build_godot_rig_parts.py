"""Extract overlapping Skeleton2D-ready RGBA rig parts from VA-11_char_woman_walk_s01.png.

Outputs full-canvas 269x480 RGBA layers (matching original pivot geometry)
into godot_bench/assets/woman_rig/ plus a scratch sanity sheet.
"""
from __future__ import annotations

import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SRC_PNG = ROOT.parent / "produce" / "VP-901_vi" / "images" / "VA-11_char_woman_walk_s01.png"
OUT_DIR = ROOT / "assets" / "woman_rig"
OUT_DIR.mkdir(parents=True, exist_ok=True)


def _poly_mask(w: int, h: int, pts: list[tuple[int, int]]) -> np.ndarray:
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon(pts, fill=255)
    return np.asarray(m, dtype=np.uint8) > 0


def main() -> None:
    src = Image.open(SRC_PNG).convert("RGBA")
    arr = np.asarray(src).copy()
    h, w = arr.shape[:2]
    assert (w, h) == (269, 480)

    # 1. Head + non la (neck pivot ~ (148, 96))
    m_head = _poly_mask(w, h, [(70, 0), (225, 0), (225, 92), (175, 102), (146, 108), (118, 98), (70, 95)])

    # 2. Front arm (left arm swinging forward, shoulder pivot ~ (162, 134))
    m_arm_front = _poly_mask(w, h, [
        (158, 122), (182, 122), (206, 185), (242, 226), (255, 250),
        (232, 272), (208, 250), (172, 206), (156, 165),
    ])

    # 3. Back arm + basket (shoulder pivot ~ (120, 132), strictly exclude trouser behind basket)
    m_arm_basket = _poly_mask(w, h, [
        (98, 114), (138, 116), (132, 185), (118, 232), (112, 268),
        (124, 300), (121, 368), (12, 368), (12, 285), (66, 252), (82, 202),
    ])

    # 4. Torso shirt (hip pivot ~ (146, 254)): preserve shirt back behind basket arm, exclude front forearm
    m_torso_raw = _poly_mask(w, h, [
        (114, 92), (178, 92), (186, 155), (186, 215), (180, 264), (108, 264), (104, 195),
    ])
    m_torso = m_torso_raw & (~m_arm_front)

    # 5. Back leg (hip ~ (136, 255), knee ~ (108, 345), ankle ~ (72, 442))
    m_leg_back = _poly_mask(w, h, [
        (106, 245), (154, 245), (144, 330), (114, 415), (108, 466), (18, 466), (18, 412), (48, 372), (82, 310),
    ]) & (~m_arm_basket)

    # 6. Front leg (hip ~ (154, 252), knee ~ (175, 344), ankle ~ (224, 434))
    m_leg_front = _poly_mask(w, h, [
        (126, 245), (192, 245), (204, 325), (234, 404), (268, 424), (268, 474), (192, 474), (168, 418), (136, 338),
    ])

    parts = {
        "head": m_head,
        "torso": m_torso,
        "arm_front": m_arm_front,
        "arm_basket": m_arm_basket,
        "leg_back": m_leg_back,
        "leg_front": m_leg_front,
    }

    # Slanted trouser occlusion behind basket along true leg angle (no horizontal seam & no square overhang)
    arr_leg_back = np.where(m_leg_back[:, :, None], arr, 0)
    fill_trouser = _poly_mask(w, h, [(112, 250), (144, 250), (106, 392), (50, 392), (88, 295)])
    need_fill = fill_trouser & (arr_leg_back[:, :, 3] == 0)
    arr_leg_back[need_fill] = np.array([72, 56, 46, 255], dtype=np.uint8)

    meta = {
        "source": str(SRC_PNG.name),
        "canvas_size": [w, h],
        "foot_bottom_y": 465,
        "pivots_px": {
            "hip": [146, 255],
            "torso_top": [148, 102],
            "head": [148, 96],
            "arm_front_shoulder": [165, 134],
            "arm_basket_shoulder": [118, 132],
            "leg_front_hip": [154, 255],
            "leg_front_knee": [176, 344],
            "leg_front_ankle": [224, 434],
            "leg_back_hip": [134, 258],
            "leg_back_knee": [108, 348],
            "leg_back_ankle": [70, 440],
        },
        "parts": {},
    }

    for name, mask in parts.items():
        if name == "leg_back":
            out_arr = arr_leg_back
        else:
            out_arr = np.where(mask[:, :, None], arr, 0).astype(np.uint8)
        out_path = OUT_DIR / f"{name}.png"
        Image.fromarray(out_arr, "RGBA").save(out_path)
        ys, xs = np.where(out_arr[:, :, 3] > 10)
        meta["parts"][name] = {
            "file": out_path.name,
            "bbox": [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())] if len(xs) else [0, 0, 0, 0],
        }

    (OUT_DIR / "rig_meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")

    # Build side-by-side contact sheet verifying every extracted piece
    sheet = Image.new("RGBA", (w * 7, h), (242, 238, 228, 255))
    order = ["leg_back", "leg_front", "torso", "head", "arm_basket", "arm_front"]
    for i, name in enumerate(order):
        p_im = Image.open(OUT_DIR / f"{name}.png")
        sheet.alpha_composite(p_im, (i * w, 0))
    # Composite neutral stacked check in slot 7
    comp = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for name in ["arm_front", "leg_back", "leg_front", "torso", "head", "arm_basket"]:
        comp.alpha_composite(Image.open(OUT_DIR / f"{name}.png"))
    sheet.alpha_composite(comp, (6 * w, 0))
    d = ImageDraw.Draw(sheet)
    for i, label in enumerate(order + ["reconstructed"]):
        d.text((i * w + 8, 8), label, fill=(20, 20, 20, 255))
    scratch = Path(r"C:\Users\hoang\.gemini\antigravity\brain\b592c028-2972-4278-8b05-5fe44f15be86\scratch\rig_parts_sheet.png")
    sheet.save(scratch)
    print("RIG_PARTS_OK:", len(parts))


if __name__ == "__main__":
    main()
