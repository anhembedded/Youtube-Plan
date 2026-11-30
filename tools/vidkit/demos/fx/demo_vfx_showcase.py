"""Generate a showcase MP4 demo of Procedural VFX for VidKit:
1. Tactical PPI Radar Sweep (1964 Naval Radar simulation)
2. Artillery Flash Bursts (Naval cannon fire in dark night)
"""
import math
import os
import subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WIDTH, HEIGHT = 1920, 1080
FPS = 24
DURATION = 8.0
TOTAL_FRAMES = int(FPS * DURATION)
OUT_DIR = "tools/vidkit/demos/fx/frames_tmp"
OUT_VIDEO = "tools/vidkit/demos/fx/DEMO_VFX_1964_showcase.mkv"

os.makedirs(OUT_DIR, exist_ok=True)

# Colors
COLOR_RADAR_BG = (5, 14, 10)
COLOR_GRID = (20, 60, 40)
COLOR_BEAM = (100, 255, 160)
COLOR_BLIP = (180, 255, 200)
COLOR_TEXT = (140, 220, 170)

CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2
RADIUS = 460

print(f"Generating {TOTAL_FRAMES} frames of Procedural VFX...")

for frame_idx in range(TOTAL_FRAMES):
    t = frame_idx / FPS
    img = Image.new("RGBA", (WIDTH, HEIGHT), (10, 12, 16, 255))
    draw = ImageDraw.Draw(img)
    
    if t < 4.0:
        # ==========================================
        # VFX 1: PROCEDURAL TACTICAL RADAR SWEEP
        # ==========================================
        radar_img = Image.new("RGBA", (WIDTH, HEIGHT), (6, 12, 8, 255))
        rdraw = ImageDraw.Draw(radar_img)
        
        # Outer bezel
        rdraw.ellipse([CENTER_X - RADIUS - 10, CENTER_Y - RADIUS - 10, 
                       CENTER_X + RADIUS + 10, CENTER_Y + RADIUS + 10], 
                      outline=(40, 70, 50), width=6)
        rdraw.ellipse([CENTER_X - RADIUS, CENTER_Y - RADIUS, 
                       CENTER_X + RADIUS, CENTER_Y + RADIUS], 
                      fill=(8, 20, 14), outline=(30, 90, 60), width=3)
        
        # Range rings
        for ring_r in [115, 230, 345, 460]:
            rdraw.ellipse([CENTER_X - ring_r, CENTER_Y - ring_r, 
                           CENTER_X + ring_r, CENTER_Y + ring_r], 
                          outline=(25, 75, 45), width=2)
            
        # Crosshairs & Bearing marks
        rdraw.line([CENTER_X - RADIUS, CENTER_Y, CENTER_X + RADIUS, CENTER_Y], fill=(25, 75, 45), width=1)
        rdraw.line([CENTER_X, CENTER_Y - RADIUS, CENTER_X, CENTER_Y + RADIUS], fill=(25, 75, 45), width=1)
        
        for deg in range(0, 360, 15):
            rad = math.radians(deg)
            x1 = CENTER_X + (RADIUS - 12) * math.cos(rad)
            y1 = CENTER_Y + (RADIUS - 12) * math.sin(rad)
            x2 = CENTER_X + RADIUS * math.cos(rad)
            y2 = CENTER_Y + RADIUS * math.sin(rad)
            rdraw.line([x1, y1, x2, y2], fill=(40, 110, 70), width=2 if deg % 45 == 0 else 1)

        # Radar Sweep Angle (1 full rotation every 2.0 seconds = 30 RPM)
        sweep_angle = (t * 180.0) % 360.0
        sweep_rad = math.radians(sweep_angle)
        
        # Phosphor decay trail (drawn as pie slices with decreasing alpha)
        trail_steps = 30
        for step in range(trail_steps):
            past_angle = (sweep_angle - step * 1.5) % 360.0
            p_rad = math.radians(past_angle)
            alpha = int(90 * (1.0 - step / trail_steps))
            px = CENTER_X + RADIUS * math.cos(p_rad)
            py = CENTER_Y + RADIUS * math.sin(p_rad)
            rdraw.line([CENTER_X, CENTER_Y, px, py], fill=(60, 200, 120, alpha), width=3)
            
        # Main leading beam
        bx = CENTER_X + RADIUS * math.cos(sweep_rad)
        by = CENTER_Y + RADIUS * math.sin(sweep_rad)
        rdraw.line([CENTER_X, CENTER_Y, bx, by], fill=(160, 255, 200, 255), width=3)
        
        # Blips (Targets)
        # Center target: USS Maddox
        rdraw.ellipse([CENTER_X - 4, CENTER_Y - 4, CENTER_X + 4, CENTER_Y + 4], fill=(200, 255, 220))
        
        # Approaching Torpedo Boats at bearing 40 deg, r=260
        blip_targets = [
            (math.radians(38), 260),
            (math.radians(45), 290),
            (math.radians(52), 310),
            (math.radians(210), 380),  # false echo / phantom blip
        ]
        
        for b_rad, b_dist in blip_targets:
            b_deg = math.degrees(b_rad) % 360
            angle_diff = (sweep_angle - b_deg) % 360
            if angle_diff < 120:  # Lit by beam and decays
                intensity = max(0.0, 1.0 - angle_diff / 120.0)
                blip_alpha = int(255 * (intensity ** 1.5))
                bx_pos = CENTER_X + b_dist * math.cos(b_rad)
                by_pos = CENTER_Y + b_dist * math.sin(b_rad)
                size = 5 + int(3 * intensity)
                rdraw.ellipse([bx_pos - size, by_pos - size, bx_pos + size, by_pos + size],
                              fill=(180, 255, 210, blip_alpha))
                # Halo glow
                rdraw.ellipse([bx_pos - size*2, by_pos - size*2, bx_pos + size*2, by_pos + size*2],
                              outline=(80, 230, 130, int(blip_alpha * 0.4)), width=1)

        # CRT scanline effect overlay
        arr = np.array(radar_img)
        arr[::3, :, :3] = (arr[::3, :, :3] * 0.75).astype(np.uint8)
        img = Image.fromarray(arr)
        draw = ImageDraw.Draw(img)
        
        # Overlay UI info
        draw.text((60, 60), "VIDKIT PROCEDURAL VFX MODULE: TACTICAL RADAR (PPI-1964)", fill=(120, 220, 160))
        draw.text((60, 90), f"RANGE: 20 NM  |  SWEEP: 30 RPM  |  TIME: 00:0{t:.1f}s", fill=(80, 180, 120))
        draw.text((60, 120), "SIMULATION: USS MADDOX / GULF OF TONKIN NIGHT DETECTION", fill=(100, 160, 130))
        draw.text((WIDTH - 420, HEIGHT - 80), "MODE: 100% CODE-GENERATED (NO AI)", fill=(80, 180, 120))

    else:
        # ==========================================
        # VFX 2: PROCEDURAL ARTILLERY FLASH & NIGHT STORM
        # ==========================================
        rel_t = t - 4.0
        # Flashes occur at t = 0.8s, 1.8s, 2.7s
        bursts = [0.8, 1.8, 2.7]
        flash_intensity = 0.0
        for b in bursts:
            dt = rel_t - b
            if 0 <= dt < 0.55:
                # Rapid rise (0.05s) then quadratic decay
                if dt < 0.04:
                    intensity = dt / 0.04
                else:
                    decay = (dt - 0.04) / 0.51
                    intensity = (1.0 - decay) ** 2.2
                flash_intensity = max(flash_intensity, intensity)
        
        # Base dark stormy night ocean background
        base_bg = (10, 14, 22)
        r_val = int(base_bg[0] + (240 - base_bg[0]) * flash_intensity * 0.95)
        g_val = int(base_bg[1] + (220 - base_bg[1]) * flash_intensity * 0.85)
        b_val = int(base_bg[2] + (180 - base_bg[2]) * flash_intensity * 0.65)
        
        img = Image.new("RGBA", (WIDTH, HEIGHT), (r_val, g_val, b_val, 255))
        draw = ImageDraw.Draw(img)
        
        # Ocean horizon line at y = 680
        horizon_y = 680
        sea_color = (
            int(6 + (160 - 6) * flash_intensity * 0.4),
            int(10 + (170 - 10) * flash_intensity * 0.4),
            int(16 + (180 - 16) * flash_intensity * 0.4)
        )
        draw.rectangle([0, horizon_y, WIDTH, HEIGHT], fill=sea_color)
        
        # Flash source (Naval Artillery Muzzle) at (WIDTH * 0.62, horizon_y - 20)
        fx_center = (int(WIDTH * 0.62), int(horizon_y - 10))
        if flash_intensity > 0.01:
            glow_radius = int(500 * flash_intensity)
            # Radial bloom
            for gr in range(glow_radius, 10, -25):
                alpha = int(140 * flash_intensity * (1.0 - gr / glow_radius))
                draw.ellipse([fx_center[0] - gr, fx_center[1] - gr,
                              fx_center[0] + gr, fx_center[1] + gr],
                             fill=(255, 235, 180, alpha))
            # White-hot muzzle core
            core_r = int(25 * flash_intensity)
            draw.ellipse([fx_center[0] - core_r, fx_center[1] - core_r,
                          fx_center[0] + core_r, fx_center[1] + core_r],
                         fill=(255, 255, 240, int(255 * flash_intensity)))
            
            # Water reflection on sea surface
            reflect_w = int(350 * flash_intensity)
            reflect_h = int(240 * flash_intensity)
            draw.ellipse([fx_center[0] - reflect_w, horizon_y + 10,
                          fx_center[0] + reflect_w, horizon_y + 10 + reflect_h],
                         fill=(255, 210, 140, int(90 * flash_intensity)))

        # Silhouette of USS Maddox on horizon
        ship_x = int(WIDTH * 0.52)
        ship_y = horizon_y
        ship_points = [
            (ship_x - 180, ship_y),
            (ship_x - 170, ship_y - 18),
            (ship_x - 70, ship_y - 22),
            (ship_x - 50, ship_y - 50),  # Bridge superstructure
            (ship_x - 30, ship_y - 50),
            (ship_x - 20, ship_y - 75),  # Mast
            (ship_x - 16, ship_y - 75),
            (ship_x - 12, ship_y - 35),
            (ship_x + 20, ship_y - 35),
            (ship_x + 40, ship_y - 65),  # Radar mast
            (ship_x + 44, ship_y - 65),
            (ship_x + 50, ship_y - 25),
            (ship_x + 100, ship_y - 25),
            (ship_x + 130, ship_y - 14), # Gun turret 5-inch
            (ship_x + 190, ship_y - 12),
            (ship_x + 220, ship_y)       # Bow
        ]
        draw.polygon(ship_points, fill=(2, 4, 8))
        # Gun barrel silhouette pointing forward right
        draw.line([ship_x + 130, ship_y - 18, fx_center[0], fx_center[1]], fill=(2, 4, 8), width=4)
        
        # Dynamic rain streaks in storm
        np.random.seed(frame_idx)
        num_drops = 140
        rx = np.random.randint(0, WIDTH, num_drops)
        ry = np.random.randint(0, HEIGHT, num_drops)
        for i in range(num_drops):
            rain_alpha = int(40 + 120 * flash_intensity)
            draw.line([rx[i], ry[i], rx[i] - 12, ry[i] + 35], fill=(180, 200, 220, rain_alpha), width=1)
            
        # UI Labels
        draw.text((60, 60), "VIDKIT PROCEDURAL VFX MODULE: ARTILLERY FLASH & NIGHT STORM (FX-25)", fill=(240, 200, 140))
        draw.text((60, 90), f"MUZZLE BURST: 5-INCH / 38 CALIBER  |  DECAY: QUADRATIC  |  FLASH: {flash_intensity:.2f}", fill=(200, 160, 100))
        draw.text((60, 120), "SCENE: AUGUST 4, 1964 — 300+ ROUNDS FIRED INTO THE NIGHT", fill=(170, 140, 100))
        draw.text((WIDTH - 420, HEIGHT - 80), "MODE: DETERMINISTIC COMPOSITING", fill=(200, 160, 100))

    frame_path = os.path.join(OUT_DIR, f"frame_{frame_idx:04d}.png")
    img.save(frame_path)

print(f"All {TOTAL_FRAMES} frames rendered. Encoding with FFmpeg...")

# Encode to MP4 with H.264
cmd = [
    "ffmpeg", "-y",
    "-framerate", str(FPS),
    "-i", os.path.join(OUT_DIR, "frame_%04d.png"),
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "-crf", "18",
    "-preset", "fast",
    OUT_VIDEO
]
subprocess.run(cmd, check=True)
print(f"Successfully generated: {OUT_VIDEO}")
