"""Generate the exact 3 A/B test thumbnail versions per editorial review:
- Version A: '2 MEN -> BECAME -> 2 SHIPS' (NSA Intercept & LBJ Portrait)
- Version B: 'NO ATTACK?' / 'AUGUST 4, 1964' (Destroyer Firing into Empty Storm Sea)
- Version C: 'THE TONKIN LIE?' (LBJ 40% Frame + Declassified Dossier)
"""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import os

W, H = 1920, 1080
font_dir = os.path.join(os.environ.get("SystemRoot", "C:\\Windows"), "Fonts")
img_dir = "Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/images"
out_dir = "Docs/Niches/AMN-13_Vietnam-War-Vietnamese-Eyes/Videos/gulf-of-tonkin-1964/photo-set"
os.makedirs(out_dir, exist_ok=True)

def get_font(name, size):
    path = os.path.join(font_dir, name)
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()

font_badge = get_font("arialbd.ttf", 32)
font_impact_huge = get_font("impact.ttf", 165)
font_impact_med = get_font("impact.ttf", 140)
font_impact_date = get_font("impact.ttf", 95)
font_became = get_font("arialbd.ttf", 46)
font_sub = get_font("georgiab.ttf", 36)

def draw_arrow(draw, center_x, center_y, size=14, color=(14, 17, 22)):
    points = [
        (center_x - size * 0.6, center_y - size),
        (center_x + size * 0.6, center_y),
        (center_x - size * 0.6, center_y + size)
    ]
    draw.polygon(points, fill=color)

# ==============================================================================
# VERSION A: TWO MEN BECAME TWO SHIPS
# ==============================================================================
def make_version_a():
    bg = Image.new("RGB", (W, H), (12, 15, 20))
    
    # Left: Subtle declassified document background
    doc_path = os.path.join(img_dir, "VA-05b_two-translations.jpg")
    if os.path.exists(doc_path):
        doc = Image.open(doc_path).convert("L")
        doc_scaled = doc.resize((1100, int(1100 * doc.height / doc.width)))
        doc_crop = doc_scaled.crop((0, 0, min(1100, W), min(H, doc_scaled.height)))
        doc_inv = doc_crop.point(lambda p: int((255 - p) * 0.12))
        doc_rgb = Image.merge("RGB", (doc_inv, doc_inv, doc_inv))
        d_mask = Image.new("L", doc_rgb.size, 255)
        d_draw = ImageDraw.Draw(d_mask)
        for x in range(doc_rgb.width):
            alpha = int(255 * max(0, 1.0 - (x / (doc_rgb.width * 0.85))))
            d_draw.line([(x, 0), (x, doc_rgb.height)], fill=alpha)
        bg.paste(doc_rgb, (0, (H - doc_rgb.height) // 2), d_mask)

    # Right: LBJ Portrait
    lbj_path = os.path.join(img_dir, "VA-16_LBJ-midnight-address.jpg")
    if os.path.exists(lbj_path):
        lbj = Image.open(lbj_path).convert("RGB")
        w_orig, h_orig = lbj.size
        crop_box = (int(w_orig * 0.15), int(h_orig * 0.08), int(w_orig * 0.95), int(h_orig * 0.86))
        lbj_crop = lbj.crop(crop_box)
        aspect = lbj_crop.width / lbj_crop.height
        new_w = int(H * aspect)
        lbj_scaled = lbj_crop.resize((new_w, H), Image.Resampling.LANCZOS)
        lbj_gray = lbj_scaled.convert("L")
        lbj_contrast = ImageEnhance.Contrast(lbj_gray).enhance(1.45)
        
        mask = Image.new("L", (new_w, H), 255)
        mask_draw = ImageDraw.Draw(mask)
        fade_w = int(new_w * 0.52)
        for x in range(fade_w):
            alpha = int(255 * (x / fade_w) ** 1.7)
            mask_draw.line([(x, 0), (x, H)], fill=alpha)
            
        r_tint = lbj_contrast.point(lambda p: min(255, int(p * 1.03)))
        g_tint = lbj_contrast.point(lambda p: min(255, int(p * 0.98)))
        b_tint = lbj_contrast.point(lambda p: min(255, int(p * 0.91)))
        lbj_toned = Image.merge("RGB", (r_tint, g_tint, b_tint))
        bg.paste(lbj_toned, (W - new_w + 90, 0), mask)

    # Vignette
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    for i in range(130):
        alpha = int(140 * (1 - i / 130))
        odraw.rectangle([i, i, W - i, H - i], outline=(6, 8, 12, alpha))
    bg.paste(Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB"))
    
    draw = ImageDraw.Draw(bg)
    badge_x, badge_y = 95, 110
    
    # Badge
    b_text = "VIETNAM WAR · 1964"
    bb = draw.textbbox((0, 0), b_text, font=font_badge)
    bw, bh = bb[2] - bb[0] + 32, bb[3] - bb[1] + 16
    draw.rectangle([badge_x, badge_y, badge_x + bw, badge_y + bh], fill=(195, 35, 30))
    draw.text((badge_x + 16, badge_y + 7), b_text, fill=(255, 255, 255), font=font_badge)
    draw.text((badge_x + bw + 24, badge_y + 10), "DECLASSIFIED NSA INTERCEPT", fill=(214, 168, 78), font=font_badge)

    # Line 1: 2 MEN
    text_y = 230
    draw.text((badge_x + 6, text_y + 6), "2 MEN", fill=(0, 0, 0), font=font_impact_huge)
    draw.text((badge_x, text_y), "2 MEN", fill=(250, 250, 250), font=font_impact_huge)

    # Pill: BECAME
    pill_y = text_y + 185
    p_text = "BECAME"
    pb = draw.textbbox((0, 0), p_text, font=font_became)
    pw, ph = (pb[2] - pb[0]) + 150, (pb[3] - pb[1]) + 24
    draw.rectangle([badge_x, pill_y, badge_x + pw, pill_y + ph], fill=(214, 168, 78))
    draw_arrow(draw, badge_x + 35, pill_y + ph // 2, size=14, color=(14, 17, 22))
    draw.text((badge_x + 75, pill_y + 10), p_text, fill=(14, 17, 22), font=font_became)
    draw_arrow(draw, badge_x + pw - 35, pill_y + ph // 2, size=14, color=(14, 17, 22))

    # Line 2: 2 SHIPS
    line2_y = pill_y + ph + 28
    draw.text((badge_x + 6, line2_y + 6), "2 SHIPS", fill=(0, 0, 0), font=font_impact_huge)
    draw.text((badge_x, line2_y), "2 SHIPS", fill=(230, 50, 40), font=font_impact_huge)

    # Subtitle
    sub_y = line2_y + 185
    draw.text((badge_x + 3, sub_y + 3), "The Error That Changed History.", fill=(0, 0, 0), font=font_sub)
    draw.text((badge_x, sub_y), "The Error That Changed History.", fill=(214, 168, 78), font=font_sub)

    out_file = os.path.join(out_dir, "thumbnail_A_two-men-two-ships.jpg")
    bg.save(out_file, quality=95)
    print("Version A saved:", out_file)

# ==============================================================================
# VERSION B: NO ATTACK? / AUGUST 4, 1964
# ==============================================================================
def make_version_b():
    # Background: VA-88 (destroyers firing into pitch black night)
    base_path = os.path.join(img_dir, "VA-88_ai-destroyers-firing-into-dark.jpg")
    if os.path.exists(base_path):
        bg = Image.open(base_path).convert("RGB").resize((W, H))
    else:
        bg = Image.new("RGB", (W, H), (10, 14, 18))
        
    # Darken and enhance dramatic contrast
    enhancer = ImageEnhance.Contrast(bg)
    bg = enhancer.enhance(1.25)
    enhancer_b = ImageEnhance.Brightness(bg)
    bg = enhancer_b.enhance(0.85)

    # Add dark left gradient panel for text readability
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdraw = ImageDraw.Draw(grad)
    for x in range(1100):
        alpha = int(220 * max(0, 1.0 - (x / 1100) ** 1.3))
        gdraw.line([(x, 0), (x, H)], fill=(8, 10, 14, alpha))
    bg.paste(Image.alpha_composite(bg.convert("RGBA"), grad).convert("RGB"))

    # Vignette
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    for i in range(120):
        alpha = int(140 * (1 - i / 120))
        odraw.rectangle([i, i, W - i, H - i], outline=(5, 6, 8, alpha))
    bg.paste(Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB"))

    draw = ImageDraw.Draw(bg)
    badge_x, badge_y = 100, 110

    # Badge
    b_text = "GULF OF TONKIN"
    bb = draw.textbbox((0, 0), b_text, font=font_badge)
    bw, bh = bb[2] - bb[0] + 32, bb[3] - bb[1] + 16
    draw.rectangle([badge_x, badge_y, badge_x + bw, badge_y + bh], fill=(195, 35, 30))
    draw.text((badge_x + 16, badge_y + 7), b_text, fill=(255, 255, 255), font=font_badge)
    draw.text((badge_x + bw + 24, badge_y + 10), "U.S. NAVAL ACTION REPORT", fill=(214, 168, 78), font=font_badge)

    # Headline: "NO ATTACK?" (Massive White with Black Border)
    text_y = 230
    h_text = "NO ATTACK?"
    # Outline
    for ox, oy in [(-4, -4), (4, -4), (-4, 4), (4, 4), (0, 6), (6, 0)]:
        draw.text((badge_x + ox, text_y + oy), h_text, fill=(0, 0, 0), font=font_impact_huge)
    draw.text((badge_x, text_y), h_text, fill=(255, 255, 255), font=font_impact_huge)

    # Secondary Massive Date: "AUGUST 4, 1964" in warning gold
    date_y = text_y + 195
    d_text = "AUGUST 4, 1964"
    for ox, oy in [(-3, -3), (3, -3), (-3, 3), (3, 3), (0, 5)]:
        draw.text((badge_x + ox, date_y + oy), d_text, fill=(0, 0, 0), font=font_impact_date)
    draw.text((badge_x, date_y), d_text, fill=(214, 168, 78), font=font_impact_date)

    # Subtitle Pill: "300 Shells Fired at Phantom Radar"
    sub_y = date_y + 135
    s_text = "300 Heavy Shells Fired Into Empty Ocean."
    draw.text((badge_x + 3, sub_y + 3), s_text, fill=(0, 0, 0), font=font_sub)
    draw.text((badge_x, sub_y), s_text, fill=(225, 60, 50), font=font_sub)

    out_file = os.path.join(out_dir, "thumbnail_B_no-attack.jpg")
    bg.save(out_file, quality=95)
    print("Version B saved:", out_file)

# ==============================================================================
# VERSION C: THE TONKIN LIE?
# ==============================================================================
def make_version_c():
    bg = Image.new("RGB", (W, H), (14, 16, 20))

    # Left: Declassified Dossier with Redacted Bars (VA-92)
    desk_path = os.path.join(img_dir, "VA-92_ai-declassified-nsa-archives-desk.jpg")
    if os.path.exists(desk_path):
        desk = Image.open(desk_path).convert("RGB").resize((W, H))
        desk_dim = desk.point(lambda p: int(p * 0.40))
        bg.paste(desk_dim, (0, 0))

    # Right: LBJ Portrait occupying ~40% of frame
    lbj_path = os.path.join(img_dir, "VA-16_LBJ-midnight-address.jpg")
    if os.path.exists(lbj_path):
        lbj = Image.open(lbj_path).convert("RGB")
        w_orig, h_orig = lbj.size
        crop_box = (int(w_orig * 0.15), int(h_orig * 0.08), int(w_orig * 0.95), int(h_orig * 0.88))
        lbj_crop = lbj.crop(crop_box)
        aspect = lbj_crop.width / lbj_crop.height
        new_w = int(H * aspect)
        lbj_scaled = lbj_crop.resize((new_w, H), Image.Resampling.LANCZOS)
        lbj_gray = lbj_scaled.convert("L")
        lbj_contrast = ImageEnhance.Contrast(lbj_gray).enhance(1.45)
        
        mask = Image.new("L", (new_w, H), 255)
        mask_draw = ImageDraw.Draw(mask)
        fade_w = int(new_w * 0.55)
        for x in range(fade_w):
            alpha = int(255 * (x / fade_w) ** 1.6)
            mask_draw.line([(x, 0), (x, H)], fill=alpha)
            
        r_tint = lbj_contrast.point(lambda p: min(255, int(p * 1.02)))
        g_tint = lbj_contrast.point(lambda p: min(255, int(p * 0.98)))
        b_tint = lbj_contrast.point(lambda p: min(255, int(p * 0.91)))
        lbj_toned = Image.merge("RGB", (r_tint, g_tint, b_tint))
        bg.paste(lbj_toned, (W - new_w + 70, 0), mask)

    # Vignette
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    odraw = ImageDraw.Draw(overlay)
    for i in range(120):
        alpha = int(140 * (1 - i / 120))
        odraw.rectangle([i, i, W - i, H - i], outline=(6, 8, 12, alpha))
    bg.paste(Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB"))

    draw = ImageDraw.Draw(bg)
    badge_x, badge_y = 100, 110

    # Badge
    b_text = "CLASSIFIED TOP SECRET"
    bb = draw.textbbox((0, 0), b_text, font=font_badge)
    bw, bh = bb[2] - bb[0] + 32, bb[3] - bb[1] + 16
    draw.rectangle([badge_x, badge_y, badge_x + bw, badge_y + bh], fill=(195, 35, 30))
    draw.text((badge_x + 16, badge_y + 7), b_text, fill=(255, 255, 255), font=font_badge)
    draw.text((badge_x + bw + 24, badge_y + 10), "GULF OF TONKIN · 1964", fill=(214, 168, 78), font=font_badge)

    # Headline: "THE TONKIN LIE?"
    text_y = 240
    line1 = "THE TONKIN"
    line2 = "LIE?"
    
    draw.text((badge_x + 6, text_y + 6), line1, fill=(0, 0, 0), font=font_impact_huge)
    draw.text((badge_x, text_y), line1, fill=(250, 250, 250), font=font_impact_huge)

    draw.text((badge_x + 6, text_y + 185 + 6), line2, fill=(0, 0, 0), font=font_impact_huge)
    draw.text((badge_x, text_y + 185), line2, fill=(214, 168, 78), font=font_impact_huge)

    # Subtitle
    sub_y = text_y + 380
    s_text = "What Washington Decided to Hide."
    draw.text((badge_x + 3, sub_y + 3), s_text, fill=(0, 0, 0), font=font_sub)
    draw.text((badge_x, sub_y), s_text, fill=(225, 60, 50), font=font_sub)

    out_file = os.path.join(out_dir, "thumbnail_C_the-tonkin-lie.jpg")
    bg.save(out_file, quality=95)
    print("Version C saved:", out_file)

if __name__ == "__main__":
    make_version_a()
    make_version_b()
    make_version_c()

    # Also update thumbnail_16x9.jpg to Version A as primary
    prim_src = os.path.join(out_dir, "thumbnail_A_two-men-two-ships.jpg")
    prim_dst = os.path.join(out_dir, "thumbnail_16x9.jpg")
    img = Image.open(prim_src)
    img.save(prim_dst, quality=95)
    print("Updated thumbnail_16x9.jpg to Version A")
