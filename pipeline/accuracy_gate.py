"""Accuracy gate: blocks rendering/scheduling until an episode's claims are sourced, freshly checked, and shown
with matching pictures. Built after the Nov 28, 2026 audit (SpaceX data center shown at the launch site, a wrong
screwworm date, "planned" for projects under construction, Hidalgo footage under a Cameron County claim).

Usage: python3 pipeline/accuracy_gate.py <episode_dir> --post-date YYYY-MM-DD [--shorts | --short <short_name>]
(--short checks one Short only: its hook plus the episode blocks it reuses; claims rows are needed only for those.)
Exit code 0 = PASS, 1 = FAIL. Writes <episode_dir>/accuracy_gate.txt.

claims.md format (one row per narration line or hook that states a fact; lines with no facts get a row with
status "opinion" or "none"):
| id | claim | status | source (with date) | checked |
| n05 | Trains 1-2 at 79.7% in Sept 2026 | fact | NextDecade Q3 update, Oct 29, 2026 | 2026-11-28 |
- a row with status "visual-ok" (claim column = the reason) signs off a picture/place mismatch the gate flags
  but a person has judged correct, e.g. advice about Texas-side land that mentions tenants "across the river".
- status: fact | status-word (planned/proposed/approved/under construction/pending...) | forecast | capacity |
          estimate | opinion | none
- checked: the date YOU re-verified it. Status-word, forecast and time-word claims must be checked within 3 days
  of the post date; all other facts within 14 days.

Checks:
 1. Every narration id used by the timeline (and h* hooks with --shorts) has a claims row with a source and a date.
 2. Risky wording in narration, hooks, stat cards and kinetic text is listed; each risky line must be marked with
    a matching status (not "fact") and be freshly checked.
 3. Picture vs. words: if a line names places in one county/country and every place on screen is in another, FAIL.
    Specific pairings that must never happen (e.g. data center talk over launch-site labels) FAIL too.
"""
import sys, os, re, json, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PLACES = {
    "Cameron": ["brownsville", "harlingen", "starbase", "boca chica", "port isabel", "south padre", "rio hondo",
                "san benito", "los fresnos", "laguna madre", "sh 4", "state highway 4", "cameron county",
                "port of harlingen", "queen isabella", "valley international airport", "fluidstack", "saronic",
                "rio grande lng", "texas lng", "bahia grande"],
    "Hidalgo": ["mcallen", "pharr", "donna", "edinburg", "mission", "weslaco", "alamo", "san juan",
                "hidalgo county", "anzalduas", "sharyland", "mercedes", "la joya", "palmview", "penitas"],
    "Starr": ["rio grande city", "starr county", "roma"],
    "Willacy": ["raymondville", "willacy", "lyford", "sebastian", "port mansfield"],
    "Mexico": ["reynosa", "matamoros", "tamaulipas", "nuevo leon", "monterrey", "across the river", "maquila"],
}
# words that must never be on screen while the line talks about the other thing
NEVER_PAIR = [
    (r"data cent|computing|server|four hundred forty-four|444", r"launch site|production site|launch pad|starbase_orbit|starbase_sh4|v_starbase|a_starbase"),
    (r"refiner|America First", r"Rio Grande LNG|Texas LNG|LNG site"),   # Nov 29: refinery talk over an LNG pin
    (r"Texas LNG|Glenfarne", r"Rio Grande LNG"),   # Nov 29: Texas LNG talk over the Rio Grande LNG pin
]
RISKY = {
    "status-word": r"\b(wants? to build|plans? to|planned|proposed?|pending|approved|under construction|is building|"
                   r"broke ground|on hold|in limbo|stuck|blocked|denied|frozen|froze)\b",
    "capacity": r"\b(could handle|up to|capacity|are coming|is coming)\b",
    "forecast": r"\b(expects?|expected|projects? (?:to|about)|projected|will (?:be|open|start|create|add|cost))\b",
    "time-word": r"\b(this (?:week|month|fall|summer|spring|winter|year)|last (?:week|month)|just (?:got|fell|filed|doubled|opened|announced|approved|broke|hit|lost|added|became|started|reached)|recently|"
                 r"in recent weeks|today|yesterday|now)\b",
    "superlative": r"\b(first|only|record|highest|lowest|largest|biggest|ever)\b",
}
FRESH_DAYS = {"status-word": 3, "capacity": 14, "forecast": 3, "time-word": 3, "superlative": 14, "fact": 14}


def county_of(text):
    t = text.lower(); found = set()
    for c, names in PLACES.items():
        if any(re.search(r"(?<![a-z])" + re.escape(n) + r"(?![a-z])", t) for n in names): found.add(c)
    return found


def load_claims(path):
    rows = {}
    if not os.path.exists(path): return None
    for line in open(path):
        if not line.startswith("|") or re.match(r"\|\s*-", line) or re.match(r"\|\s*id\s*\|", line, re.I): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5: continue
        rows.setdefault(cells[0], []).append({"claim": cells[1], "status": cells[2].lower(), "source": cells[3],
                                              "checked": cells[4]})
    return rows


def visual_text(v, labels):
    parts = [v.get("credit", ""), v.get("image", ""), v.get("video", "")]
    if "card" in v: parts.append(json.dumps(v["card"]))
    name = os.path.basename(v.get("video", "")).replace("_s.mp4", "").replace(".mp4", "")
    name = re.sub(r"^v_", "", name)
    for k, labs in labels.items():
        if k.startswith("CALLOUT:"):
            if os.path.basename(v.get("video", "")).replace("_s.mp4", ".mp4") == k[8:] or \
               os.path.basename(v.get("video", "")) == k[8:]: parts += labs
        elif name and (k == name or k.startswith(name) or name.startswith(k)): parts += labs
    return " ".join(parts)


def main():
    ep = sys.argv[1].rstrip("/")
    post = datetime.date.fromisoformat(sys.argv[sys.argv.index("--post-date") + 1])
    shorts = "--shorts" in sys.argv
    tl = json.load(open(os.path.join(ep, "timeline.json")))
    narr = {p["id"]: p["text"] for p in json.load(open(os.path.join(ep, "narration.json")))}
    labels = json.load(open(os.path.join(ROOT, "audit", "flyover_labels.json")))
    claims = load_claims(os.path.join(ep, "claims.md"))
    fails, warns, notes = [], [], []
    # Reuse rule (owner, Nov 30, 2026): a 3D flyover/animation shows up in ONE episode (and that episode's own Shorts).
    # Viewers noticed the Falcon "water draining" flyover ~6 times. Headlines montages are per-episode files and exempt.
    import glob as _g
    def _vids(blocks, tl_blocks=None):
        out = []
        for b in blocks:
            vis = b.get("visuals", []) if isinstance(b, dict) else ((tl_blocks or [])[b].get("visuals", []) if isinstance(b, int) and tl_blocks and b < len(tl_blocks) else [])
            out += [v["video"] for v in vis if v.get("video") and not v["video"].endswith("headlines.mp4")]
        return out
    _one = sys.argv[sys.argv.index("--short") + 1] if "--short" in sys.argv else None
    if _one:   # --short: only what this Short actually shows (its own blocks + the episode blocks it reuses)
        _sc = json.load(open(_one if _one.endswith(".json") else os.path.join(ep, "shorts", _one + ".json")))   # a path works too (e.g. shorts_full/...)
        mine = _vids(_sc.get("blocks", []), tl.get("blocks", []))
        _kin_keep = {b for b in _sc.get("blocks", []) if isinstance(b, int)}
    else:
        mine = _vids(tl.get("blocks", []))
        for sc in _g.glob(os.path.join(ep, "shorts", "s*.json")):
            mine += _vids(json.load(open(sc)).get("blocks", []), tl.get("blocks", []))
        _kin_keep = None
    others, short_only = {}, {}
    for otl in _g.glob(os.path.join(ROOT, "episodes", "*", "timeline.json")):
        oep = os.path.dirname(otl)
        if os.path.abspath(oep) == os.path.abspath(ep): continue
        try: ob = json.load(open(otl)).get("blocks", [])
        except Exception: continue
        for v in _vids(ob): others.setdefault(v, os.path.basename(oep))   # the episode whose timeline uses it owns it
        for sc in _g.glob(os.path.join(oep, "shorts", "s*.json")):
            try:
                for v in _vids(json.load(open(sc)).get("blocks", []), ob): short_only.setdefault(v, os.path.basename(oep))
            except Exception: pass
    _own_tl = set(_vids(tl.get("blocks", [])))
    for v, e in short_only.items():   # an animation no timeline owns, used by another episode's Shorts: still a reuse
        if v not in others and v not in _own_tl: others[v] = e
    for v in sorted(set(mine)):
        if v in others:
            fails.append(f"animation reused from another episode ({others[v]}): {v}; render a new angle instead")
    from collections import Counter as _C
    for v, n in _C(_vids(tl.get("blocks", []))).items():
        if n > 3: warns.append(f"animation used {n} times in this episode: {v} (max 3; vary the visuals)")
    # Visual variety (owner, Dec 10, 2026): close street-level maps, at most one high flyover, nothing reused much
    if not _one:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import visual_check as _vc
        _vf, _vw, _vk = _vc.check(ep)
        fails += [f"visual: {x}" for x in _vf]; warns += [f"visual: {x}" for x in _vw]
    # Layout rule (Nov 30, 2026): big kinetic words may only sit over a photo or video, never over a text card
    for k, b in enumerate(tl.get("blocks", [])):
        if _kin_keep is not None: break   # --short: shorts_from_episode.py drops kinetic text, so nothing can overlap
        if isinstance(b, dict) and b.get("kinetic") and any("card" in v for v in b.get("visuals", [])):
            fails.append(f"block {k} {b.get('narr')}: kinetic text {b['kinetic'].get('words')} over a text card (it overlaps the card); drop it or use a photo/video")
    if claims is None:
        fails.append(f"no claims sheet: {ep}/claims.md")
        claims = {}

    only_short = sys.argv[sys.argv.index("--short") + 1] if "--short" in sys.argv else None
    if only_short:   # check just one Short: its own blocks plus the episode blocks it reuses
        short_dir = os.path.dirname(only_short) if only_short.endswith(".json") else os.path.join(ep, "shorts")
        only_short = os.path.basename(only_short)[:-5] if only_short.endswith(".json") else only_short
        sc = json.load(open(os.path.join(short_dir, only_short + ".json")))
        ids = []
        for b in sc["blocks"]:
            nid = b.get("narr") if isinstance(b, dict) else tl["blocks"][b].get("narr")
            if nid: ids.append(nid)
        keep = {b for b in sc["blocks"] if isinstance(b, int)}
        tl = dict(tl, blocks=[b if k in keep else {} for k, b in enumerate(tl["blocks"])])
        shorts = True
        short_files = [only_short + ".json"]
    else:
        ids = [b["narr"] for b in tl["blocks"] if b.get("narr")]
        short_files = None; short_dir = os.path.join(ep, "shorts")
    if shorts and not only_short: ids += sorted(k for k in narr if k.startswith("h"))
    for nid in ids:
        text = narr.get(nid, "")
        rows = claims.get(nid)
        if not rows:
            fails.append(f"{nid}: no claims row"); continue
        for r in rows:
            if r["status"] not in ("opinion", "none") and not r["status"].startswith("visual-ok") and (not r["source"] or r["source"] in ("-", "?")):
                fails.append(f"{nid}: claim without a source: {r['claim']}")
            if r["status"] not in ("opinion", "none") and not r["status"].startswith("visual-ok"):
                try:
                    d = datetime.date.fromisoformat(r["checked"][:10])
                    lim = FRESH_DAYS.get(r["status"].split()[0], 14)
                    if (post - d).days > lim:
                        fails.append(f"{nid}: '{r['claim']}' last checked {d}, needs re-check within {lim} days of {post}")
                except ValueError:
                    fails.append(f"{nid}: bad checked date '{r['checked']}'")
        statuses = {r["status"].split()[0] for r in rows}
        for kind, pat in RISKY.items():
            m = re.findall(pat, text, re.I)
            if m:
                w = sorted({x if isinstance(x, str) else x[0] for x in m})
                if kind in ("status-word", "time-word", "forecast") and kind not in statuses:
                    fails.append(f"{nid}: {kind} wording {w} but no '{kind}' row in claims.md: \"{text[:120]}\"")
                else:
                    notes.append(f"{nid}: {kind} {w}")

    for k, b in enumerate(tl["blocks"]):
        nid = b.get("narr")
        if not nid: continue
        text = narr.get(nid, "")
        vis = [visual_text(v, labels) for v in b.get("visuals", [])]
        for k2 in b.get("kinetic", []) if isinstance(b.get("kinetic"), list) else []:
            vis.append(json.dumps(k2))
        said = county_of(text)
        shown = [county_of(t) for t in vis]
        shown_any = set().union(*shown) if shown else set()
        ok_override = any(r["status"].startswith("visual-ok") for r in claims.get(nid, []))
        if said and shown_any and not (said & shown_any) and not ok_override:
            fails.append(f"block {k} {nid}: says {sorted(said)} but every place on screen is {sorted(shown_any)}")
        for v, t in zip(b.get("visuals", []), vis):
            if "card" in v: continue
            pc = county_of(t)
            if said and pc and not (said & pc):
                warns.append(f"block {k} {nid}: line is about {sorted(said)}, this picture is {sorted(pc)}: {os.path.basename(v.get('video', v.get('image', '')))}")
        for wpat, vpat in NEVER_PAIR:
            if re.search(wpat, text, re.I) and not ok_override:
                for t in vis:
                    if re.search(vpat, t, re.I):
                        fails.append(f"block {k} {nid}: talks about '{wpat}' over a visual showing '{re.search(vpat, t, re.I).group(0)}'")

    if shorts and os.path.isdir(short_dir):
        for f in sorted(os.listdir(short_dir)):
            if not f.endswith(".json") or (short_files and f not in short_files): continue
            sc = json.load(open(os.path.join(short_dir, f)))
            for b in sc.get("blocks", []):
                if not isinstance(b, dict) or not b.get("narr"): continue
                text = narr.get(b["narr"], b.get("text", "")) + " " + " ".join(sc.get("hook", []))
                ok_s = any(r["status"].startswith("visual-ok") for r in claims.get(b["narr"], []))
                vis = [visual_text(v, labels) for v in b.get("visuals", [])]
                said = county_of(text); shown_any = set().union(*[county_of(t) for t in vis]) if vis else set()
                if said and shown_any and not (said & shown_any) and not ok_s:
                    fails.append(f"short {f} {b['narr']}: says {sorted(said)} but the picture is {sorted(shown_any)}")
                for wpat, vpat in NEVER_PAIR:
                    if re.search(wpat, text, re.I) and not ok_s:
                        for t in vis:
                            if re.search(vpat, t, re.I):
                                fails.append(f"short {f} {b['narr']}: '{wpat}' over a visual showing '{re.search(vpat, t, re.I).group(0)}'")

    # Nov 29: Shorts reuse episode lines days later. "this month"/"this week" must still be true on the post date,
    # and a reused line must not repeat the hook (s69, s75, s76, s79, s80 did).
    for nid in ids:
        text = narr.get(nid, "")
        for r in claims.get(nid, []):
            try: d = datetime.date.fromisoformat(r["checked"][:10])
            except ValueError: continue
            if re.search(r"\bthis month\b", text, re.I) and (d.year, d.month) != (post.year, post.month):
                fails.append(f"{nid}: says 'this month' but the fact is from {d:%B} and the post date is in {post:%B}")
            if re.search(r"\bthis week\b", text, re.I) and d.isocalendar()[:2] != post.isocalendar()[:2]:
                fails.append(f"{nid}: says 'this week' but was checked in a different week than the post date")
            break
    if only_short:
        def grams(t):
            w = re.findall(r"[a-z0-9']+", t.lower()); return {" ".join(w[i:i + 4]) for i in range(len(w) - 3)}
        hooks = [i for i in ids if i.startswith("h")]
        for h in hooks:
            for nid in ids:
                if nid == h: continue
                shared = grams(narr.get(h, "")) & grams(narr.get(nid, ""))
                if len(shared) >= 5:   # QC call: cut it if it adds nothing new; keep it if it adds facts or a caveat
                    warns.append(f"{nid} repeats much of the hook {h} ({len(shared)} shared phrases, e.g. '{sorted(shared)[0]}'): cut unless it adds new facts")

    out = [f"ACCURACY GATE {ep}  post date {post}  {'PASS' if not fails else 'FAIL'}", ""]
    out += ["FAIL " + f for f in fails] + ["WARN " + w for w in warns]
    out += ["", "Risky wording to read aloud once more (status, capacity, time words, superlatives):"] + ["  " + n for n in notes]
    open(os.path.join(ep, "accuracy_gate.txt"), "w").write("\n".join(out) + "\n")
    print("\n".join(out[:60]))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
