"""Variety check for the Shorts schedule (owner asked Dec 6, 2026: a viewer said they'd seen "an LNG video too many times").

What went wrong: each episode's Shorts were dropped into the next free slots as a batch, so Dec 6 had four LNG Shorts
back to back plus two refinery Shorts (all six from Ep9), with two more LNG Shorts the next morning.

Usage:
  python3 publish/variety.py <getScheduledPosts dump.json> [--add slots.json]
    dump.json  : the raw getScheduledPosts result saved to a file (list of posts, or {"data": [...]})
    slots.json : optional proposed new Shorts [{"date": "YYYY-MM-DDTHH:MM", "text": "...", "title": "..."}]
                 (or a make_epN_shorts slots file with a "caption"/"title" per entry) checked together with the schedule
Exits 1 if any FAIL. Rules (Shorts only; long-form episodes and Stories are not counted):
  1. Never the same topic in two consecutive Short slots.
  2. At most 2 Shorts per topic per day.
  3. Every day with 4+ Shorts draws on at least 3 different topics.
  4. Fatigued topics (LNG for now: covered in Ep7, Ep9 and 8+ Shorts by Dec 7) get at most 1 Short per day and
     at most 2 per rolling 7 days.
"""
import json, re, sys
from collections import defaultdict
from datetime import datetime, timedelta

# first match wins; order matters (LNG before generic port/energy)
TOPICS = [
    ("lng", r"\bLNG\b|liquefied natural gas|NextDecade|Glenfarne|Point Isabel ISD"),
    ("refinery", r"refiner|Element Fuels|America First Refining"),
    ("starbase", r"SpaceX|Starbase|Boca Chica"),
    ("shipyard", r"Saronic|Port Alpha|shipyard"),
    ("spi_coast", r"South Padre|\bSPI\b|causeway|TWIA|Laguna Madre|Port Isabel"),
    ("trucking", r"truck|diesel|carrier|cabotage|CDL|Chapter 11"),
    ("madeira", r"Madeira|TIRZ|Estrella|arena"),
    ("health_jobs", r"health|hospital|medical|Medicaid|nurs|McAllen.*jobs"),
    ("education", r"\bschools?\b|\bISD\b|CISD|UTRGV|students|campus|tuition|enrollment"),   # Dec 14: education beat (owner Dec 11)
    ("water", r"water|desal|treaty|Falcon|reservoir|drought"),
    ("data_center", r"data cent|Fluidstack|AI campus"),
    ("housing", r"listing|inventory|mortgage|home prices|median price|housing"),
    ("border_trade", r"bridge|Pharr|cargo|imports|exports|customs"),
    ("jobs_wages", r"wage|jobs|workforce|unemploy"),
]
FATIGUED = {"lng": (1, 2)}   # topic: (max per day, max per rolling 7 days)


def topic_of(text):
    for name, pat in TOPICS:
        if re.search(pat, text, re.I): return name
    return "other"


def is_short(p):
    yt = (p.get("youtubeData") or {}).get("type")
    fb = (p.get("facebookData") or {}).get("type")
    ig = (p.get("instagramData") or {}).get("type")
    if yt == "video" or fb == "STORY" or ig == "STORY": return False
    return yt == "short" or fb == "REEL" or ig == "REEL" or any(x.get("network") == "tiktok" for x in p.get("providers", []))


def load_slots(dump, add=None):
    raw = json.load(open(dump))
    posts = raw.get("data", raw) if isinstance(raw, dict) else raw
    slots = defaultdict(str)   # datetime -> combined text (social + YouTube posts of one Short share a slot)
    for p in posts:
        if not is_short(p) or p.get("draft"): continue   # parked drafts don't publish
        dt = p["publicationDate"]["dateTime"][:16]
        slots[dt] += " " + (p.get("text") or "") + " " + ((p.get("youtubeData") or {}).get("title") or "")
    if add:
        for s in json.load(open(add)):
            dt = (s.get("date") or s.get("dateTime") or s.get("slot"))[:16]
            slots[dt] += " " + " ".join(str(s.get(k, "")) for k in ("text", "caption", "title", "yt_title"))
    return {dt: topic_of(t) for dt, t in slots.items()}


def check(slots):
    fails, order = [], sorted(slots)
    for a, b in zip(order, order[1:]):
        if a[:10] == b[:10] and slots[a] == slots[b]:
            fails.append(f"{b}: {slots[b]} right after {a} (same topic back to back)")
    per_day = defaultdict(list)
    for dt in order: per_day[dt[:10]].append(slots[dt])
    for day, ts in per_day.items():
        for t in set(ts):
            n = ts.count(t)
            cap = FATIGUED.get(t, (2, None))[0]
            if t != "other" and n > cap: fails.append(f"{day}: {n} {t} Shorts (max {cap})")
        if len(ts) >= 4 and len(set(ts)) < 3: fails.append(f"{day}: only {len(set(ts))} topics across {len(ts)} Shorts (min 3)")
    for t, (_, wk) in FATIGUED.items():
        hits = [datetime.fromisoformat(dt) for dt in order if slots[dt] == t]
        for i, d in enumerate(hits):
            n = sum(1 for e in hits if d <= e < d + timedelta(days=7))
            if n > wk: fails.append(f"{d:%Y-%m-%d}: {n} {t} Shorts in the 7 days from here (max {wk})"); break
    return per_day, fails


if __name__ == "__main__":
    add = sys.argv[sys.argv.index("--add") + 1] if "--add" in sys.argv else None
    slots = load_slots(sys.argv[1], add)
    per_day, fails = check(slots)
    for day in sorted(per_day):
        print(day, " ".join(f"{dt[11:]}={slots[dt]}" for dt in sorted(slots) if dt.startswith(day)))
    for f in fails: print("FAIL", f)
    print("VARIETY_OK" if not fails else f"VARIETY_FAIL ({len(fails)})")
    sys.exit(1 if fails else 0)
