"""Locator map: one county drawn from Census data (boundary, Rio Grande, major roads), slow push-in, pins drop one by one.
Style "locator_pins" (counts as the episode's one WIDE shot under the Dec 10 visual rule).
Data: U.S. Census cartographic boundaries + TIGER/Line roads and water (public domain).

Usage: python3 pipeline/locator_pins.py <config.json>
config: {"county_fips": "48215", "out": "demo/ep18/v_locator.mp4", "seconds": 9, "fps": 30, "size": [1920, 1080],
         "roads": "data/tiger_48215/tl_2024_48215_roads.shp", "water": "data/geo/tl_2023_48215_areawater.zip",
         "title": "HIDALGO COUNTY", "pins": [["Mission", -98.3253, 26.2159, "$50M plant"], ...],   # label, lon, lat, tag
         "palette": "navy" | "sand"}
"""
import json, math, subprocess, sys
import geopandas as gpd
from PIL import Image, ImageDraw, ImageFont, ImageFilter

cfg = json.load(open(sys.argv[1]))
W, H = cfg.get("size", [1920, 1080]); FPS = cfg.get("fps", 30); SEC = cfg.get("seconds", 9)
FD = "/usr/share/fonts/opentype/inter"
def F(w, s): return ImageFont.truetype(f"{FD}/Inter-{w}.otf", s)
PAL = {"navy": dict(bg=(9, 16, 32), land=(22, 36, 62), edge=(96, 132, 180), road=(150, 170, 200), water=(56, 150, 210),
                    ink=(241, 245, 249), muted=(148, 163, 184), pin=(249, 115, 22), other=(14, 24, 44)),
       "sand": dict(bg=(236, 230, 218), land=(250, 246, 238), edge=(120, 110, 95), road=(170, 160, 140), water=(90, 160, 200),
                    ink=(25, 30, 40), muted=(110, 110, 110), pin=(220, 80, 20), other=(228, 222, 210))}[cfg.get("palette", "navy")]

cty = gpd.read_file("zip://data/geo/cb_2023_us_county_500k.zip")
me = cty[cty.GEOID == cfg["county_fips"]].to_crs(3857)
nbr = cty[cty.STATEFP == "48"].to_crs(3857)
x0, y0, x1, y1 = me.total_bounds
roads = gpd.read_file(cfg["roads"]).to_crs(3857); roads = roads[roads.MTFCC.isin(["S1100", "S1200"])]
water = gpd.read_file(cfg["water"]) if cfg.get("water") else None
if water is not None:
    water = water.to_crs(3857); water = water[water.geometry.area > 2e5]
pins = [(lab, *gpd.GeoSeries(gpd.points_from_xy([lo], [la]), crs=4326).to_crs(3857).iloc[0].coords[0], tag) for lab, lo, la, tag in cfg["pins"]]
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
span0 = max(x1 - x0, (y1 - y0) * W / H) * 1.12
# end view: frame the pins
px = [p[1] for p in pins]; py = [p[2] for p in pins]
ex, ey = (min(px) + max(px)) / 2, (min(py) + max(py)) / 2 - (max(py) - min(py)) * 0.05
span1 = max((max(px) - min(px)) * 1.6, (max(py) - min(py)) * 2.2 * W / H)
span1 = max(span1, cfg.get("min_span_m", 30000))   # one pin (or pins very close): keep a finite end view, in EPSG:3857 meters (Dec 12 fix)


def ease(t): return t * t * (3 - 2 * t)


def draw_geom(d, geom, tf, **kw):
    gs = getattr(geom, "geoms", [geom])
    for g in gs:
        if g.geom_type == "Polygon":
            d.polygon([tf(*c) for c in g.exterior.coords], **kw)
        elif g.geom_type in ("LineString",):
            d.line([tf(*c) for c in g.coords], **kw)
        elif g.geom_type == "MultiLineString":
            for l in g.geoms: d.line([tf(*c) for c in l.coords], **kw)


def frame(t):
    u = ease(min(1, t / 0.75))
    span = span0 * (span1 / span0) ** u
    vx, vy = cx + (ex - cx) * u, cy + (ey - cy) * u
    s = W / span
    def tf(x, y): return (W / 2 + (x - vx) * s, H / 2 - (y - vy) * s)
    im = Image.new("RGB", (W, H), PAL["bg"]); d = ImageDraw.Draw(im, "RGBA")
    for g in nbr.geometry: draw_geom(d, g, tf, fill=PAL["other"], outline=PAL["bg"])
    for g in me.geometry: draw_geom(d, g, tf, fill=PAL["land"])
    if water is not None:
        for g in water.geometry: draw_geom(d, g, tf, fill=PAL["water"])
    for g in roads.geometry:
        gs = getattr(g, "geoms", [g])
        for l in gs: d.line([tf(*c) for c in l.coords], fill=PAL["road"] + (150,), width=2)
    for g in me.geometry:
        for poly in getattr(g, "geoms", [g]): d.line([tf(*c) for c in poly.exterior.coords], fill=PAL["edge"], width=4)
    # title
    d.text((80, 70), cfg.get("title", ""), font=F("Bold", 54), fill=PAL["ink"])
    # pins drop in sequence after the push-in starts
    for k, (lab, x, y, tag) in enumerate(pins):
        t0 = 0.22 + k * 0.13
        a = max(0.0, min(1.0, (t - t0) / 0.08))
        if a <= 0: continue
        X, Y = tf(x, y); drop = (1 - ease(a)) * 40; al = int(255 * a)
        d.ellipse((X - 30, Y - 30, X + 30, Y + 30), outline=PAL["pin"] + (int(al * 0.5),), width=4)
        d.ellipse((X - 13, Y - 13 - drop, X + 13, Y + 13 - drop), fill=PAL["pin"] + (al,), outline=(255, 255, 255, al), width=4)
        f1, f2 = F("Bold", 40), F("SemiBold", 30)
        tw = max(d.textlength(lab, font=f1), d.textlength(tag, font=f2))
        bx = X + 30 if X < W * 0.7 else X - 30 - tw - 28; by = Y - 46 - drop
        d.rounded_rectangle((bx, by, bx + tw + 28, by + 92), 12, fill=(9, 16, 32, int(al * 0.82)))
        d.text((bx + 14, by + 6), lab, font=f1, fill=(241, 245, 249, al))
        d.text((bx + 14, by + 52), tag, font=f2, fill=PAL["pin"] + (al,))
    return im


N = int(SEC * FPS)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", cfg["out"]], stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(frame(i / (N - 1)).tobytes())
p.stdin.close(); p.wait(); print("ok", cfg["out"])
