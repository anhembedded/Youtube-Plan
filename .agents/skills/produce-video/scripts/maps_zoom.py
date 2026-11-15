#!/usr/bin/env python3
"""Zoom-in maps with national borders, from public-domain Natural Earth data (D-022, D-106).

Usage: FONTS=<Be Vietnam Pro folder> NE_CACHE=<scratch folder> python3 maps_zoom.py <config.json> <out_dir>
Each level is one large still of a region; a camera in the scene file zooms from the whole of a level to a part of it that is the next level, so the viewer goes from
high above to the place (FX-02 with a camera, tools/vidkit/docs/USAGE.md). The script writes the level stills and prints the camera keys (centre x and y and width, in picture pixels) of the zoom.
Config: {"size": [4800, 2700], "levels": [{"file": "VA-60_map-asia.jpg", "center": [lon, lat], "kx": px per degree of longitude, "borders": true, "labels": [{"name", "lon", "lat"}],
         "places": [{"name", "lon", "lat", "main": bool}]}, ...], "zoom": [{"level": 0, "to": [lon, lat], "width_deg": degrees of longitude the zoom ends on}, ...]}
Draws land, coastline, land borders between countries (levels with "borders": true), place dots and names, country names where given. Never draws a sea name.
"""
import json, math, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont

NE = 'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
BG, LAND, COAST, BORDER, GOLD, WHITE, DIM = (18, 22, 26), (34, 40, 46), (200, 190, 165), (150, 138, 112), (222, 180, 90), (240, 240, 236), (120, 126, 132)
FONTS = os.environ.get('FONTS', 'Docs/Resources/Fonts')
REG = lambda n: ImageFont.truetype(os.path.join(FONTS, 'BeVietnamPro-Regular.ttf'), n)
BOLD = lambda n: ImageFont.truetype(os.path.join(FONTS, 'BeVietnamPro-Bold.ttf'), n)


def data(cache, name):
    p = os.path.join(cache, name)
    if not os.path.exists(p):
        with urllib.request.urlopen(NE + name, timeout=180) as r:
            raw = r.read()
        if len(raw) < 100_000:
            sys.exit(f'{name}: download too small ({len(raw)} bytes)')
        open(p, 'wb').write(raw)
    return json.load(open(p))


def project(level, size):
    """lon, lat to pixels: equirectangular with the cosine of the centre latitude (a regional map)."""
    lon0, lat0 = level['center']
    kx = level['kx']
    ky = kx / math.cos(math.radians(lat0))
    return (lambda lon, lat: (size[0] / 2 + (lon - lon0) * kx, size[1] / 2 - (lat - lat0) * ky)), ky


def draw(level, size, cache, out):
    P, ky = project(level, size)
    W, H = size
    box = (level['center'][0] - W / 2 / level['kx'], level['center'][0] + W / 2 / level['kx'], level['center'][1] - H / 2 / ky, level['center'][1] + H / 2 / ky)
    inb = lambda pts: any(box[0] - 1 < x < box[1] + 1 and box[2] - 1 < y < box[3] + 1 for x, y in pts)
    scale = W / 1920
    im = Image.new('RGB', size, BG)
    d = ImageDraw.Draw(im)
    for f in data(cache, 'ne_10m_land.geojson')['features']:
        g = f['geometry']
        for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
            if inb(poly[0]):
                d.polygon([P(x, y) for x, y in poly[0]], fill=LAND)
    for f in data(cache, 'ne_10m_coastline.geojson')['features']:
        g = f['geometry']
        for p in (g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]):
            if inb(p):
                d.line([P(x, y) for x, y in p], fill=COAST, width=max(2, round(2.2 * scale)), joint='curve')
    if level.get('borders'):
        for f in data(cache, 'ne_10m_admin_0_boundary_lines_land.geojson')['features']:
            g = f['geometry']
            for p in (g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]):
                if inb(p):
                    d.line([P(x, y) for x, y in p], fill=BORDER, width=max(2, round(1.8 * scale)), joint='curve')
    for lab in level.get('labels', []):
        x, y = P(lab['lon'], lab['lat'])
        font = REG(round(26 * scale))
        d.text((x, y), lab['name'], font=font, fill=DIM, anchor='mm')
    for p in level.get('places', []):
        x, y = P(p['lon'], p['lat'])
        r = round((11 if p.get('main') else 7) * scale)
        col = GOLD if p.get('main') else WHITE
        d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        d.text((x - r - 14 * scale, y), p['name'], font=(BOLD if p.get('main') else REG)(round((30 if p.get('main') else 26) * scale)), fill=col, anchor='rm')
    im.save(os.path.join(out, level['file']), quality=92)
    print('done', level['file'], size)
    return P


def main(cfg, out, cache):
    size = tuple(cfg['size'])
    projs = [draw(level, size, cache, out) for level in cfg['levels']]
    for z in cfg.get('zoom', []):
        level, P = cfg['levels'][z['level']], projs[z['level']]
        cx, cy = P(*z['to'])
        w = z['width_deg'] * level['kx']
        h = w * size[1] / size[0]
        print(f"{level['file']}: camera end key x={cx:.0f} y={cy:.0f} w={w:.0f} (x and y are the centre of the view; whole picture: x={size[0] / 2:.0f} y={size[1] / 2:.0f} w={size[0]})")


if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1], encoding='utf-8'))
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    cache = os.environ.get('NE_CACHE') or os.path.join(__import__('tempfile').gettempdir(), 'natural-earth')
    os.makedirs(cache, exist_ok=True)
    main(cfg, out, cache)
