"""Close-up "drop-in" map: a smooth zoom from neighborhood scale down to street level over real aerial photos,
ending on a pin, with real street names (Census TIGER/Line) fading in as the camera gets close.
Owner, Dec 10, 2026: "use closer, more zoomed in maps instead of always the high flyover ... don't reuse anything too much."

Imagery: USGS The National Map, USGSImageryOnly (public domain, ~0.6 m/px), fetched as nested boxes so the picture stays
sharp all the way in. Streets: U.S. Census TIGER/Line roads (public domain).

Usage: python3 pipeline/closeup_zoom.py <config.json>
config:
  {"center": [lon, lat],              # where the zoom lands (the pin)
   "out": "demo/ep17/v_closeup_x.mp4",
   "start_m": 6000, "end_m": 700,     # width of view at start / end, metres (end 500-900 = street level)
   "seconds": 8, "fps": 30, "size": [1920, 1080],
   "pin": "Pictured area: ...",       # optional pin label (say only what sources support; never imply a site you can't confirm)
   "pin_at": [lon, lat],              # optional, defaults to center
   "roads": "data/tiger_48215/tl_2024_48215_roads.shp",   # optional: street labels (TIGER FULLNAME)
   "label_below_m": 2200,             # show street names once the view is narrower than this
   "max_labels": 7,
   "drift_deg": 0,                    # optional slow rotation over the shot (e.g. 6) so it isn't a flat push
   "grade": "day" | "dusk" | "mono",  # colour treatment, vary between episodes
   "cache": "data/imagery/closeup_<name>"}
Credit on screen: "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line".
"""
import json, math, os, subprocess, sys, urllib.request, urllib.parse
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

cfg = json.load(open(sys.argv[1]))
LON, LAT = cfg["center"]
W, H = cfg.get("size", [1920, 1080]); FPS = cfg.get("fps", 30); SEC = cfg.get("seconds", 8)
W0, W1 = cfg.get("start_m", 6000), cfg.get("end_m", 700)
CACHE = cfg.get("cache", f"data/imagery/closeup_{os.path.splitext(os.path.basename(cfg['out']))[0]}")
os.makedirs(CACHE, exist_ok=True); os.makedirs(os.path.dirname(cfg["out"]) or ".", exist_ok=True)
FD = "/usr/share/fonts/opentype/inter"
def F(w, s): return ImageFont.truetype(f"{FD}/Inter-{w}.otf", s)
R = 6378137.0
K = 1 / math.cos(math.radians(LAT))
def merc(lon, lat): return math.radians(lon) * R, math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * R
CX, CY = merc(LON, LAT)

# ---------- nested imagery: each level covers 3x less ground than the one before ----------
PX = 3840
levels = []
w = W0 * 1.6
while True:
    levels.append(w)
    if w <= W1 * 1.6: break
    w = max(w / 3, W1 * 1.5)
imgs = []
for i, wm in enumerate(levels):
    f = f"{CACHE}/l{i}_{int(wm)}.jpg"
    if not os.path.exists(f):
        hw = wm / 2 * K; hh = hw              # square tiles: rotation and both orientations stay covered
        q = urllib.parse.urlencode({"bbox": f"{CX - hw},{CY - hh},{CX + hw},{CY + hh}", "bboxSR": 3857, "imageSR": 3857,
                                    "size": f"{PX},{PX}", "format": "jpg", "f": "image"})
        u = "https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/export?" + q
        data = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "rgv-news-video-pipeline/1.0"}),
                                      timeout=180).read()
        open(f, "wb").write(data)
    im = Image.open(f).convert("RGB")
    imgs.append((wm, im))
print("levels", [int(w) for w, _ in imgs])

# ---------- colour grade ----------
def grade(im):
    g = cfg.get("grade", "day")
    if g == "dusk":
        im = ImageEnhance.Brightness(im).enhance(0.78)
        a = np.asarray(im).astype(np.float32); a[..., 0] *= 1.06; a[..., 2] *= 0.92
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    elif g == "mono":
        im = ImageEnhance.Color(im).enhance(0.25); im = ImageEnhance.Contrast(im).enhance(1.12)
    else:
        im = ImageEnhance.Color(im).enhance(1.08); im = ImageEnhance.Contrast(im).enhance(1.05)
    return im

# ---------- streets ----------
roads = None
if cfg.get("roads"):
    import geopandas as gpd
    from shapely.geometry import box
    lo = W0 / 2 / 111320 / math.cos(math.radians(LAT)) * 0.7; la = W0 / 2 / 110540 * 0.7
    g = gpd.read_file(cfg["roads"], bbox=(LON - lo, LAT - la, LON + lo, LAT + la))
    g = g[g["FULLNAME"].notna()]
    roads = []
    for _, r in g.iterrows():
        cs = list(r.geometry.coords) if r.geometry.geom_type == "LineString" else \
            [c for part in r.geometry.geoms for c in part.coords]
        roads.append((r["FULLNAME"], r["MTFCC"], [merc(x, y) for x, y in cs]))

def ease(t): return t * t * (3 - 2 * t)

def frame(t):
    u = ease(t)
    view = W0 * (W1 / W0) ** u                       # constant-feeling zoom (exponential)
    rot = cfg.get("drift_deg", 0) * (u - 0.5)
    # ground metres per output pixel, using the longer side
    span = view
    # choose the finest level that still covers the view (with rotation margin), crossfade from the next coarser
    need_min = span * math.hypot(1, H / W) * 1.01     # smallest tile that still covers the (rotated) view
    need = need_min * 1.3
    idx = max(i for i, (wm, _) in enumerate(imgs) if wm >= need) if any(wm >= need for wm, _ in imgs) else 0
    def render(i):
        wm, im = imgs[i]
        ppm = PX / wm                                  # pixels per ground metre in this tile
        cw = span * ppm; ch = cw * H / W
        side = math.hypot(cw, ch)
        c = im.crop((PX / 2 - side / 2, PX / 2 - side / 2, PX / 2 + side / 2, PX / 2 + side / 2))
        if rot: c = c.rotate(rot, resample=Image.BICUBIC)
        s = c.size[0]
        c = c.crop((s / 2 - cw / 2, s / 2 - ch / 2, s / 2 + cw / 2, s / 2 + ch / 2))
        return c.resize((W, H), Image.LANCZOS)
    out = render(idx)
    if idx + 1 < len(imgs):                            # blend in the sharper level as soon as it covers the view
        nxt = imgs[idx + 1][0]
        if need_min <= nxt < need:                     # crossfade so sharpness never pops
            a = (need - nxt) / (need - need_min)
            out = Image.blend(out, render(idx + 1), max(0.0, min(1.0, a)))
    out = grade(out)
    d = ImageDraw.Draw(out, "RGBA")
    mpp = span / W                                     # metres per output pixel
    def to_px(x, y):
        dx, dy = (x - CX) / K, (y - CY) / K
        a = math.radians(rot)   # PIL rotates the picture counter-clockwise; match it
        rx, ry = dx * math.cos(a) - dy * math.sin(a), dx * math.sin(a) + dy * math.cos(a)
        return W / 2 + rx / mpp, H / 2 - ry / mpp
    # vignette
    # street labels
    lb = cfg.get("label_below_m", 2200)
    if roads and view < lb:
        al = int(255 * min(1, (lb - view) / (lb * 0.35)))
        placed = []; n = 0
        if cfg.get("pin") is not None: placed.append(to_px(*merc(*cfg.get("pin_at", cfg["center"]))))
        cand = []
        for name, mt, pts in roads:
            P = [to_px(*p) for p in pts]
            inside = [(x, y) for x, y in P if 140 < x < W - 140 and 140 < y < H - 160]
            if len(inside) < 2: continue
            L = sum(math.dist(P[k], P[k + 1]) for k in range(len(P) - 1))
            cand.append((("S1100" in mt or "S1200" in mt) * 1e6 + L, name, P, inside))
        cand.sort(reverse=True); seen = set()
        for _, name, P, inside in cand:
            if name in seen or n >= cfg.get("max_labels", 7): continue
            for k in range(len(P) - 1):
                d.line([P[k], P[k + 1]], fill=(255, 255, 255, int(al * 0.55)), width=3)
            x, y = inside[len(inside) // 2]
            if any(math.dist((x, y), q) < 230 for q in placed): continue
            f = F("SemiBold", 30); tw = d.textlength(name, font=f)
            d.rounded_rectangle((x - tw / 2 - 12, y - 22, x + tw / 2 + 12, y + 22), 10, fill=(9, 16, 32, int(al * 0.78)))
            d.text((x - tw / 2, y - 18), name, font=f, fill=(241, 245, 249, al))
            placed.append((x, y)); seen.add(name); n += 1
    # pin: appears for the last 40%
    if cfg.get("pin") is not None and u > 0.55:
        pa = min(1, (u - 0.55) / 0.2); al = int(255 * pa)
        px, py = to_px(*merc(*cfg.get("pin_at", cfg["center"])))
        r = 16 + 8 * (1 - pa)
        d.ellipse((px - r * 2.4, py - r * 2.4, px + r * 2.4, py + r * 2.4), outline=(249, 115, 22, int(al * 0.6)), width=4)
        d.ellipse((px - r, py - r, px + r, py + r), fill=(249, 115, 22, al), outline=(255, 255, 255, al), width=4)
        if cfg["pin"]:
            f = F("Bold", 38); tw = d.textlength(cfg["pin"], font=f)
            bx = min(max(px - tw / 2, 40), W - tw - 64); by = py - r * 2.4 - 74
            d.rounded_rectangle((bx - 16, by - 8, bx + tw + 16, by + 52), 12, fill=(249, 115, 22, al))
            d.text((bx, by), cfg["pin"], font=f, fill=(255, 255, 255, al))
    # scale bar so viewers can feel how close we are
    sb = [50, 100, 200, 500, 1000, 2000]
    m = min(sb, key=lambda s: abs(s / mpp - 220))
    x0, y0 = 60, H - 70
    d.line([(x0, y0), (x0 + m / mpp, y0)], fill=(255, 255, 255, 230), width=5)
    lab = f"{m} m" if m < 1000 else f"{m // 1000} km"
    d.text((x0, y0 - 44), lab, font=F("SemiBold", 28), fill=(255, 255, 255, 230))
    return out

N = int(SEC * FPS)
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium", cfg["out"]],
                     stdin=subprocess.PIPE)
for i in range(N):
    p.stdin.write(frame(i / (N - 1)).tobytes())
p.stdin.close(); p.wait()
print("ok", cfg["out"], N, "frames")
