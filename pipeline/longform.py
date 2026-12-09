"""Long-form episode assembler (16:9, 1920x1080; frame rate from the timeline's "fps", default 30).
A timeline JSON lists blocks; each block = optional narration clip + one or more visuals
(videos, Blender renders, photos, generated cards) + text layers (headline, kinetic words,
captions from the narration text, source credit) + optional natural sound.
Usage: python3 longform.py <timeline.json>  [--only i,j]  (renders block segments, then joins)
"""
import sys, os, json, math, re, subprocess, hashlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

W, H, FPS = 1920, 1080, 30
FD = "/usr/share/fonts/opentype/inter"
NAVY = (9, 16, 32); INK = (241, 245, 249); SUB = (203, 213, 225); ORANGE = (249, 115, 22)
TEAL = (52, 211, 153); BLUE = (56, 189, 248)


def F(w, s): return ImageFont.truetype(f"{FD}/Inter-{w}.otf", s)
def run(*a): subprocess.run([str(x) for x in a], check=True)
def probe_dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def is_portrait(p):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height:stream_side_data=rotation", "-of", "json", p]).decode()
    s = json.loads(out)["streams"][0]; w, h = s["width"], s["height"]
    rot = 0
    for sd in s.get("side_data_list", []) or []:
        if "rotation" in sd: rot = abs(int(sd["rotation"]))
    if rot in (90, 270): w, h = h, w
    return h > w


# ---------------------------------------------------------------- cards (PIL)
def card_bg(accent=ORANGE):
    t = np.linspace(0, 1, H)[:, None, None]
    arr = (np.array(NAVY) * (1 - t) + np.array((17, 30, 52)) * t) * np.ones((H, W, 3))
    yy, xx = np.mgrid[0:H, 0:W]
    d = np.sqrt((xx - W * 0.85) ** 2 + (yy - H * 0.1) ** 2) / W
    g = np.clip(1 - d * 1.5, 0, 1) ** 2 * 0.25
    arr = arr + g[..., None] * (np.array(accent) - arr)
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im, "RGBA")
    for x in range(0, W, 96): dr.line([(x, 0), (x, H)], fill=(255, 255, 255, 10))
    for y in range(0, H, 96): dr.line([(0, y), (W, y)], fill=(255, 255, 255, 10))
    return im


def card_base(spec, accent=ORANGE):
    """Card background (Dec 9, 2026 refresh, owner: cards looked the same every time). With "bg" (a photo path, or
    {"video": path, "t": seconds} for a Blender/flyover still) the card sits on that picture, darkened on the text side;
    without it, the classic navy gradient. "bg_mode": "side" (default; text left, picture clear on the right) or "full"."""
    bg = spec.get("bg")
    if not bg: return card_bg(accent)
    if isinstance(bg, dict):
        fr = os.path.join(os.path.dirname(os.path.abspath(bg["video"])), f"_still_{os.path.basename(bg['video'])}_{bg.get('t', 1.0)}.png")
        if not os.path.exists(fr):
            run("ffmpeg", "-y", "-loglevel", "error", "-ss", bg.get("t", 1.0), "-i", bg["video"], "-frames:v", "1", fr)
        src = Image.open(fr)
    else:
        src = Image.open(bg)
    src = src.convert("RGB"); sw, sh = src.size; s_ = max(W / sw, H / sh)
    src = src.resize((int(sw * s_ + 1), int(sh * s_ + 1)), Image.LANCZOS)
    fx, fy = spec.get("bg_focus", [0.5, 0.5])
    x0 = int((src.width - W) * fx); y0 = int((src.height - H) * fy)
    arr = np.asarray(src.crop((x0, y0, x0 + W, y0 + H))).astype(np.float32)
    xx = np.linspace(0, 1, W)[None, :, None]; yy = np.linspace(0, 1, H)[:, None, None]
    if spec.get("bg_mode", "side") == "full" or spec["type"] in ("timeline", "bars"):
        a = np.full((1, W, 1), 0.8, np.float32)
    else:
        a = np.clip(0.95 - np.clip((xx - 0.42) / 0.5, 0, 1) * 0.7, 0.25, 0.95)
    a = np.clip(a + 0.25 * np.clip((yy - 0.8) / 0.2, 0, 1) + 0.15 * np.clip((0.12 - yy) / 0.12, 0, 1), 0, 0.97)
    arr = arr * (1 - a) + np.array(NAVY, np.float32) * a
    im = Image.fromarray(arr.clip(0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im, "RGBA")
    dr.rectangle([0, 0, 10, H], fill=accent + (255,))   # accent edge
    return im


def text_w(spec, m=160):
    """Text column width: narrower on side-mode photo cards so the picture stays visible on the right."""
    if spec.get("bg") and spec.get("bg_mode", "side") == "side" and spec["type"] not in ("timeline", "bars"):
        return int(W * 0.56) - m
    return W - 2 * m


def draw_bars(d, spec, acc, prog_title, progs, m=160):
    """Bar chart card: {"type": "bars", "title": ..., "rows": [[label, value, "display"], ...], "note": ...}.
    progs: 0..1 per row (bar growth). The exact figure is shown from the row's first frame (owner rule: no on-screen
    number may ever be wrong, so no count-up that a short card could cut off mid-way)."""
    ft = 84
    while ft > 52 and d.textlength(spec["title"], font=F("Black", ft)) > W - 2 * m: ft -= 4
    d.text((m, 200 + (84 - ft) // 2), spec["title"], font=F("Black", ft), fill=INK + (int(255 * prog_title),))
    d.rectangle([m, 320, m + 140, 328], fill=acc + (int(255 * prog_title),))
    rows = spec["rows"]; vmax = max(r[1] for r in rows) or 1
    x0 = m + 560; x1 = W - m - 260; y = 420; gap = min(150, int(400 / max(1, len(rows))))
    for i, (label, val, disp) in enumerate(rows):
        p = max(0.0, min(1.0, progs[i])); e = 1 - (1 - p) ** 3
        if p <= 0: y += gap; continue
        a = int(255 * min(1.0, p * 4))
        col = acc if i == len(rows) - 1 else (148, 163, 184)
        d.text((m, y + 10), label, font=F("SemiBold", 46), fill=INK + (a,))
        bw = (x1 - x0) * (val / vmax) * e
        d.rounded_rectangle([x0, y + 6, x0 + max(12, bw), y + 66], 12, fill=col + (a,))
        d.text((x0 + max(12, bw) + 24, y + 4), disp, font=F("Black", 56), fill=INK + (a,))
        y += gap
    if spec.get("note"):
        d.text((m, 420 + gap * len(rows) + 20), spec["note"], font=F("Medium", 36), fill=SUB + (int(255 * prog_title),))


def list_font(d, spec, tw, m=160):
    """List item font/spacing that keeps the last line above the caption zone (y < 860)."""
    for sz, lh, gap in ((54, 70, 34), (48, 62, 28), (44, 56, 22)):
        y = 400
        for b in spec["items"]: y += lh * len(wrap(d, b, F("SemiBold", sz), tw - 80)) + gap
        if y - gap <= 860: return sz, lh, gap
    return 44, 56, 22


def wrap(dr, text, fnt, maxw):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if dr.textlength(t, font=fnt) <= maxw: cur = t
            else: out.append(cur); cur = w
        out.append(cur)
    return out


def source_tag(d, spec, acc):
    """Prominent source line at the top of a data card (timeline flag "source_tags", owner Dec 7, 2026: viewers
    who see the AI label should see right away where every number comes from). Pill + text, shrunk to fit."""
    src = spec.get("source")
    if not src or spec["type"] not in ("stat", "list", "timeline", "bars"): return
    m, y = 160, 92
    fp = F("Black", 26); pw = d.textlength("SOURCE", font=fp) + 36
    d.rounded_rectangle([m, y, m + pw, y + 44], 22, fill=acc)
    d.text((m + 18, y + 8), "SOURCE", font=fp, fill=NAVY)
    sz = 32
    while sz > 20 and d.textlength(src, font=F("Medium", sz)) > W - 2 * m - pw - 24: sz -= 1
    d.text((m + pw + 20, y + 22), src, font=F("Medium", sz), fill=(226, 232, 240), anchor="lm")


def make_card(spec, path):
    kind = spec["type"]; acc = {"orange": ORANGE, "teal": TEAL, "blue": BLUE}.get(spec.get("accent", "orange"), ORANGE)
    im = card_base(spec, acc); d = ImageDraw.Draw(im, "RGBA"); m = 160; tw = text_w(spec, m)
    if kind == "title":
        d.rounded_rectangle([m, 360, m + 18, 470], 4, fill=ORANGE)
        f = F("Black", 120); y = 340
        for l in wrap(d, spec["title"], f, W - 2 * m - 60): d.text((m + 50, y), l, font=f, fill=INK); y += 130
        if spec.get("sub"): d.text((m + 50, y + 20), spec["sub"], font=F("SemiBold", 52), fill=SUB)
    elif kind == "section":
        f1 = F("Black", 40); tw = d.textlength(spec["tag"], font=f1)
        d.rounded_rectangle([m, 400, m + tw + 60, 470], 35, fill=acc)
        d.text((m + 30, 412), spec["tag"], font=f1, fill=NAVY)
        f = F("Black", 110); y = 500
        for l in wrap(d, spec["title"], f, W - 2 * m): d.text((m, y), l, font=f, fill=INK); y += 120
    elif kind == "quote":
        d.text((m - 20, 170), "“", font=F("Black", 260), fill=acc)
        f = F("Bold", 76); y = 360
        for l in wrap(d, spec["quote"], f, W - 2 * m): d.text((m, y), l, font=f, fill=INK); y += 96
        d.text((m, y + 40), spec["by"], font=F("SemiBold", 40), fill=SUB)
        if spec.get("source"): d.text((m, y + 100), spec["source"], font=F("Medium", 30), fill=(148, 163, 184))
    elif kind == "list":
        d.text((m, 200), spec["title"], font=F("Black", 84), fill=INK)
        d.rectangle([m, 320, m + 140, 328], fill=acc)
        sz, lh, gp = list_font(d, spec, tw, m); f = F("SemiBold", sz); y = 400
        for b in spec["items"]:
            d.rounded_rectangle([m, y + 16, m + 26, y + 42], 6, fill=acc)
            for l in wrap(d, b, f, tw - 80): d.text((m + 60, y), l, font=f, fill=INK); y += lh
            y += gp
    elif kind == "stat":
        d.text((m, 250), spec.get("label", "").upper(), font=F("Bold", 44), fill=acc)
        sz = 230   # shrink long figures (e.g. "$1,373 → $1,570") so they never run off the right edge
        while sz > 110 and d.textlength(spec["big"], font=F("Black", sz)) > tw: sz -= 6
        d.text((m, 310 + (230 - sz) * 0.55), spec["big"], font=F("Black", sz), fill=INK)
        y = 600
        for l in spec.get("lines", []):
            for ll_ in wrap(d, l, F("SemiBold", 52), tw): d.text((m, y), ll_, font=F("SemiBold", 52), fill=SUB); y += 74
    elif kind == "bars":
        draw_bars(d, spec, acc, 1.0, [1.0] * len(spec["rows"]))
    elif kind == "timeline":
        d.text((m, 200), spec["title"], font=F("Black", 84), fill=INK)
        pts = spec["points"]; x0, x1, yl = m + 230, W - m - 230, 620
        d.line([(x0, yl), (x1, yl)], fill=(71, 85, 105), width=8)
        for i, (big, small) in enumerate(pts):
            x = x0 + (x1 - x0) * i / max(1, len(pts) - 1)
            col = acc if i == len(pts) - 1 else INK
            d.ellipse([x - 26, yl - 26, x + 26, yl + 26], fill=col)
            d.text((x, yl - 80), big, font=F("Black", 64), fill=col, anchor="ms")
            d.text((x, yl + 90), small, font=F("SemiBold", 40), fill=SUB, anchor="ma")
    source_tag(d, spec, acc)
    if spec.get("footer"): d.text((W - 60, H - 50), spec["footer"], font=F("Medium", 26), fill=(148, 163, 184), anchor="rs")
    im.save(path)


# ---------------------------------------------------------------- overlay PNGs
def scrims(tmp):
    top = os.path.join(tmp, "scrim_top.png"); left = os.path.join(tmp, "scrim_left.png"); bot = os.path.join(tmp, "scrim_bot.png")
    if not os.path.exists(top):
        a = np.zeros((H, W, 4), np.uint8); a[..., :3] = NAVY
        y = np.arange(H); a[..., 3] = (np.clip(1 - y / 270, 0, 1) ** 1.6 * 205)[:, None]
        Image.fromarray(a).save(top)
        b = np.zeros((H, W, 4), np.uint8); b[..., :3] = NAVY
        x = np.arange(W); b[..., 3] = (np.clip(1 - x / (W * 0.5), 0, 1) ** 1.5 * 200)[None, :]
        Image.fromarray(b).save(left)
        c = np.zeros((H, W, 4), np.uint8); c[..., :3] = NAVY
        c[..., 3] = (np.clip((y - (H - 260)) / 260, 0, 1) ** 1.5 * 150)[:, None]
        Image.fromarray(c).save(bot)
    return top, left, bot


# ---------------------------------------------------------------- captions
def caption_chunks(text, maxc=44):
    words = text.replace("—", "-").split(); out, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) > maxc and cur: out.append(cur); cur = w
        else: cur = t
        if re.search(r"[.?!:]$", w) and len(cur) > 18: out.append(cur); cur = ""
    if cur: out.append(cur)
    return out


def esc_path(p): return p.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def drawtext(tmp, text, x, y, size, font="Bold", color="white", a=0.0, b=1e9, fade=0.25, box=None, alpha_max=1.0):
    h = hashlib.md5(text.encode()).hexdigest()[:10]; tf = os.path.join(tmp, f"t_{h}.txt")
    open(tf, "w").write(text)
    alpha = f"{alpha_max}*if(lt(t,{a}+{fade}),max(0,(t-{a})/{fade}),if(gt(t,{b}-{fade}),max(0,({b}-t)/{fade}),1))"
    s = (f"drawtext=fontfile={FD}/Inter-{font}.otf:textfile='{esc_path(tf)}':x={x}:y={y}:fontsize={size}:expansion=none"
         f":fontcolor={color}:alpha='{alpha}':enable='between(t,{a},{b})'")
    if box: s += f":box=1:boxcolor={box}:boxborderw=18"
    return s


# ---------------------------------------------------------------- block renderer
def probe_fps(src):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate",
                        "-of", "csv=p=0", src], capture_output=True, text=True).stdout.strip().strip(",")
    try:
        a, b = r.split("/"); return float(a) / float(b)
    except Exception:
        return 30.0


def visual_filter(i, v, alloc, vin):
    """returns (input_args, filter_string producing [v{i}])"""
    args, fl = [], ""
    if "video" in v:
        src = v["video"]; ss = v.get("ss", 0.0)
        avail = probe_dur(src) - ss
        ln = min(v.get("len", avail), avail)
        f = alloc / ln
        if probe_fps(src) / f < FPS * 0.8:
            print(f"  warn: {os.path.basename(src)} slowed x{f:.2f} -> ~{probe_fps(src) / f:.0f} fps (choppy; lengthen the clip or smooth it with pipeline/smooth.py)")
        args = ["-ss", f"{ss}", "-t", f"{ln + 0.2}", "-i", src]
        base = f"[{vin}:v]setpts=PTS-STARTPTS,setpts={f:.5f}*PTS,fps={FPS}"
        if is_portrait(src):
            fl = (f"{base},split[a{i}][b{i}];[a{i}]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                  f"gblur=sigma=40,eq=brightness=-0.12:saturation=0.8[bg{i}];[b{i}]scale=-2:{H}[fg{i}];"
                  f"[bg{i}][fg{i}]overlay=(W-w)/2:0,trim=duration={alloc},setsar=1[v{i}]")
        else:
            fl = (f"{base},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
                  f"trim=duration={alloc},setsar=1[v{i}]")
    else:  # image or card: slow push-in / pan
        src = v["image"]; n = int(alloc * FPS) + 1
        z0, z1 = v.get("zoom", [1.0, 1.08]); px = v.get("pan", [0.5, 0.5, 0.5, 0.5])
        args = ["-loop", "1", "-t", f"{alloc + 0.2}", "-i", src]
        zexpr = f"{z0}+({z1}-{z0})*on/{n}"
        xexpr = f"(iw-iw/zoom)*({px[0]}+({px[2]}-{px[0]})*on/{n})"; yexpr = f"(ih-ih/zoom)*({px[1]}+({px[3]}-{px[1]})*on/{n})"
        pre = f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2}"
        if v.get("portrait_fill"):
            pre = (f"split[pa{i}][pb{i}];[pa{i}]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},gblur=sigma=60,"
                   f"eq=brightness=-0.12[pbg{i}];[pb{i}]scale=-2:{H*2}[pfg{i}];[pbg{i}][pfg{i}]overlay=(W-w)/2:0")
        fl = (f"[{vin}:v]{pre},zoompan=z='{zexpr}':x='{xexpr}':y='{yexpr}':d={n}:s={W}x{H}:fps={FPS},"
              f"trim=duration={alloc},setsar=1[v{i}]")
    return args, fl


def render_block(k, b, cfg, tmp):
    out = os.path.join(tmp, f"blk_{k:03d}.mp4")
    pad0, pad1 = b.get("pad", [0.35, 0.55])
    narr = os.path.join(cfg["audio_dir"], b["narr"] + ".mp3") if b.get("narr") else None
    if narr and cfg.get("trim_narration"):   # cut dead air at the start/end of each voice clip
        tr = os.path.join(tmp, f"trim_{b['narr']}_{int(os.path.getmtime(narr))}_{os.path.getsize(narr)}.wav")   # new audio never reuses a stale trim
        if not os.path.exists(tr):
            sr = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04"
            run("ffmpeg", "-y", "-loglevel", "error", "-i", narr, "-af", f"{sr},areverse,{sr},areverse", "-ar", "48000", tr)
        narr = tr
    nd = probe_dur(narr) if narr else 0.0
    D = b.get("dur", nd + pad0 + pad1)
    vis = b["visuals"]
    wts = [v.get("weight", 1.0) for v in vis]; allocs = [D * w / sum(wts) for w in wts]
    reveals = []   # lively mode: block times at which card items appear (for the tick sound)
    t_off = 0.0
    tagged = False   # source_tags: the block's source credit moves onto its data cards (top tag instead of corner line)
    if cfg.get("source_tags") and b.get("credit"):
        src = re.sub(r"^Sources?:\s*", "", b["credit"])
        for v in vis:
            if "card" in v and v["card"]["type"] in ("stat", "list", "timeline", "bars"):
                v["card"] = dict(v["card"]); v["card"].setdefault("source", src)
        tagged = all("card" in v and v["card"].get("source") for v in vis)
    for j, (v, al) in enumerate(zip(vis, allocs)):
        if "card" in v:
            anim = None
            if cfg.get("lively"):   # animated card: items slide in as the narrator reaches them
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lively
                anim = lively.animated_card(sys.modules[__name__], v["card"], al, tmp, f"{k:03d}_{j}",
                                            b.get("text", ""), nd, pad0, t_off)
            if anim:
                v.pop("image", None); v["video"], v["ss"], v["len"] = anim[0], 0.0, al
                reveals += [t_off + t for t in anim[1]]
            else:
                p = os.path.join(tmp, f"card_{k:03d}_{j}.png"); make_card(v["card"], p)
                v.setdefault("zoom", [1.0, 1.035]); v["image"] = p
        t_off += al
    args, fls = [], []
    for i, (v, al) in enumerate(zip(vis, allocs)):
        a, f = visual_filter(i, v, al, i); args += a; fls.append(f)
    nv = len(vis); idx = nv
    top, left, bot = scrims(tmp)
    args += ["-loop", "1", "-i", top, "-loop", "1", "-i", left, "-loop", "1", "-i", bot]
    i_top, i_left, i_bot = idx, idx + 1, idx + 2; idx += 3
    chain = "".join(f"[v{i}]" for i in range(nv)) + f"concat=n={nv}:v=1:a=0[vc]"
    fls.append(chain)
    cur = "vc"
    kin = b.get("kinetic"); head = b.get("headline")
    caps = [] if b.get("no_captions") or not narr else caption_chunks(b.get("text", ""))
    # scrims
    if head:
        fls.append(f"[{cur}][{i_top}:v]overlay=0:0:shortest=1[s1]"); cur = "s1"
    if kin:
        ka = kin.get("at", 0.6); kb = min(D, ka + kin.get("step", 0.4) * len(kin["words"]) + kin.get("hold", 2.0))
        fls.append(f"[{cur}][{i_left}:v]overlay=0:0:shortest=1:enable='between(t,{ka},{kb + 0.3})'[s2]"); cur = "s2"
    if caps:
        fls.append(f"[{cur}][{i_bot}:v]overlay=0:0:shortest=1[s3]"); cur = "s3"
    dts = []
    if head:
        h1, h2 = (head + [""])[:2]
        dts.append(f"drawbox=x=64:y=62:w=14:h=56:color=0xF97316@1:t=fill:enable='between(t,0.2,{D})'")
        dts.append(drawtext(tmp, h1, 96, 60, 50, "Black", "0xF1F5F9", 0.2, D))
        if h2: dts.append(drawtext(tmp, h2, 96, 122, 32, "SemiBold", "0xCBD5E1", 0.4, D))
    if kin:
        words = kin["words"]; ka = kin.get("at", 0.6); st = kin.get("step", 0.4)
        kb = min(D, ka + st * len(words) + kin.get("hold", 2.0))
        size = kin.get("size", 150 if len(words) <= 4 else 118); lh = int(size * 1.02)
        y0 = (H - lh * len(words)) // 2 - 40
        for wi, wd in enumerate(words):
            col = "0xF97316" if (wd.endswith("?") or wd.endswith("!") or wd.startswith("$") or wi == len(words) - 1 and kin.get("last_orange", True)) else "0xF1F5F9"
            kw = {"box": kin["box"]} if kin.get("box") else {}   # optional dark backing over busy 3D frames
            dts.append(drawtext(tmp, wd, kin.get("x", 110), y0 + wi * lh, size, "Black", col, ka + wi * st, kb, fade=0.2, **kw))
    if caps and nd > 0:
        tot = sum(len(c) + 3 for c in caps); t = pad0
        for c in caps:
            dd = nd * (len(c) + 3) / tot
            dts.append(drawtext(tmp, c, "(w-tw)/2", H - 150, 44, "SemiBold", "0xFFFFFF", t, t + dd, fade=0.08, box="0x091020@0.55"))
            t += dd
    if b.get("credit") and not tagged:
        wins, t0 = [], 0.0   # mixed block: corner credit only while the untagged visuals (photos, flyovers) are on screen
        for v, al in zip(vis, allocs):
            if not ("card" in v and v["card"].get("source")):
                if wins and abs(wins[-1][1] - t0) < 1e-6: wins[-1][1] = t0 + al
                else: wins.append([t0, t0 + al])
            t0 += al
        if not any("card" in v and v["card"].get("source") for v in vis): wins = [[0.0, D]]
        for a_, b_ in wins:
            dts.append(drawtext(tmp, b["credit"], f"w-tw-40", b.get("credit_y", H - 46), 24, "Medium", "0xCBD5E1", a_, b_, fade=0.3, alpha_max=0.9))
    t0 = 0.0
    for v, al in zip(vis, allocs):   # per-visual credit (e.g. a photo's author and license), shown only while it is on screen
        if v.get("credit"):
            y = b.get("credit_y", H - 46) - (34 if b.get("credit") else 0)
            dts.append(drawtext(tmp, v["credit"], "w-tw-40", y, 24, "Medium", "0xCBD5E1", t0 + 0.1, t0 + al, fade=0.3, alpha_max=0.9))
        t0 += al
    for extra in b.get("texts", []):   # free-positioned text: {text,x,y,size,font,color,at,until}
        dts.append(drawtext(tmp, extra["text"], extra.get("x", 110), extra.get("y", 300), extra.get("size", 60),
                            extra.get("font", "Black"), extra.get("color", "0xF1F5F9"), extra.get("at", 0.3),
                            extra.get("until", D), box=extra.get("box")))
    if dts:
        fls.append(f"[{cur}]" + ",".join(dts) + "[vo]"); cur = "vo"
    fls.append(f"[{cur}]format=yuv420p,trim=duration={D}[vout]")
    # audio
    aparts = []
    if narr:
        args += ["-i", narr]; ia = idx; idx += 1
        aparts.append(f"[{ia}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(pad0*1000)}|{int(pad0*1000)}[an]")
    nat = b.get("natural")
    if nat:
        args += ["-ss", f"{nat.get('ss', 0)}", "-t", f"{D + 0.2}", "-i", nat["src"]]; ib = idx; idx += 1
        aparts.append(f"[{ib}:a]aresample=48000,aformat=channel_layouts=stereo,volume={nat.get('gain', -14)}dB,"
                      f"afade=t=in:d=0.3,afade=t=out:st={max(0, D - 0.5)}:d=0.5[nat]")
    if cfg.get("lively") and (k > 0 or reveals):   # quiet whoosh on the cut + a light tick per card reveal
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lively
        sp = lively.sfx_track(os.path.join(tmp, f"sfx_{k:03d}.wav"), D, whoosh_at=0.0 if k > 0 else None, ticks=reveals)
        args += ["-i", sp]; isx = idx; idx += 1
        aparts.append(f"[{isx}:a]aresample=48000,aformat=channel_layouts=stereo[sfx]")
    if not aparts:
        args += ["-f", "lavfi", "-t", f"{D}", "-i", "anullsrc=r=48000:cl=stereo"]; ib = idx; idx += 1
        aparts.append(f"[{ib}:a]anull[nat]")
    labels = "".join(x[x.rindex("["):] for x in aparts)
    aparts.append(f"{labels}amix=inputs={len(aparts)}:normalize=0,apad,atrim=duration={D}[aout]")
    fls += aparts
    run("ffmpeg", "-y", "-loglevel", "error", *args, "-filter_complex", ";".join(fls),
        "-map", "[vout]", "-map", "[aout]", "-r", FPS, "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{D}", out)
    return out, D


def main():
    global FPS
    tl = json.load(open(sys.argv[1]))
    FPS = int(tl.get("fps", 30))
    only = None
    if "--only" in sys.argv: only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    tmp = tl.get("tmp", os.path.splitext(tl["out"])[0] + "_build"); os.makedirs(tmp, exist_ok=True)
    narr_text = {p["id"]: p["text"] for p in json.load(open(tl["narration_json"]))}
    parts, t = [], 0.0; chapters = []
    for k, b in enumerate(tl["blocks"]):
        if b.get("narr"): b.setdefault("text", narr_text[b["narr"]])
        if b.get("chapter"): chapters.append((t, b["chapter"]))
        p = os.path.join(tmp, f"blk_{k:03d}.mp4")
        if only is None or k in only or not os.path.exists(p):
            p, d = render_block(k, b, tl, tmp); print(f"block {k:02d} {d:5.1f}s {b.get('narr', b.get('label', ''))}", flush=True)
        else:
            d = probe_dur(p)
        parts.append(p); t += d
    lst = os.path.join(tmp, "list.txt"); open(lst, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    joined = os.path.join(tmp, "joined.mp4")
    run("ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined)
    run("ffmpeg", "-y", "-loglevel", "error", "-i", joined, "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", tl["out"])
    meta = {"duration": t, "chapters": [[round(a, 1), c] for a, c in chapters]}
    json.dump(meta, open(os.path.splitext(tl["out"])[0] + "_meta.json", "w"), indent=1)
    if tl.get("music"):   # quiet, ducked background music bed (pipeline/music_bed.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import music_bed
        nomusic = os.path.join(tmp, "nomusic.mp4"); os.replace(tl["out"], nomusic)
        music_bed.build(nomusic, meta, tl["music"], tl["out"])
    print("episode ok", tl["out"], f"{t/60:.1f} min")


if __name__ == "__main__":
    main()
