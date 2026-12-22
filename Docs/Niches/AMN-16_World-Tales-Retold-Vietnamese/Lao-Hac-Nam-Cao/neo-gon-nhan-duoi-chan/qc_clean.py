"""QC helpers: seamless background fill + smart padding so no cell object
touches the crop rectangle edge and no neighbour fragment remains."""
import numpy as np
from PIL import Image, ImageFilter

SHEET_BG = (247, 240, 223)

def fill_rects(img, rects, feather=7):
    """Fill rects by horizontal interpolation between clean pixels on both
    sides of each row (gradient + texture), feathered. No flat patch edge."""
    a = np.asarray(img).astype(np.float32)
    h, w = a.shape[:2]
    # soften a straight bust cut at the bottom edge into the paper
    if h > 60 and float((a[-4:].mean(axis=2) < 205).mean()) > 0.32:
        fade = 70
        bgc = _col_bg(a, slice(0, 40))
        t = np.linspace(0, 1, fade, dtype=np.float32)[:, None, None] ** 1.2
        a[-fade:] = a[-fade:] * (1 - t) + bgc[None] * t
    out = a.copy()
    mask = np.zeros((h, w), np.float32)
    for rect in rects:
        x0, y0, x1, y1 = rect[:4]
        force_h = len(rect) > 4 and rect[4] == 'h'
        if len(rect) > 4 and rect[4] == 'p':
            paper = np.array([248, 238, 218], np.float32)
            out[y0:y1, x0:x1] = paper
            mask[y0:y1, x0:x1] = 1.0
            continue
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(w, x1), min(h, y1)
        if (x0 == 0 or x1 == w) and not force_h:
            # interpolate vertically from light paper above/below the rect
            def strip_bg(rows):
                sub = a[rows, x0:x1, :]; lum = sub.mean(axis=2)
                cols = np.zeros((x1 - x0, 3), np.float32)
                sheet = np.array(SHEET_BG, np.float32)
                for i in range(x1 - x0):
                    light = sub[:, i][lum[:, i] > 224]
                    cols[i] = np.median(light, axis=0) if len(light) >= 2 else sheet
                return cols
            top_c = strip_bg(slice(max(0, y0 - 20), max(1, y0 - 2))) if y0 > 3 else None
            bot_c = strip_bg(slice(min(h - 1, y1 + 2), min(h, y1 + 20))) if y1 < h - 3 else None
            if top_c is None: top_c = bot_c
            if bot_c is None: bot_c = top_c
            t = np.linspace(0, 1, y1 - y0, dtype=np.float32)[:, None, None]
            out[y0:y1, x0:x1] = top_c[None] * (1 - t) + bot_c[None] * t
            mask[y0:y1, x0:x1] = 1.0
            continue
        for y in range(y0, y1):
            lx = slice(max(0, x0 - 18), max(1, x0 - 2))
            rx = slice(min(w - 1, x1 + 2), min(w, x1 + 18))
            left = np.median(a[y, lx], axis=0) if x0 > 3 else np.median(a[y, rx], axis=0)
            right = np.median(a[y, rx], axis=0) if x1 < w - 3 else left
            t = np.linspace(0, 1, x1 - x0)[:, None]
            out[y, x0:x1] = left[None, :] * (1 - t) + right[None, :] * t
        mask[y0:y1, x0:x1] = 1.0
    # add faint paper grain sampled from the image itself
    rng = np.random.default_rng(7)
    grain = rng.normal(0, 2.2, (h, w, 1)).astype(np.float32)
    out = out + grain * mask[:, :, None]
    m = Image.fromarray((mask * 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(feather))
    m = np.asarray(m).astype(np.float32)[:, :, None] / 255.0
    res = a * (1 - m) + out * m
    return Image.fromarray(np.clip(res, 0, 255).astype(np.uint8))

def _row_bg(a, cols):
    """Per-row paper colour: median of light pixels in the given columns."""
    sub = a[:, cols, :]
    lum = sub.mean(axis=2)
    out = np.zeros((a.shape[0], 3), np.float32)
    sheet = np.array(SHEET_BG, np.float32)
    for y in range(a.shape[0]):
        light = sub[y][lum[y] > 224]
        out[y] = np.median(light, axis=0) if len(light) >= 3 else sheet
    k=15; pad=np.pad(out,((k//2,k//2),(0,0)),mode='edge'); return np.stack([np.convolve(pad[:,c],np.ones(k)/k,mode='valid') for c in range(3)],axis=1).astype(np.float32)

def _col_bg(a, rows):
    sub = a[rows, :, :]
    lum = sub.mean(axis=2)
    out = np.zeros((a.shape[1], 3), np.float32)
    sheet = np.array(SHEET_BG, np.float32)
    for x in range(a.shape[1]):
        light = sub[:, x][lum[:, x] > 224]
        out[x] = np.median(light, axis=0) if len(light) >= 3 else sheet
    k=15; pad=np.pad(out,((k//2,k//2),(0,0)),mode='edge'); return np.stack([np.convolve(pad[:,c],np.ones(k)/k,mode='valid') for c in range(3)],axis=1).astype(np.float32)

def pad_smart(img, pad=30):
    """Pad every side with sampled paper-background gradient (never mirrors
    the artwork, so no neighbour fragment is duplicated). Outer edge blends
    into the sheet colour."""
    a = np.asarray(img).astype(np.float32)
    h, w = a.shape[:2]
    sheet = np.array(SHEET_BG, np.float32)
    # horizontal pads
    left_c = _row_bg(a, slice(0, min(24, w)))
    right_c = _row_bg(a, slice(max(0, w - 24), w))
    t = np.linspace(0, 1, pad, dtype=np.float32)  # outer -> inner
    left = sheet[None, None, :] * (1 - t)[None, :, None] + left_c[:, None, :] * t[None, :, None]
    right = right_c[:, None, :] * (1 - t)[None, :, None] + sheet[None, None, :] * t[None, :, None]
    mid = np.concatenate([left, a, right], axis=1)
    # vertical pads on the widened image
    top_c = _col_bg(mid, slice(0, min(24, h)))
    bot_c = _col_bg(mid, slice(max(0, h - 24), h))
    top = sheet[None, None, :] * (1 - t)[:, None, None] + top_c[None, :, :] * t[:, None, None]
    bot = bot_c[None, :, :] * (1 - t)[:, None, None] + sheet[None, None, :] * t[:, None, None]
    full = np.concatenate([top, mid, bot], axis=0)
    rng = np.random.default_rng(11)
    mask = np.ones(full.shape[:2], np.float32)
    mask[pad:pad + h, pad:pad + w] = 0
    full = full + rng.normal(0, 1.8, full.shape[:2] + (1,)).astype(np.float32) * mask[:, :, None]
    return Image.fromarray(np.clip(full, 0, 255).astype(np.uint8))
