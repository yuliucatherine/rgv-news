"""Instagram/Facebook carousels (1080x1350) and Stories (1080x1920) built only from fact-checked claims.
Every fact slide names the claims.md row it comes from ("claim": "n04"); the build refuses to run if that row is
missing, unsourced, or not re-checked recently enough for the post date (same freshness rules as accuracy_gate.py).

Usage: python3 pipeline/carousel.py <config.json> --post-date YYYY-MM-DD
config: {"episode": "episodes/<ep>", "out_dir": "demo/carousels/<name>", "kind": "carousel" | "story",
         "bg": "path/to/aerial.jpg", "bg_credit": "Imagery: USGS The National Map",
         "kicker": "BY THE NUMBERS", "title": "...", "sub": "...",
         "slides": [{"claim": "n04", "label": "...", "big": "79.7%", "lines": ["..."], "source": "..."}],
         "end": {"title": "...", "sub": "..."}}
"""
import sys, os, json, datetime, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from accuracy_gate import load_claims, FRESH_DAYS

FD = "/usr/share/fonts/opentype/inter"
NAVY = (9, 16, 32); INK = (241, 245, 249); SUB = (203, 213, 225); ORANGE = (249, 115, 22); TEAL = (45, 212, 191)
def F(w, s): return ImageFont.truetype(f"{FD}/Inter-{w}.otf", s)


def check(cfg, post):
    claims = load_claims(os.path.join(cfg["episode"], "claims.md")) or {}
    bad = []
    for s in cfg["slides"]:
        rows = claims.get(s.get("claim", ""))
        if not rows: bad.append(f"slide '{s.get('big')}': no claims row '{s.get('claim')}'"); continue
        for r in rows:
            if r["status"] in ("opinion", "none") or r["status"].startswith("visual-ok"): continue
            try: d = datetime.date.fromisoformat(r["checked"][:10])
            except ValueError: bad.append(f"{s['claim']}: bad date"); continue
            lim = FRESH_DAYS.get(r["status"].split()[0], 14)
            if (post - d).days > lim:
                bad.append(f"{s['claim']}: '{r['claim'][:60]}' checked {d}, needs re-check within {lim} days of {post}")
    return bad


def wrap(d, text, font, width):
    out = []
    for para in text.split("\n"):
        words, line = para.split(), ""
        for w in words:
            t = (line + " " + w).strip()
            if d.textlength(t, font=font) <= width: line = t
            else: out.append(line); line = w
        out.append(line)
    return out


def background(cfg, W, H, dim=0.35):
    if cfg.get("bg") and os.path.exists(cfg["bg"]):
        im = Image.open(cfg["bg"]).convert("RGB")
        r = max(W / im.width, H / im.height); im = im.resize((int(im.width * r) + 1, int(im.height * r) + 1), Image.LANCZOS)
        x, y = (im.width - W) // 2, (im.height - H) // 2; im = im.crop((x, y, x + W, y + H))
        im = ImageEnhance.Brightness(im).enhance(dim).filter(ImageFilter.GaussianBlur(2))
    else:
        im = Image.new("RGB", (W, H), NAVY)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for y in range(H): od.line([(0, y), (W, y)], fill=NAVY + (int(120 + 110 * y / H),))
    return Image.alpha_composite(im.convert("RGBA"), ov)


def brand(d, W, H, credit=None):
    d.rounded_rectangle([60, 60, 250, 112], 8, fill=ORANGE); d.text((155, 86), "RGV NEWS", font=F("Black", 30), fill=INK, anchor="mm")
    if credit: d.text((W - 60, H - 50), credit, font=F("Medium", 22), fill=SUB, anchor="rs")


def slide_cover(cfg, W, H):
    im = background(cfg, W, H, 0.55); d = ImageDraw.Draw(im); brand(d, W, H, cfg.get("bg_credit"))
    d.text((60, 170), cfg.get("kicker", ""), font=F("Bold", 34), fill=ORANGE)
    y = 230
    for ln in wrap(d, cfg["title"], F("Black", 84), W - 120): d.text((60, y), ln, font=F("Black", 84), fill=INK); y += 96
    y += 20
    for ln in wrap(d, cfg.get("sub", ""), F("SemiBold", 40), W - 120): d.text((60, y), ln, font=F("SemiBold", 40), fill=SUB); y += 52
    d.text((60, H - 120), "Swipe for the facts →" if cfg.get("kind", "carousel") == "carousel" else "", font=F("Bold", 34), fill=INK)
    return im


def slide_fact(cfg, s, i, n, W, H):
    im = background({}, W, H); d = ImageDraw.Draw(im); brand(d, W, H)
    d.text((W - 60, 86), f"{i}/{n}", font=F("Bold", 30), fill=SUB, anchor="rm")
    fl, fln = F("Bold", 46), F("SemiBold", 52)
    size = 200 if len(s["big"]) <= 7 else 150 if len(s["big"]) <= 10 else 112 if len(s["big"]) <= 14 else 90
    lab = wrap(d, s["label"].upper(), fl, W - 120)
    body = [wrap(d, line, fln, W - 120) for line in s.get("lines", [])]
    h = len(lab) * 58 + 16 + int(size * 1.15) + 48 + sum(len(b) * 66 + 18 for b in body)
    y = max(170, (H - 140 - h) // 2 + 40)
    for ln in lab: d.text((60, y), ln, font=fl, fill=TEAL); y += 58
    y += 16; d.text((60, y), s["big"], font=F("Black", size), fill=INK); y += int(size * 1.15)
    d.rectangle([60, y, 160, y + 10], fill=ORANGE); y += 48
    for b in body:
        for ln in b: d.text((60, y), ln, font=fln, fill=INK); y += 66
        y += 18
    src = "Source: " + s["source"]; sl = wrap(d, src, F("Medium", 28), W - 120)
    yy = H - 60 - 36 * len(sl)
    for ln in sl: d.text((60, yy), ln, font=F("Medium", 28), fill=SUB); yy += 36
    return im


def slide_story(cfg, W, H):
    im = background({"bg": cfg.get("story_bg")}, W, H) if cfg.get("story_bg") else background({}, W, H)
    d = ImageDraw.Draw(im); brand(d, W, H, cfg.get("bg_credit") if cfg.get("story_bg") else None)
    d.text((60, 200), cfg.get("kicker", ""), font=F("Bold", 40), fill=ORANGE); y = 262
    for ln in wrap(d, cfg["title"], F("Black", 78), W - 120): d.text((60, y), ln, font=F("Black", 78), fill=INK); y += 90
    th = Image.open(cfg["bg"]).convert("RGB"); tw = W - 120; th = th.resize((tw, int(th.height * tw / th.width)), Image.LANCZOS)
    y += 40; frame = Image.new("RGB", (tw + 12, th.height + 12), ORANGE); frame.paste(th, (6, 6)); im.paste(frame, (54, y)); y += th.height + 70
    d = ImageDraw.Draw(im)
    for ln in wrap(d, cfg.get("sub", ""), F("SemiBold", 44), W - 120): d.text((60, y), ln, font=F("SemiBold", 44), fill=INK); y += 58
    return im


def slide_end(cfg, W, H):
    im = background(cfg, W, H, 0.4); d = ImageDraw.Draw(im); brand(d, W, H, cfg.get("bg_credit"))
    e = cfg.get("end", {}); y = int(H * 0.33)
    for ln in wrap(d, e.get("title", "Full breakdown on YouTube"), F("Black", 70), W - 120): d.text((60, y), ln, font=F("Black", 70), fill=INK); y += 82
    y += 20
    for ln in wrap(d, e.get("sub", "Search RGV News on YouTube"), F("SemiBold", 38), W - 120): d.text((60, y), ln, font=F("SemiBold", 38), fill=SUB); y += 50
    d.text((60, H - 140), "Facts checked against the sources in each video's description.", font=F("Medium", 26), fill=SUB)
    d.text((60, H - 100), "For information only. Not financial advice.", font=F("Medium", 26), fill=SUB)
    return im


def main():
    cfg = json.load(open(sys.argv[1])); post = datetime.date.fromisoformat(sys.argv[sys.argv.index("--post-date") + 1])
    bad = check(cfg, post)
    if bad:
        print("CAROUSEL BLOCKED:\n  " + "\n  ".join(bad)); sys.exit(1)
    kind = cfg.get("kind", "carousel"); W, H = (1080, 1350) if kind == "carousel" else (1080, 1920)
    os.makedirs(cfg["out_dir"], exist_ok=True)
    if kind == "story" and not cfg["slides"]:
        pages = [slide_story(cfg, W, H)]
    else:
        pages = [slide_cover(cfg, W, H)] + [slide_fact(cfg, s, i + 1, len(cfg["slides"]), W, H) for i, s in enumerate(cfg["slides"])]
        if kind == "carousel": pages.append(slide_end(cfg, W, H))
    outs = []
    for i, p in enumerate(pages):
        o = os.path.join(cfg["out_dir"], f"{i + 1:02d}.jpg"); p.convert("RGB").save(o, quality=90); outs.append(o)
    print("ok", kind, len(outs), "slides ->", cfg["out_dir"])


if __name__ == "__main__":
    main()
