"""Builds timeline.json for Episode 22 (RGV school districts). Chunked (owner Dec 10): each Part is a self-contained chunk whose
first line is its Short's hook, opening on a close-up or a ground photo. Education beat (owner Dec 11). No students named or shown.
Neutral: causes attributed to officials/TEA; private-school accounts described without judgment.
VISUAL RULE: 3 street-level close-ups (La Joya day, Donna dusk, Harlingen mono), ONE wide (Hidalgo locator, navy), Commons photos
new to the channel, each clip/photo at most twice. Pins only on TIGER intersections (not school sites).
Run: python3 episodes/2026-12-rgv-schools/make_timeline.py"""
import json, os

E = "demo/ep22"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
CLJ, CDON, CHAR = (f"{E}/v_closeup_{n}.mp4" for n in ("lajoya", "donna", "harlingen"))
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line"
S_TX = "Source: Texas 2036 enrollment report (May 2026)"
S_TEA = "Sources: TEA preliminary data via TPR/KERA (Nov 19, 2026)"
S_LJ = "Sources: KRGV (Jan 2026); The Monitor (Mar 17, 2026)"
S_HD = "Sources: KRGV (Apr 17, 2026); KRGV (2025)"
S_WHY = "Sources: TEA via TPR/KERA (Nov 2026); KRGV; The Monitor (Mar 17, 2026)"
S_ESA = "Sources: Texas Comptroller; Community Impact (Jan-Mar 2026)"
S_BI = "Sources: Brownsville ISD board documents (May-Jun 2026); KRGV"
ALL = "Sources: Texas 2036; TEA; KRGV; The Monitor"
GC = json.load(open("assets/photos/ep22/ground/credits.json"))


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def GP(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5)):
    return {"image": f"assets/photos/ep22/ground/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": GC[name]["credit"]}


def BGP(name, mode="side", focus=(0.5, 0.5)):
    return {"bg": f"assets/photos/ep22/ground/{name}.jpg", "bg_mode": mode, "bg_focus": list(focus), "footer": GC[name]["credit"]}


def BGS(clip, frame, mode="side", footer=ZC):
    return {"bg": f"{E}/{clip}/f{frame:04d}.png", "bg_mode": mode, "footer": footer}


def C(card, w=1.0): return {"card": card, "weight": w}
def stat(label, big, lines, accent="orange", w=1.0, **bg): return C(dict({"type": "stat", "label": label, "big": big, "lines": lines, "accent": accent}, **bg), w)
def lst(title, items, accent="orange", w=1.0, **bg): return C(dict({"type": "list", "title": title, "items": items, "accent": accent}, **bg), w)
def tl(title, points, accent="orange", w=1.0, **bg): return C(dict({"type": "timeline", "title": title, "points": points, "accent": accent}, **bg), w)
def bars(title, rows, accent="orange", note=None, w=1.0, **bg):
    c = {"type": "bars", "title": title, "rows": rows, "accent": accent}
    if note: c["note"] = note
    c.update(bg); return C(c, w)
def N(nid, visuals, **kw): return dict(narr=nid, visuals=visuals, pad=kw.pop("pad", P), **kw)
def section(tag, title, chapter, accent="orange", **bg):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C(dict({"type": "section", "tag": tag, "title": title, "accent": accent}, **bg))],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    # 0-1 cold open
    N("c00", [GP("g_lajoya_library", zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.45, 0.5))], chapter="Cold open: fewer students, closed campuses", credit=S_TX),
    N("c01", [lst("VALLEY SCHOOLS NOW", ["About 11,400 fewer students",
                                         "Campuses closed: La Joya, Harlingen, Donna",
                                         "Why families are leaving",
                                         "Where the money goes"], accent="blue")], credit=ALL),
    # 2-5 chunk s190_valley_drop
    section("PART 1", "THE DROP", "Part 1: How many students the Valley lost", accent="blue"),
    N("a1", [GP("g_school_bus", zoom=(1.0, 1.12), pan=(0.45, 0.55, 0.55, 0.5))], credit=S_TX),
    N("a2", [stat("Rio Grande Valley public schools, 2025-26", "-2.6%", ["about 11,400 fewer students",
                  "among the steepest of Texas' 20 regions (Texas 2036)"], accent="blue")], credit=S_TX),
    N("a3", [stat("Texas public schools, fall 2026 (preliminary)", "~135,000", ["fewer students than a year earlier",
                  "official count in February"], accent="orange")], credit=S_TEA),
    # 6-9 chunk s191_campuses_closing
    section("PART 2", "CAMPUSES CLOSING", "Part 2: Which schools closed", accent="orange"),
    N("b1", [V(CLJ, 0.0, None)], credit=S_LJ),
    N("b2", [lst("LA JOYA ISD (VOTE: JAN 2026)", ["Benavides, Leo and Pena elementaries",
                                                  "Ann Richards Middle School",
                                                  "Projected savings: up to $27.2M"], accent="orange")], credit=S_LJ),
    N("b3", [V(CHAR, 0.0, None, w=0.55), V(CDON, 0.0, None, w=0.45)], credit=S_HD),
    # 10-13 chunk s192_why_fewer
    section("PART 3", "WHY FEWER STUDENTS", "Part 3: Why families are leaving", accent="teal"),
    N("k1", [GP("g_lajoya_library", zoom=(1.12, 1.0), pan=(0.55, 0.5, 0.45, 0.5))], credit=S_WHY),
    N("k2", [GP("g_brownsville_po", zoom=(1.0, 1.12), pan=(0.5, 0.45, 0.5, 0.55))], credit=S_WHY),
    N("k3", [stat("Texas Education Freedom Accounts, 2026-27", "~$10,474", ["per accepted private-school student",
                  "dozens of Valley private schools approved"], accent="teal")], credit=S_ESA),
    # 14-17 chunk s193_budget_gap
    section("PART 4", "THE BUDGET GAP", "Part 4: Where the money goes", accent="blue"),
    N("d1", [GP("g_brownsville_po", zoom=(1.12, 1.0), pan=(0.45, 0.5, 0.55, 0.5))], credit=S_BI),
    N("d2", [stat("Brownsville ISD, 2026-27", "~$578M", ["budget adopted in June",
                  "projected deficit: about $26.6M (May workshop)"], accent="blue")], credit=S_BI),
    N("d3", [V(CLJ, 9.0, None)], credit=S_LJ),
    # 18-22 chunk s194_what_it_means
    section("PART 5", "WHAT IT MEANS FOR YOU", "Part 5: What it means for parents, teachers and homebuyers", accent="orange"),
    N("m1", [GP("g_school_bus", zoom=(1.12, 1.0), pan=(0.55, 0.5, 0.45, 0.5))], credit=ALL),
    N("m2", [lst("IF YOU'RE A PARENT", ["Check campus, bus route and zone",
                                         "Ask about the next facilities plan"], accent="teal")], credit=ALL),
    N("m3", [V(LOC, 0.0, None)], credit="Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"),
    N("m4", [lst("IF YOU TEACH OR PAY TAXES", ["Budgets follow enrollment",
                                               "Official count: February",
                                               "Budget votes: spring"], accent="blue")], credit=S_TEA),
    # 23 watch list
    N("w1", [lst("OUR WATCH LIST", ["Official February enrollment count",
                                    "Next closure votes",
                                    "Legislative session (January)"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]

PHOTO_HOOKS = {"c00", "a1", "k1", "k2", "d1", "m1"}   # photo credit + sources stack: sit below the captions (QC Dec 12)
for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1052 if b["narr"] in PHOTO_HOOKS else 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep22/episode22.mp4",
       "audio_dir": "episodes/2026-12-rgv-schools/audio",
       "narration_json": "episodes/2026-12-rgv-schools/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 0, "offset": 15},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 1, "offset": 30},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 2, "offset": 100},
           {"track": "assets/music/Dreamer.mp3", "chapter": 3, "offset": 120},
           {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 4, "offset": 90},
           {"track": "assets/music/Inspired.mp3", "chapter": 5, "offset": 60}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
