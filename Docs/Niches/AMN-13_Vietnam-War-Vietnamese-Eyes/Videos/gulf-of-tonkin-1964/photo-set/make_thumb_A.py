"""Render refined 16:9 YouTube thumbnails following Direction A:
- Variant A1: '2 MEN -> BECAME -> 2 SHIPS'
- Variant A2: '2 COMRADES -> BECAME -> 2 SHIPS'
With vector arrows, subtle declassified document background, and LBJ portrait.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os

W, H = 1920, 1080
font_dir = os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Fonts")

def get_font(name, size):
    path = os.path.join(font_dir, name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()

def draw_arrow(draw, center_x, center_y, size=16, color=(14, 17, 22)):
    # Right-pointing chevron/arrow
    points = [
        (center_x - size * 0.6, center_y - size),
        (center_x + size * 0.6, center_y),
        (center_x - size * 0.6, center_y + size)
    ]
    draw.polygon(points, fill=color)

def render_thumb(variant_text, filename):
    bg = Image.new("RGB", (W, H), (12, 15, 20))
    
    # 1. Subtle declassified document background on the left
    doc_path = "Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/assets/VA-05b_two-translations.jpg"
    if os.path.exists(doc_path):
        doc = Image.open(doc_path).convert("L")
        doc_scaled = doc.resize((1100, int(1100 * doc.height / doc.width)))
        doc_crop = doc_scaled.crop((0, 0, min(1100, W), min(H, doc_scaled.height)))
        
        # Invert and dim to ~10% opacity white lines on black
        doc_inv = doc_crop.point(lambda p: int((255 - p) * 0.12))
        doc_rgb = Image.merge("RGB", (doc_inv, doc_inv, doc_inv))
        
        # Soft mask fading to the right
        d_mask = Image.new("L", doc_rgb.size, 255)
        d_draw = ImageDraw.Draw(d_mask)
        for x in range(doc_rgb.width):
            alpha = int(255 * max(0, 1.0 - (x / (doc_rgb.width * 0.85))))
            d_draw.line([(x, 0), (x, doc_rgb.height)], fill=alpha)
            
        bg.paste(doc_rgb, (0, (H - doc_rgb.height) // 2), d_mask)

    # 2. Process LBJ Portrait (VA-16)
    lbj_path = "Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/assets/VA-16_LBJ-midnight-address.jpg"
    if os.path.exists(lbj_path):
        lbj = Image.open(lbj_path).convert("RGB")
        w_orig, h_orig = lbj.size
        crop_box = (int(w_orig * 0.15), int(h_orig * 0.08), int(w_orig * 0.95), int(h_orig * 0.86))
        lbj_crop = lbj.crop(crop_box)
        
        aspect = lbj_crop.width / lbj_crop.height
        new_h = H
        new_w = int(new_h * aspect)
        lbj_scaled = lbj_crop.resize((new_w, new_h), Image.Resampling.LANCZOS)
        
        lbj_gray = lbj_scaled.convert("L")
        enhancer = ImageEnhance.Contrast(lbj_gray)
        lbj_contrast = enhancer.enhance(1.45)
        
        mask = Image.new("L", (new_w, new_h), 255)
        mask_draw = ImageDraw.Draw(mask)
        fade_w = int(new_w * 0.52)
        for x in range(fade_w):
            alpha = int(255 * (x / fade_w) ** 1.7)
            mask_draw.line([(x, 0), (x, new_h)], fill=alpha)
            
        r_tint = lbj_contrast.point(lambda p: min(255, int(p * 1.03)))
        g_tint = lbj_contrast.point(lambda p: min(255, int(p * 0.98)))
        b_tint = lbj_contrast.point(lambda p: min(255, int(p * 0.91)))
        lbj_toned = Image.merge("RGB", (r_tint, g_tint, b_tint))
        
        paste_x = W - new_w + 90
        bg.paste(lbj_toned, (paste_x, 0), mask)

    # 3. Vignette
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    for i in range(130):
        alpha = int(140 * (1 - i / 130))
        odraw.rectangle([i, i, W - i, H - i], outline=(6, 8, 12, alpha))
    bg.paste(Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB"))
    
    draw = ImageDraw.Draw(bg)

    font_badge = get_font("arialbd.ttf", 32)
    font_massive = get_font("impact.ttf", 165 if len(variant_text) <= 6 else 145)
    font_became = get_font("arialbd.ttf", 46)
    font_sub = get_font("georgiab.ttf", 36)

    # Context Badge
    badge_x = 95
    badge_y = 110
    badge_text = "VIETNAM WAR · 1964"
    badge_bbox = draw.textbbox((0, 0), badge_text, font=font_badge)
    bw = badge_bbox[2] - badge_bbox[0] + 32
    bh = badge_bbox[3] - badge_bbox[1] + 16

    draw.rectangle([badge_x, badge_y, badge_x + bw, badge_y + bh], fill=(195, 35, 30))
    draw.text((badge_x + 16, badge_y + 7), badge_text, fill=(255, 255, 255), font=font_badge)
    draw.text((badge_x + bw + 24, badge_y + 10), "DECLASSIFIED NSA INTERCEPT", fill=(214, 168, 78), font=font_badge)

    # Central Contrast
    text_start_y = 230
    draw.text((badge_x + 6, text_start_y + 6), variant_text, fill=(0, 0, 0), font=font_massive)
    draw.text((badge_x, text_start_y), variant_text, fill=(250, 250, 250), font=font_massive)

    # Transition Pill: with clean vector arrows
    pill_y = text_start_y + (185 if len(variant_text) <= 6 else 170)
    became_text = "BECAME"
    p_bbox = draw.textbbox((0, 0), became_text, font=font_became)
    text_w = p_bbox[2] - p_bbox[0]
    text_h = p_bbox[3] - p_bbox[1]
    
    arrow_pad = 55
    pw = text_w + (arrow_pad * 2) + 40
    ph = text_h + 24
    
    # Pill background
    draw.rectangle([badge_x, pill_y, badge_x + pw, pill_y + ph], fill=(214, 168, 78))
    
    # Left arrow
    draw_arrow(draw, badge_x + 35, pill_y + ph // 2, size=14, color=(14, 17, 22))
    # Text
    draw.text((badge_x + arrow_pad + 20, pill_y + 10), became_text, fill=(14, 17, 22), font=font_became)
    # Right arrow
    draw_arrow(draw, badge_x + pw - 35, pill_y + ph // 2, size=14, color=(14, 17, 22))

    # Line 2: "2 SHIPS"
    line2_y = pill_y + ph + 28
    c2_text = "2 SHIPS"
    draw.text((badge_x + 6, line2_y + 6), c2_text, fill=(0, 0, 0), font=font_massive)
    draw.text((badge_x, line2_y), c2_text, fill=(230, 50, 40), font=font_massive)

    # Subtitle
    sub_y = line2_y + (185 if len(variant_text) <= 6 else 170)
    sub_text = "The Error That Changed History."
    draw.text((badge_x + 3, sub_y + 3), sub_text, fill=(0, 0, 0), font=font_sub)
    draw.text((badge_x, sub_y), sub_text, fill=(214, 168, 78), font=font_sub)

    out_dir = "Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/photo-set"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, filename)
    bg.save(out_path, quality=95)
    print("Rendered:", out_path)
    return out_path

render_thumb("2 MEN", "thumbnail_A1_2MEN.jpg")
render_thumb("2 COMRADES", "thumbnail_A2_2COMRADES.jpg")
