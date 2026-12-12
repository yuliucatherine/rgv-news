"""Builds timeline.json for Episode 20 (Valley water + citrus harvest). FIRST CHUNKED EPISODE (owner Dec 10):
each Part is a self-contained chunk whose first line is its Short's hook, opening on a close-up or a photo.
Neutral: TWDB / NADBank / USDA figures attributed; estimates called estimates. Pins only on TIGER points where
named canals cross streets, and on FM 2098 by Falcon Reservoir. No project sites shown.
VISUAL RULE (owner Dec 10): 4 close-ups (mono/dusk/day/day, different drift), ONE wide (locator, navy), USDA photos,
nothing from another episode, each clip/photo at most twice (stills count against their clip).
Run: python3 episodes/2026-12-valley-water-citrus/make_timeline.py"""
import json, os

E = "demo/ep20"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
CDON, CHAR, CMIS, CFAL = (f"{E}/v_closeup_{n}.mp4" for n in ("donna_canal", "harlingen_canal", "mission_canal", "falcon_fm2098"))
ZC = "Imagery: USGS The National Map · Streets and canals: U.S. Census TIGER/Line"
LC = "Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"
S_TW = "Source: Texas Water Development Board, Water Data for Texas (Dec 11, 2026)"
S_BR = "Sources: Texas Water Development Board (Dec 11, 2026); RGV Business Journal (Aug 9, 2026)"
S_NB = "Source: RGV Business Journal (Nov 6, 2026)"
S_CI = "Sources: USDA NASS (Oct 9, 2026) via Citrus Industry; Texas A&M AgriLife; FreshPlaza (2026)"
ALL = "Sources: TWDB; RGV Business Journal; USDA"
GC = json.load(open("assets/photos/ep20/ground/credits.json"))


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def GP(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5)):
    return {"image": f"assets/photos/ep20/ground/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": GC[name]["credit"]}


def BGP(name, mode="side", focus=(0.5, 0.5)):
    return {"bg": f"assets/photos/ep20/ground/{name}.jpg", "bg_mode": mode, "bg_focus": list(focus), "footer": GC[name]["credit"]}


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
    N("c00", [V(CDON, 0.0, None)], chapter="Cold open: more water, leaky canals", credit=ZC),
    N("c01", [lst("VALLEY WATER CHECK", ["Reservoirs: fuller than a year ago",
                                         "Canals: $164M lined up to cut losses",
                                         "Citrus: a slow start, a bigger crop",
                                         "What it means for you"], accent="teal",
              **BGP("g_grove_aerial", "full"))], credit=ALL),
    # 2-6 chunk s179_reservoirs_up
    section("PART 1", "THE RESERVOIRS", "Part 1: Falcon and Amistad"),
    N("r1", [V(CFAL, 0.0, None)], credit=S_TW),
    N("r2", [bars("RESERVOIRS, PERCENT FULL (TWDB)", [["Falcon, Dec 2025", 15.6, "15.6%"], ["Falcon, Dec 2026", 24.2, "24.2%"],
                                                       ["Amistad, Dec 2025", 35.4, "35.4%"], ["Amistad, Dec 2026", 54.4, "54.4%"]],
                  accent="blue", note="Texas Water Development Board, Dec 11 each year (conservation storage)")], credit=S_TW),
    N("r3", [V(LOC, 0.0, None)], credit=S_BR),
    N("r4", [stat("Falcon Reservoir, Dec 11, 2026", "~76%", ["empty (24.2% full)", "Better than a year ago (15.6%)"], accent="blue",
                  **BGS("closeup_falcon_fm2098", 60, footer="FM 2098 by Falcon Reservoir · " + ZC))], credit=S_TW),
    # 7-10 chunk s180_canals_leak
    section("PART 2", "LEAKY CANALS, $164M", "Part 2: The $164M canal fix", accent="teal"),
    N("k1", [V(CHAR, 0.0, None)], credit=S_NB),
    N("k2", [bars("$164M FOR 12 IRRIGATION PROJECTS", [["NADBank (grants + loans)", 76, "$76M"], ["State grants", 70, "$70M"],
                                                        ["Federal grants", 18, "~$18M"]], accent="teal",
                  note="Irrigation districts named include Harlingen, La Feria, Donna, Delta Lake and United")], credit=S_NB),
    N("k3", [stat("NADBank general manager's estimate", "~44,000", ["acre-feet of water saved a year",
                                                                     "“enough for 300,000 more residents”"], accent="teal",
                  **BGS("closeup_harlingen_canal", 60, footer="Harlingen Main Canal at W Tyler Ave · " + ZC))], credit=S_NB),
    # 11-14 chunk s181_still_planning
    section("PART 3", "STILL PLANNING", "Part 3: When the savings could arrive"),
    N("p1", [V(CDON, 9.0, None)], credit=S_NB),
    N("p2", [tl("HIDALGO COUNTY IRRIGATION DISTRICT NO. 6", [["$30M", "lined up, incl. a $17M loan"], ["Nov 2026", "planning phase"],
                                                             ["~2.5 years", "construction, once started"]], accent="orange")], credit=S_NB),
    N("p3", [lst("WHEN THE SAVINGS COULD ARRIVE", ["2027: NADBank expects to start paying out",
                                                   "Then about 2.5 years of construction",
                                                   "Not this season"], accent="blue")], credit=S_NB),
    # 15-18 chunk s182_citrus_slow
    section("PART 4", "A SLOW CITRUS START", "Part 4: The citrus harvest", **BGP("g_grove_aerial", "full", focus=(0.5, 0.4))),
    N("f1", [V(CMIS, 0.0, None)], credit=S_CI),
    N("f2", [bars("TEXAS CITRUS: USDA FIRST FORECAST", [["Grapefruit, last season", 2.1, "2.1M boxes"], ["Grapefruit, 2026-27", 2.4, "2.4M boxes"],
                                                         ["Oranges, last season", 1.09, "1.09M"], ["Oranges, 2026-27", 1.2, "1.2M"]],
                  accent="orange", note="USDA NASS, Oct 9, 2026 · fruit sizing slowed by a hot, dry summer",
                  **BGP("g_citrus_grading", focus=(0.5, 0.5)))], credit=S_CI),
    N("f3", [stat("Fresh citrus shipped by Oct 24", "80,445", ["40-lb cartons (219,613 a year earlier)", "Next USDA forecast: Jan 12"],
                  accent="orange")], credit=S_CI),
    # 19-22 chunk s183_what_it_means
    section("PART 5", "WHAT IT MEANS FOR YOU", "Part 5: What it means for residents, farmers and builders", accent="teal"),
    N("m1", [GP("g_citrus_grading", zoom=(1.0, 1.14), pan=(0.45, 0.5, 0.55, 0.45))], credit=GC["g_citrus_grading"]["credit"]),
    N("m2", [lst("IF YOU LIVE OR FARM", ["Brownsville: still voluntary, outdoor watering 2x a week",
                                         "Farm allotments: set by your irrigation district",
                                         "Ask your district about this season"], accent="teal",
              **BGS("closeup_mission_canal", 60, footer="Mission Main Canal at FM 495 · " + ZC))], credit=S_BR),
    N("m3", [lst("IF YOU BUILD OR LEND", ["Water supply comes with every subdivision",
                                          "Canal savings: an estimate",
                                          "Money: not paid out yet"], accent="blue")], credit=S_NB),
    # 23 watch list
    N("w1", [lst("OUR WATCH LIST", ["Falcon and Amistad levels",
                                    "First canal construction contracts (2027)",
                                    "USDA citrus forecast, Jan 12"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep20/episode20.mp4",
       "audio_dir": "episodes/2026-12-valley-water-citrus/audio",
       "narration_json": "episodes/2026-12-valley-water-citrus/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 0, "offset": 35},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 1, "offset": 80},
           {"track": "assets/music/Inspired.mp3", "chapter": 2, "offset": 120},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 3, "offset": 60},
           {"track": "assets/music/Dreamer.mp3", "chapter": 4, "offset": 90},
           {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 5, "offset": 30}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
