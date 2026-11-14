#!/usr/bin/env python3
"""Map stills and clips for a video, from public-domain Natural Earth data (D-022).

Usage: FONTS=<Be Vietnam Pro folder> NE_CACHE=<scratch folder> python3 maps.py <config.json> <out_dir>
Needs ffmpeg, Pillow and network access to raw.githubusercontent.com (Natural Earth, approved in D-022).
Write out_dir to a scratch folder, then move clips (.mp4) to the video's clips/ and stills (.jpg) to images/.
NE_CACHE defaults to a temporary folder so the large GeoJSON files never land in the repository.
Config (see examples/amn8-01/maps.json):
  "coast": {"center": [lon, lat], "scale": px per degree of latitude, "frame_y": y of the centre, "size": [w, h] (optional, default 1080 1920),
            "places": [{"name", "lon", "lat", "main": bool}],
            "clips": [{"file", "seconds", "mode": "reveal" | "pulse"}], "still": file, "zoom_end": 1.15}
  "province": {"admin": "Vietnam", "highlight": "Thanh Hóa"}  (optional: soft fill and the line against Vietnamese neighbours only)
  "route": {"from": {"name", "x", "y"}, "to": {...}, "seconds", "clip", "still", "still_noline"}
Rules enforced: coastline and land only (no national borders); the frame must not reach
the Paracel (Hoàng Sa) or Spratly (Trường Sa) islands; no sea names are drawn.
"""
import json, math, os, sys, urllib.request
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import render_lib as R

NE = 'https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/'
# rough boxes (lon0, lon1, lat0, lat1); a frame touching them is refused
NO_GO = {'Hoàng Sa (Paracel)': (110.9, 113.0, 15.6, 17.2), 'Trường Sa (Spratly)': (111.0, 118.0, 6.0, 12.2)}
LINE, LAND = (200, 190, 165), (34, 40, 46)

def data(cache, name):
    p = os.path.join(cache, name)
    if not os.path.exists(p):
        with urllib.request.urlopen(NE + name, timeout=120) as r: data_ = r.read()
        if len(data_) < 1_000_000: sys.exit(f'{name}: download too small ({len(data_)} bytes)')
        open(p, 'wb').write(data_)
    return json.load(open(p))

def coast(cfg, out, cache):
    if cfg.get('size'): R.W, R.H = cfg['size']      # optional frame size [w, h] (a long landscape video); default stays the vertical 1080x1920
    lon0, lat0 = cfg['center']; k = cfg.get('scale', 450.0); fy = cfg.get('frame_y', 800); kx = k * math.cos(math.radians(lat0))
    P = lambda lon, lat: (R.W / 2 + (lon - lon0) * kx, fy - (lat - lat0) * k)
    box = (lon0 - (R.W / 2) / kx, lon0 + (R.W / 2) / kx, lat0 - (R.H - fy) / k, lat0 + fy / k)
    for name, (a, b, c, d) in NO_GO.items():
        if box[0] < b and box[1] > a and box[2] < d and box[3] > c: sys.exit(f'frame {box} reaches {name}: move or zoom the map')
    land, line = data(cache, 'ne_10m_land.geojson'), data(cache, 'ne_10m_coastline.geojson')
    inb = lambda r: any(box[0] - 1 < x < box[1] + 1 and box[2] - 1 < y < box[3] + 1 for x, y in r)
    base = Image.new('RGB', (R.W * 2, R.H * 2), R.BG); d = ImageDraw.Draw(base); Q = lambda x, y: tuple(v * 2 for v in P(x, y))
    for f in land['features']:
        g = f['geometry']
        for poly in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]):
            if inb(poly[0]): d.polygon([Q(x, y) for x, y in poly[0]], fill=LAND)
    if cfg.get('province'):      # one Vietnamese province: a soft fill and its line against its Vietnamese neighbours only (D-022: no national border, no coast line of its own)
        pv = cfg['province']; adm = data(cache, 'ne_10m_admin_1_states_provinces.geojson')['features']
        vn = [f for f in adm if f['properties'].get('admin') == pv.get('admin', 'Vietnam')]
        rings = lambda f: [r for poly in (f['geometry']['coordinates'] if f['geometry']['type'] == 'MultiPolygon' else [f['geometry']['coordinates']]) for r in [poly[0]]]
        hit = next(f for f in vn if f['properties']['name'] == pv['highlight'])
        key = lambda x, y: (round(x, 3), round(y, 3)); others = {key(x, y) for f in vn if f is not hit for r in rings(f) for x, y in r}
        fill = Image.new('RGBA', base.size, (0, 0, 0, 0)); fd = ImageDraw.Draw(fill); ln = Image.new('RGBA', base.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(ln)
        for r in rings(hit):
            fd.polygon([Q(x, y) for x, y in r], fill=R.GOLD + (46,))
            for (x0, y0), (x1, y1) in zip(r, r[1:]):
                if key(x0, y0) in others and key(x1, y1) in others: ld.line([Q(x0, y0), Q(x1, y1)], fill=R.GOLD + (210,), width=7)
        fill = fill.filter(ImageFilter.GaussianBlur(14)); base = base.convert('RGBA'); base.alpha_composite(fill); base.alpha_composite(ln); base = base.convert('RGB'); d = ImageDraw.Draw(base)
    for f in line['features']:
        g = f['geometry']
        for p in (g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]):
            if inb(p): d.line([Q(x, y) for x, y in p], fill=LINE, width=8, joint='curve')
    main = next(p for p in cfg['places'] if p.get('main')); C = P(main['lon'], main['lat'])
    def frame(z):
        w, h = R.W * 2 / z, R.H * 2 / z; l, t = C[0] * 2 * (1 - 1 / z), C[1] * 2 * (1 - 1 / z)
        return base.crop((int(l), int(t), int(l + w), int(t + h))).resize((R.W, R.H), Image.LANCZOS)
    def dots(fr, z, alpha, ring):
        o = Image.new('RGBA', (R.W * 2, R.H * 2), (0, 0, 0, 0)); dr = ImageDraw.Draw(o)
        for p in cfg['places']:
            a = alpha(p)
            if a <= 0: continue
            x, y = P(p['lon'], p['lat']); x, y = (C[0] + (x - C[0]) * z) * 2, (C[1] + (y - C[1]) * z) * 2
            big = p.get('main'); r = 16 if big else 10; col = (R.GOLD if big else R.WHITE)
            if big and ring > 0:
                rr = (r + ring * 70) * 2; dr.ellipse([x - rr, y - rr, x + rr, y + rr], outline=R.GOLD + (int(255 * a * (1 - ring) * 0.9),), width=8)
            dr.ellipse([x - r * 2, y - r * 2, x + r * 2, y + r * 2], fill=col + (int(255 * a),))
            f = ImageFont.truetype(R.BOLD() if big else R.REG(), (44 if big else 38) * 2); tw = dr.textlength(p['name'], font=f)
            dr.text((x - tw - (r + 18) * 2, y), p['name'], font=f, fill=col + (int(255 * a),), anchor='lm')
        o = o.resize((R.W, R.H), Image.LANCZOS); fr = fr.convert('RGBA'); fr.alpha_composite(o); return fr
    ze = cfg.get('zoom_end', 1.15)
    for c in cfg.get('clips', []):
        n = len(cfg['places'])
        if c['mode'] == 'reveal':   # places fade in one by one, one ring on the main place, slow zoom to ze
            fn = lambda t: dots(frame(1 + (ze - 1) * R.ease(t / c['seconds'])), 1 + (ze - 1) * R.ease(t / c['seconds']),
                                lambda p: R.ease(t - 0.5 - cfg['places'].index(p)), (t - n + 0.5) / 1.5 if 0 <= t - n + 0.5 < 1.5 else 0)
        else:                        # same framing as the end of 'reveal'; the main place pulses every 2 s
            m = frame(ze); fn = lambda t, m=m: dots(m.copy(), ze, lambda p: 1, (t % 2) / 1.5 if t % 2 < 1.5 else 0)
        R.encode(os.path.join(out, c['file']), c['seconds'], fn); print('done', c['file'])
    if cfg.get('still'): dots(frame(1.0), 1.0, lambda p: 1, 0).convert('RGB').save(os.path.join(out, cfg['still']), quality=92); print('done', cfg['still'])

def route(cfg, out):
    A, B = (cfg['from']['x'], cfg['from']['y']), (cfg['to']['x'], cfg['to']['y'])
    pts = [(A[0] + (B[0] - A[0]) * s / 200, A[1] + (B[1] - A[1]) * s / 200 - math.sin(math.pi * s / 200) * 230) for s in range(201)]
    def fr(t, line=True):
        o = Image.new('RGBA', (R.W * 2, R.H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(o); a = R.ease(t); n = int(200 * R.ease((t - 1) / 3.5)) if line else 0
        for j in range(0, n, 8): d.line([(x * 2, y * 2) for x, y in pts[j:min(j + 5, n) + 1]], fill=R.GOLD + (255,), width=12)
        for p in (cfg['from'], cfg['to']):
            x, y = p['x'] * 2, p['y'] * 2; d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=R.WHITE + (int(255 * a),))
            d.text((x, y + 68), p['name'], font=ImageFont.truetype(R.BOLD(), 92), fill=R.WHITE + (int(255 * a),), anchor='mt')
        im = Image.new('RGBA', (R.W, R.H), R.BG + (255,)); im.alpha_composite(o.resize((R.W, R.H), Image.LANCZOS)); return im
    if cfg.get('clip'): R.encode(os.path.join(out, cfg['clip']), cfg.get('seconds', 8), fr); print('done', cfg['clip'])
    if cfg.get('still'): fr(9).convert('RGB').save(os.path.join(out, cfg['still']), quality=92)
    if cfg.get('still_noline'): fr(9, False).convert('RGB').save(os.path.join(out, cfg['still_noline']), quality=92)

if __name__ == '__main__':
    cfg = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True); cache = os.environ.get('NE_CACHE') or os.path.join(__import__('tempfile').gettempdir(), 'natural-earth'); os.makedirs(cache, exist_ok=True)
    if 'coast' in cfg: coast(cfg['coast'], out, cache)
    if 'route' in cfg: route(cfg['route'], out)
