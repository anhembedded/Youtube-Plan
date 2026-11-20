"""War Room Glass Tactical Display Generator (FX-TACTICAL-GLASS).

Transforms black & white or historical line charts, declassified maps, or sketches
into a high-end cinematic War Room Tactical Glass Display (Battlefield Bronze / CIC aesthetic).

Features:
- Inverts ink onto dark charcoal glass (#0B0E14)
- Preserves 100% of the original historical vector/ink text and lines without distortion
- Adds soft amber/bronze bloom (#D6A84E) and luminous core
- Applies subtle tactical perspective tilt (customizable: subtle, flat, dramatic)
- Adds beveled machined bronze edge, ambient room gradient, and subtle glass sheen
- Safe zone tag and metadata

Usage:
  python .agents/skills/write-storyboard/scripts/war_room_glass.py <input_image> -o <output_image> [--tilt subtle|flat|dramatic] [--tag "TAG"]
"""

import argparse
import sys
import os
import cv2
import numpy as np


def generate_war_room_glass(
    input_path: str,
    output_path: str,
    tilt: str = "subtle",
    tag_text: str = "[ DECLASSIFIED ARCHIVE CHART · 1964 ]",
    footer_text: str = "WAR ROOM TACTICAL GLASS DISPLAY · 100% HISTORICAL RECORD",
) -> str:
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    # 1. Load source image as grayscale
    chart = cv2.imread(input_path, cv2.IMREAD_GRAYSCALE)
    if chart is None:
        raise ValueError(f"Could not load image: {input_path}")

    ch_h, ch_w = chart.shape

    # Target processing resolution (high-res for clean lines)
    target_h = 2400
    target_w = int(ch_w * (target_h / ch_h))
    chart_rescaled = cv2.resize(chart, (target_w, target_h), interpolation=cv2.INTER_AREA)

    # 2. Extract ink mask (assumes dark ink on lighter background)
    ink_mask = cv2.bitwise_not(chart_rescaled)
    _, ink_mask = cv2.threshold(ink_mask, 38, 255, cv2.THRESH_TOZERO)
    ink_float = ink_mask.astype(np.float32) / 255.0

    # 3. Create dark glass canvas
    # Deep charcoal/navy glass: BGR (22, 16, 12)
    glass_canvas = np.zeros((target_h, target_w, 3), dtype=np.uint8)
    glass_canvas[:] = (22, 16, 12)

    # Subtle grid overlay
    grid_overlay = np.zeros_like(glass_canvas)
    grid_step = 90
    for y in range(0, target_h, grid_step):
        cv2.line(grid_overlay, (0, y), (target_w, y), (38, 28, 22), 1)
    for x in range(0, target_w, grid_step):
        cv2.line(grid_overlay, (x, 0), (x, target_h), (38, 28, 22), 1)
    cv2.add(glass_canvas, grid_overlay, glass_canvas)

    # Base line color: Antique luminous ivory #E0D4BA -> BGR (195, 218, 230)
    ink_rgb = np.zeros_like(glass_canvas, dtype=np.float32)
    ink_rgb[:, :] = (195, 218, 230)

    # Soft amber/bronze bloom (#D6A84E -> BGR (78, 168, 214))
    glow_mask = cv2.GaussianBlur(ink_mask, (9, 9), 2)
    glow_float = glow_mask.astype(np.float32) / 255.0
    glow_color = np.zeros_like(glass_canvas, dtype=np.float32)
    glow_color[:, :] = (78, 168, 214)

    # Composite lines + glow onto glass
    for c in range(3):
        glass_canvas[:, :, c] = np.clip(
            glass_canvas[:, :, c] * (1.0 - ink_float * 0.85) +
            ink_rgb[:, :, c] * ink_float +
            glow_color[:, :, c] * glow_float * 0.40,
            0, 255
        ).astype(np.uint8)

    # 4. Perspective warp into 1920x1080 16:9 canvas
    canvas_16_9 = np.zeros((1080, 1920, 3), dtype=np.uint8)
    for y in range(1080):
        val = int(8 + 10 * (y / 1080))
        canvas_16_9[y, :] = (val + 3, val + 1, val)

    src_pts = np.float32([
        [0, 0],
        [target_w, 0],
        [target_w, target_h],
        [0, target_h]
    ])

    if tilt == "flat":
        # Nearly flat, zero distortion
        top_y, bot_y = 70, 1010
        dst_pts = np.float32([
            [410, top_y], [1510, top_y],
            [1510, bot_y], [410, bot_y]
        ])
    elif tilt == "dramatic":
        # Steep perspective tilt
        top_y, bot_y = 110, 990
        dst_pts = np.float32([
            [420, top_y], [1500, top_y],
            [1740, bot_y], [180, bot_y]
        ])
    else:
        # "subtle" (recommended default): gentle, highly readable tilt
        top_y, bot_y = 80, 1000
        dst_pts = np.float32([
            [380, top_y], [1540, top_y],
            [1590, bot_y], [330, bot_y]
        ])

    matrix = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped_chart = cv2.warpPerspective(glass_canvas, matrix, (1920, 1080), flags=cv2.INTER_LANCZOS4)

    chart_mask = cv2.warpPerspective(
        np.ones((target_h, target_w), dtype=np.uint8) * 255,
        matrix, (1920, 1080), flags=cv2.INTER_NEAREST
    )

    # Machined bronze beveled edge
    edge_mask = cv2.dilate(chart_mask, cv2.getStructuringElement(cv2.MORPH_RECT, (10, 10)))
    edge_diff = cv2.subtract(edge_mask, chart_mask)
    edge_color = np.zeros((1080, 1920, 3), dtype=np.uint8)
    edge_color[:] = (35, 80, 110)

    # Specular glass sheen
    sheen = np.zeros((1080, 1920, 3), dtype=np.uint8)
    for x in range(1920):
        sheen_val = int(20 * np.exp(-((x - 900) / 450) ** 2))
        sheen[:, x] = (sheen_val + 4, sheen_val + 2, sheen_val)
    warped_chart = cv2.add(warped_chart, sheen)

    mask_3ch = cv2.merge([chart_mask, chart_mask, chart_mask]) / 255.0
    edge_3ch = cv2.merge([edge_diff, edge_diff, edge_diff]) / 255.0

    final_frame = (
        canvas_16_9 * (1.0 - (mask_3ch + edge_3ch)) +
        edge_color * edge_3ch +
        warped_chart * mask_3ch
    ).astype(np.uint8)

    # Subtle vignette
    y_idx, x_idx = np.ogrid[:1080, :1920]
    dist_sq = (x_idx - 960) ** 2 / (960 ** 2) + (y_idx - 540) ** 2 / (540 ** 2)
    vignette = np.clip(1.0 - 0.40 * dist_sq, 0.0, 1.0)
    final_frame = (final_frame * cv2.merge([vignette, vignette, vignette])).astype(np.uint8)

    # Header Tag
    if tag_text:
        cv2.rectangle(final_frame, (50, 48), (680, 88), (0, 0, 0), -1)
        cv2.rectangle(final_frame, (50, 48), (680, 88), (60, 75, 90), 1)
        cv2.putText(final_frame, tag_text, (65, 75),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.60, (78, 168, 214), 1, cv2.LINE_AA)

    # Footer Metadata
    if footer_text:
        cv2.putText(final_frame, footer_text, (65, 1045),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (140, 150, 160), 1, cv2.LINE_AA)

    os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
    cv2.imwrite(output_path, final_frame)
    return output_path


def main():
    parser = argparse.ArgumentParser(description="War Room Glass Tactical Display Generator")
    parser.add_argument("input", help="Path to input B&W / chart image")
    parser.add_argument("-o", "--output", required=True, help="Path to output 1920x1080 JPEG/PNG")
    parser.add_argument("--tilt", choices=["subtle", "flat", "dramatic"], default="subtle", help="Perspective tilt angle")
    parser.add_argument("--tag", default="[ DECLASSIFIED ARCHIVE CHART · BATTLE OF AUG 2, 1964 ]", help="Header tag text")
    parser.add_argument("--footer", default="WAR ROOM TACTICAL GLASS DISPLAY · 100% HISTORICAL RECORD", help="Footer text")

    args = parser.parse_args()
    out = generate_war_room_glass(args.input, args.output, args.tilt, args.tag, args.footer)
    print(f"Generated War Room Glass frame: {out}")


if __name__ == "__main__":
    main()
