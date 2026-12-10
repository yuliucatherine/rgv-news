"""Find and download ground-level photos from Wikimedia Commons (DAILY_RUNBOOK "Visual refresh").
Keeps only CC0 / public domain / CC BY / CC BY-SA JPEGs, landscape, >= 1600 px wide; downloads the 1920px thumbnail
(Commons refuses bulk originals); pauses 4 s between API calls and backs off on 429.

Search:   python3 pipeline/commons_fetch.py search "<query>" [limit]
          -> prints candidates: title | WxH | license | artist | description (pick by what the description supports)
Download: python3 pipeline/commons_fetch.py get <out_dir> <name> "<File:Title.jpg>" "<place label>"
          -> saves <out_dir>/<name>.jpg and adds credits.json entry {"credit": "<place> · Photo: <artist>, <license>"}
Already used anywhere in the repo? Check with: grep -rl "<File title>" assets/photos/*/ground/credits.json
"""
import html, json, os, re, sys, time, urllib.parse, urllib.request

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "rgv-news-video-pipeline/1.0 (educational local news)"}
OK = ("cc0", "public domain", "pd", "cc by", "cc-by")


def call(params, tries=5):
    q = API + "?" + urllib.parse.urlencode(dict(params, format="json"))
    for k in range(tries):
        try:
            time.sleep(4)
            return json.load(urllib.request.urlopen(urllib.request.Request(q, headers=UA), timeout=60))
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(15 * (k + 1)); continue
            raise
    raise RuntimeError("Commons API kept refusing (429)")


def clean(s): return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s or ""))).strip()


def info(titles):
    d = call({"action": "query", "titles": "|".join(titles), "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": 1920})
    out = []
    for p in d.get("query", {}).get("pages", {}).values():
        ii = (p.get("imageinfo") or [{}])[0]; md = ii.get("extmetadata", {})
        lic = clean(md.get("LicenseShortName", {}).get("value", ""))
        out.append({"title": p["title"], "w": ii.get("width", 0), "h": ii.get("height", 0), "license": lic,
                    "artist": clean(md.get("Artist", {}).get("value", "")), "desc": clean(md.get("ImageDescription", {}).get("value", ""))[:160],
                    "date": clean(md.get("DateTimeOriginal", {}).get("value", ""))[:20], "thumb": ii.get("thumburl"),
                    "page": ii.get("descriptionurl")})
    return out


def usable(c):
    return c["title"].lower().endswith((".jpg", ".jpeg")) and c["w"] >= 1600 and c["w"] > c["h"] and \
        any(c["license"].lower().startswith(o) for o in OK) and "nd" not in c["license"].lower().split()


if __name__ == "__main__":
    if sys.argv[1] == "search":
        lim = int(sys.argv[3]) if len(sys.argv) > 3 else 30
        d = call({"action": "query", "list": "search", "srsearch": sys.argv[2] + " filetype:bitmap", "srnamespace": 6, "srlimit": lim})
        titles = [r["title"] for r in d.get("query", {}).get("search", [])]
        for i in range(0, len(titles), 20):
            for c in info(titles[i:i + 20]):
                if usable(c): print(f"{c['title']} | {c['w']}x{c['h']} | {c['license']} | {c['artist'][:40]} | {c['date']} | {c['desc']}")
    elif sys.argv[1] == "get":
        out_dir, name, title, place = sys.argv[2:6]
        os.makedirs(out_dir, exist_ok=True)
        c = info([title])[0]
        if not usable(c): sys.exit(f"not usable: {c['license']} {c['w']}x{c['h']}")
        time.sleep(4)
        open(f"{out_dir}/{name}.jpg", "wb").write(urllib.request.urlopen(urllib.request.Request(c["thumb"], headers=UA), timeout=120).read())
        cj = f"{out_dir}/credits.json"; cr = json.load(open(cj)) if os.path.exists(cj) else {}
        cr[name] = {"file": title.replace("File:", ""), "page": c["page"], "artist": c["artist"], "license": c["license"],
                    "place": place, "date": c["date"], "credit": f"{place} · Photo: {c['artist']}, {c['license']}"}
        json.dump(cr, open(cj, "w"), indent=1, ensure_ascii=False)
        print("ok", f"{out_dir}/{name}.jpg", cr[name]["credit"])
