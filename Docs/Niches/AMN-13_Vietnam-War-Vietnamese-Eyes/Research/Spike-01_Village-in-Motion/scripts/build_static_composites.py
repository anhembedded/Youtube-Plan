"""Build 3 static 1920x1080 composite previews from normalized RGBA assets (EPIC-027C)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter


def add_ground_shadow(canvas: Image.Image, cx: int, cy: int, rx: int, ry: int, opacity: int = 95) -> None:
    """Paint a soft illustrative ground contact shadow ellipse onto RGBA canvas."""
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sh)
    d.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=(37, 40, 32, opacity))
    sh = sh.filter(ImageFilter.GaussianBlur(radius=6))
    canvas.alpha_composite(sh)


def paste_scaled(canvas: Image.Image, img_path: Path, scale: float, pos: tuple[int, int], anchor: str = "topleft") -> Image.Image:
    im = Image.open(img_path).convert("RGBA")
    nw, nh = max(1, int(round(im.width * scale))), max(1, int(round(im.height * scale)))
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x, y = pos
    if anchor == "center":
        x -= nw // 2
        y -= nh // 2
    elif anchor == "bottomcenter":
        x -= nw // 2
        y -= nh
    canvas.alpha_composite(im, dest=(x, y))
    return im


def tint_dusk(bg: Image.Image) -> Image.Image:
    """Shift daytime image gently toward cool twilight + preserve warm contrast."""
    rgb = ImageEnhance.Brightness(bg.convert("RGB")).enhance(0.56)
    rgb = ImageEnhance.Color(rgb).enhance(0.75)
    arr = np.asarray(rgb, dtype=np.float32)
    # Cool slate tint (#4d6475)
    arr[..., 0] *= 0.82
    arr[..., 1] *= 0.90
    arr[..., 2] = np.clip(arr[..., 2] * 1.14, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), mode="RGB").convert("RGBA")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    norm = root / "assets" / "normalized"
    prev = root / "preview"
    prev.mkdir(parents=True, exist_ok=True)
    manifest = json.loads((norm / "assets_manifest.json").read_text(encoding="utf-8"))["assets"]

    bg = Image.open(norm / "bg_village_16x9.png").convert("RGBA")
    fg = Image.open(norm / "fg_village_fence_16x9.png").convert("RGBA")

    # 1. Static 01 (0-8s): Village establishing + huts + coconut palm + chimney smoke + foreground
    c1 = bg.copy()
    paste_scaled(c1, norm / "vfx_smoke_plume.png", 0.34, (455, 345))
    paste_scaled(c1, norm / "prop_stilt_huts.png", 0.38, (148, 480))
    paste_scaled(c1, norm / "veg_coconut_palm.png", 0.72, (1320, 120))
    c1.alpha_composite(fg)
    c1.save(prev / "static_01_village.png", format="PNG")

    # 2. Static 02 (8-20s): Moving Jeep (chassis + 2 mounted wheels + dust) + walking woman + foreground occlusion
    c2 = bg.copy()
    paste_scaled(c2, norm / "veg_coconut_palm.png", 0.72, (1320, 120))

    # Mount wheels cleanly onto jeep chassis on the dirt road (not on the rice paddy)
    j_scale = 0.34
    ch_meta = manifest["vehicle_jeep_chassis"]
    jx, jy = 965, 558
    wheel_scale = j_scale * ch_meta["wheel_scale_vs_isolated"]
    add_ground_shadow(c2, jx + int(ch_meta["width"] * j_scale * 0.48), jy + int((ch_meta["front_wheel_anchor_px"][1] + 54) * j_scale), 150, 16, 95)
    paste_scaled(c2, norm / "vfx_dust_puff.png", 0.30, (jx + int(ch_meta["width"] * j_scale * 0.68), jy + int(ch_meta["height"] * j_scale * 0.72)))
    paste_scaled(c2, norm / "vehicle_jeep_chassis.png", j_scale, (jx, jy))
    for ax_key in ("front_wheel_anchor_px", "rear_wheel_anchor_px"):
        ax, ay = ch_meta[ax_key]
        wx = jx + int(round(ax * j_scale))
        wy = jy + int(round(ay * j_scale))
        paste_scaled(c2, norm / "vehicle_jeep_wheel.png", wheel_scale, (wx, wy), anchor="center")

    # Place walking woman on foreground dirt road right
    w_scale = 0.74
    add_ground_shadow(c2, 1345, 932, 68, 15, 95)
    paste_scaled(c2, norm / "char_woman_walk_s01.png", w_scale, (1345, 935), anchor="bottomcenter")
    c2.alpha_composite(fg)
    c2.save(prev / "static_02_motion_layers.png", format="PNG")

    # 3. Static 03 (20-30s): Dusk color shift + blended dusk sky + warm oil lamp glow
    sky_dusk = Image.open(norm / "sky_dusk_16x9.png").convert("RGBA")
    bg_dusk = tint_dusk(bg)
    # Soft vertical blend on upper 44% so dusk sky clouds appear seamlessly above horizon
    mask = Image.new("L", (1920, 1080), 0)
    md = ImageDraw.Draw(mask)
    for y in range(470):
        val = int(round(200 * (1.0 - y / 470.0)))
        md.line((0, y, 1920, y), fill=val)
    c3 = Image.composite(sky_dusk, bg_dusk, mask)
    paste_scaled(c3, norm / "veg_coconut_palm.png", 0.72, (1320, 120))

    # Warm radial glow + kerosene oil lamp near right-side hut porch
    lx, ly = 1615, 640
    glow = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, a in [(220, 35), (140, 65), (75, 110)]:
        gd.ellipse((lx - r, ly - r, lx + r, ly + r), fill=(240, 179, 94, a))
    glow = glow.filter(ImageFilter.GaussianBlur(radius=28))
    c3.alpha_composite(glow)
    paste_scaled(c3, norm / "prop_oil_lamp.png", 0.24, (lx, ly), anchor="center")
    # Keep foreground alpha from original fg
    fg_orig_a = fg.getchannel("A")
    fg_tinted = Image.composite(tint_dusk(fg), Image.new("RGBA", fg.size, (0, 0, 0, 0)), fg_orig_a)
    c3.alpha_composite(fg_tinted)
    c3.save(prev / "static_03_evening_lamp.png", format="PNG")
    print("STATIC_3_DONE")


if __name__ == "__main__":
    main()
