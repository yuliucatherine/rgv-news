"""'Lively' mode for long-form episodes (timeline flag "lively": true).
Turns a static card into an animated clip: the card's title is on screen first, then each list item / stat line /
timeline point slides up and fades in when the narrator reaches it (keyword-matched against the narration text,
evenly spaced when no match). The background drifts slowly so the frame is never frozen. Also builds a quiet
sound-design track per block: a soft whoosh on the cut into the block and a light tick on each reveal.
Nothing here changes what a card says: the layers are drawn with the same text, fonts and positions as make_card.
"""
import os, re, math, wave, subprocess
import numpy as np
from PIL import Image, ImageDraw

MONTHS = {"jan": "january", "feb": "february", "mar": "march", "apr": "april", "jun": "june", "jul": "july",
          "aug": "august", "sep": "september", "sept": "september", "oct": "october", "nov": "november", "dec": "december"}
STOP = set("the a an of and or to in on for with from by at is are was were its it this that as be has have had not no "
           "per about than more most part new city county state".split())


def _norm(w):
    w = re.sub(r"[^a-z0-9$%]", "", w.lower().replace(",", ""))
    return MONTHS.get(w, w)


def _keys(text):
    out = []
    for w in re.split(r"[\s/()\-:;,]+", text):
        n = _norm(w)
        if not n or n in STOP: continue
        if re.search(r"\d", n) or len(n) >= 5 or n in MONTHS.values(): out.append(n.strip("$%") or n)
    return out


def reveal_times(items, narr_text, nd, pad0, t0, alloc, first=0.7, fixed=0):
    """When (seconds from the card's own start) each item should appear: the narration moment its keywords are
    spoken (character-proportional estimate, same as the captions), kept in order; even spacing as fallback."""
    words = narr_text.split(); normw = [_norm(w).strip("$%") for w in words]
    cum, c = [], 0
    for w in words: cum.append(c); c += len(w) + 1
    total = max(1, c)
    found, last = [], -1
    for it in items:
        pos = None
        for kk in _keys(it):
            for wi in range(last + 1, len(normw)):
                if normw[wi] and (normw[wi] == kk or (len(kk) >= 5 and normw[wi].startswith(kk[:5]))):
                    pos = wi; break
            if pos is not None: break
        if pos is not None: last = pos
        found.append(None if pos is None else pad0 + nd * cum[pos] / total - t0 - 0.25)
    # every item must be on screen at least ~1.5 s before the card ends (QC Dec 6: a stat card's lines were
    # pushed into the last 0.8 s and never readable); leading items in `fixed` show at `first` (a stat's big number)
    n = len(items); limit = max(first + 0.3, min(alloc - 1.5, alloc * 0.85))
    for i in range(min(fixed, n)): found[i] = first
    if n and found[0] is not None: found[0] = min(found[0], first + 1.6)   # never leave a card empty for long
    even = [first + (limit - first) * i / max(1, n - 1) for i in range(n)] if n > 1 else [first]
    out, prev = [], first - 0.6
    for i, t in enumerate(found):
        t = even[i] if t is None or t < prev + 0.6 or t > limit else t
        out.append(max(t, prev + 0.6, first)); prev = out[-1]
    if out and out[-1] > limit: out = even   # ordering pushed items past the limit: fall back to even spacing
    return [min(t, limit) for t in out]


def card_layers(L, spec):
    """(base RGB image, [(RGBA layer, text)]) for a card spec, mirroring longform.make_card's layout."""
    F, W, H, wrap = L.F, L.W, L.H, L.wrap
    INK, SUB, NAVY, ORANGE = L.INK, L.SUB, L.NAVY, L.ORANGE
    kind = spec["type"]; acc = {"orange": L.ORANGE, "teal": L.TEAL, "blue": L.BLUE}.get(spec.get("accent", "orange"), ORANGE)
    base = L.card_base(spec, acc).convert("RGBA"); d = ImageDraw.Draw(base, "RGBA"); m = 160; tw = L.text_w(spec, m)
    layers = []
    def new():
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); return im, ImageDraw.Draw(im, "RGBA")
    if kind == "list":
        d.text((m, 200), spec["title"], font=F("Black", 84), fill=INK)
        d.rectangle([m, 320, m + 140, 328], fill=acc)
        sz, lh, gp = L.list_font(d, spec, tw, m); f = F("SemiBold", sz); y = 400
        for b in spec["items"]:
            im, dd = new()
            dd.rounded_rectangle([m, y + 16, m + 26, y + 42], 6, fill=acc)
            for l in wrap(dd, b, f, tw - 80): dd.text((m + 60, y), l, font=f, fill=INK); y += lh
            y += gp; layers.append((im, b))
    elif kind == "stat":
        d.text((m, 250), spec.get("label", "").upper(), font=F("Bold", 44), fill=acc)
        sz = 230
        while sz > 110 and d.textlength(spec["big"], font=F("Black", sz)) > tw: sz -= 6
        im, dd = new(); dd.text((m, 310 + (230 - sz) * 0.55), spec["big"], font=F("Black", sz), fill=INK)
        layers.append((im, spec["big"] + " " + spec.get("label", "")))
        y = 600
        for l in spec.get("lines", []):
            im, dd = new()
            for ll_ in wrap(dd, l, F("SemiBold", 52), tw): dd.text((m, y), ll_, font=F("SemiBold", 52), fill=SUB); y += 74
            layers.append((im, l))
    elif kind == "timeline":
        d.text((m, 200), spec["title"], font=F("Black", 84), fill=INK)
        pts = spec["points"]; x0, x1, yl = m + 230, W - m - 230, 620
        d.line([(x0, yl), (x1, yl)], fill=(71, 85, 105), width=8)
        for i, (big, small) in enumerate(pts):
            im, dd = new(); x = x0 + (x1 - x0) * i / max(1, len(pts) - 1)
            col = acc if i == len(pts) - 1 else INK
            dd.ellipse([x - 26, yl - 26, x + 26, yl + 26], fill=col)
            dd.text((x, yl - 80), big, font=F("Black", 64), fill=col, anchor="ms")
            dd.text((x, yl + 90), small, font=F("SemiBold", 40), fill=SUB, anchor="ma")
            layers.append((im, f"{big} {small}"))
    elif kind == "section":
        f1 = F("Black", 40); tw = d.textlength(spec["tag"], font=f1)
        d.rounded_rectangle([m, 400, m + tw + 60, 470], 35, fill=acc)
        d.text((m + 30, 412), spec["tag"], font=f1, fill=NAVY)
        im, dd = new(); f = F("Black", 110); y = 500
        for l in wrap(dd, spec["title"], f, W - 2 * m): dd.text((m, y), l, font=f, fill=INK); y += 120
        layers.append((im, spec["title"]))
    elif kind == "quote":
        d.text((m - 20, 170), "“", font=F("Black", 260), fill=acc)
        im, dd = new(); f = F("Bold", 76); y = 360
        for l in wrap(dd, spec["quote"], f, W - 2 * m): dd.text((m, y), l, font=f, fill=INK); y += 96
        layers.append((im, spec["quote"]))
        im, dd = new(); dd.text((m, y + 40), spec["by"], font=F("SemiBold", 40), fill=SUB)
        if spec.get("source"): dd.text((m, y + 100), spec["source"], font=F("Medium", 30), fill=(148, 163, 184))
        layers.append((im, spec["by"]))
    else:   # title and anything else: static
        return None
    L.source_tag(d, spec, acc)   # on the base layer: the source is on screen from the card's first frame
    if spec.get("footer"): d.text((W - 60, H - 50), spec["footer"], font=F("Medium", 26), fill=(148, 163, 184), anchor="rs")
    return base.convert("RGB"), layers


def animated_bars(L, spec, alloc, tmp, tag, narr_text, nd, pad0, t0):
    """Bar chart that grows and counts up as the narrator reaches each row (Dec 9, 2026 card refresh)."""
    W, H = L.W, L.H; fps = min(L.FPS, 30)
    acc = {"orange": L.ORANGE, "teal": L.TEAL, "blue": L.BLUE}.get(spec.get("accent", "orange"), L.ORANGE)
    base = L.card_base(spec, acc).convert("RGBA"); L.source_tag(ImageDraw.Draw(base, "RGBA"), spec, acc)
    rows = spec["rows"]
    times = reveal_times([f"{r[0]} {r[2]}" for r in rows], narr_text or "", nd, pad0, t0, alloc, first=0.7)
    times = [min(t, max(0.3, alloc - 1.6 - 0.4 * (len(rows) - 1 - i))) for i, t in enumerate(times)]   # every row fully drawn well before the card ends
    out = os.path.join(tmp, f"lv_{tag}.mp4"); n = int(alloc * fps) + 1
    pr = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(fps), "-i", "-", "-vf", f"fps={L.FPS},format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                           "-crf", "18", "-t", f"{alloc:.3f}", out], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / fps; fr = base.copy(); d = ImageDraw.Draw(fr, "RGBA")
        L.draw_bars(d, spec, acc, min(1.0, t / 0.4), [(t - T) / 0.7 for T in times])
        pr.stdin.write(fr.convert("RGB").tobytes())
    pr.stdin.close(); pr.wait()
    return out, times


def animated_card(L, spec, alloc, tmp, tag, narr_text, nd, pad0, t0):
    """Render the card as an mp4 of length alloc; returns (path, reveal times relative to the card start) or None."""
    if spec["type"] == "bars": return animated_bars(L, spec, alloc, tmp, tag, narr_text, nd, pad0, t0)
    cl = card_layers(L, spec)
    if cl is None: return None
    base, layers = cl
    W, H, FPS = L.W, L.H, L.FPS
    bp = os.path.join(tmp, f"lv_{tag}_base.png"); base.save(bp)
    times = reveal_times([t for _, t in layers], narr_text or "", nd, pad0, t0, alloc,
                         first=0.15 if spec["type"] == "section" else 0.7, fixed=1 if spec["type"] == "stat" else 0)
    args = ["-loop", "1", "-t", f"{alloc + 0.2}", "-i", bp]
    fl = [f"[0:v]fps={FPS},format=rgba[b0]"]; cur = "b0"
    for i, ((im, _), T) in enumerate(zip(layers, times)):
        p = os.path.join(tmp, f"lv_{tag}_l{i}.png"); im.save(p)
        args += ["-loop", "1", "-t", f"{alloc + 0.2}", "-i", p]
        fl.append(f"[{i + 1}:v]fps={FPS},format=rgba,fade=t=in:st={T:.2f}:d=0.35:alpha=1[l{i}]")
        fl.append(f"[{cur}][l{i}]overlay=x=0:y='46*pow(max(0,1-(t-{T:.2f})/0.45),3)':eval=frame:enable='gte(t,{T:.2f})'[b{i + 1}]")
        cur = f"b{i + 1}"
    # slow drift: upscale 3% and pan across the card's length
    sw, sh = int(W * 1.03) // 2 * 2, int(H * 1.03) // 2 * 2
    fl.append(f"[{cur}]scale={sw}:{sh},crop={W}:{H}:x='{sw - W}*t/{alloc:.2f}':y='{sh - H}*(1-t/{alloc:.2f})',"
              f"trim=duration={alloc:.3f},format=yuv420p[out]")
    out = os.path.join(tmp, f"lv_{tag}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args, "-filter_complex", ";".join(fl), "-map", "[out]",
                    "-r", str(FPS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-t", f"{alloc:.3f}", out], check=True)
    return out, times


# ---------------------------------------------------------------- sound design (synthesized, no third-party audio)
SR = 48000


def _whoosh(dur=0.55):
    n = int(SR * dur); t = np.arange(n) / SR
    rng = np.random.default_rng(7); x = rng.standard_normal(n)
    # sweep a one-pole low-pass from dark to bright and back
    cut = 400 + 5000 * np.sin(np.pi * t / dur) ** 2
    a = np.exp(-2 * np.pi * cut / SR); y = np.zeros(n); s = 0.0
    for i in range(n): s = a[i] * s + (1 - a[i]) * x[i]; y[i] = s
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 1.5
    y = y * env; return y / (np.abs(y).max() + 1e-9)


def _tick(dur=0.09):
    t = np.arange(int(SR * dur)) / SR
    y = np.sin(2 * np.pi * 1350 * t) * np.exp(-t * 55) + 0.4 * np.sin(2 * np.pi * 2700 * t) * np.exp(-t * 80)
    return y / np.abs(y).max()


def sfx_track(path, D, whoosh_at=None, ticks=(), whoosh_gain=-24, tick_gain=-28):
    """Write a stereo 48 kHz wav of length D with a whoosh and ticks at the given times (seconds)."""
    n = int(SR * D) + 1; y = np.zeros(n)
    def add(sig, t, g):
        i = int(max(0, t) * SR); seg = sig[: max(0, n - i)] * (10 ** (g / 20)); y[i:i + len(seg)] += seg
    if whoosh_at is not None: add(_whoosh(), whoosh_at, whoosh_gain)
    for t in ticks: add(_tick(), t, tick_gain)
    pcm = (np.clip(y, -1, 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.repeat(pcm, 2).tobytes())
    return path
