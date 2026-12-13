"""Builds timeline.json for Episode 21 (UTRGV now). Chunked (owner Dec 10): each Part is a self-contained chunk whose
first line is its Short's hook, opening on a close-up or a ground photo. Education & health beat (owner Dec 11).
Neutral: university figures attributed to UTRGV; plans called plans; dates "expected". No students named or shown
(photos are of buildings and grounds only).
VISUAL RULE (owner Dec 10): 3 street-level close-ups (day/mono/dusk, different drift), ONE wide (locator, sand palette),
Commons photos new to this episode (Ep16's UTRGV photos NOT reused), each clip/photo at most twice (stills count).
Pins only on TIGER intersections: N Sugar Rd at W Van Week St (site named in the 2024 reports), University Blvd at
Ringgold Rd (Brownsville campus), Veterans Dr at Treasure Hills Blvd (Harlingen). Not drawn: building footprints.
Run: python3 episodes/2026-12-utrgv-now/make_timeline.py"""
import json, os

E = "demo/ep21"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
CDORM, CBRO, CHAR = (f"{E}/v_closeup_{n}.mp4" for n in ("sugar_vanweek", "brownsville_univ", "harlingen_veterans"))
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line"
S_EN = "Sources: UTRGV (Aug 26, 2026); The Monitor (Aug 28, 2026)"
S_SP = "Sources: UTRGV (Jan 20, 2026); UTRGV (Aug 26, 2026)"
S_DO = "Sources: UT System regents (May 2024) via MyRGV, The Rider, ConnectCRE; City of Edinburg"
S_HS = "Sources: KRGV (Apr 27, 2026); UTRGV (2025-2026)"
S_VA = "Source: KRGV (Nov 21, 2026)"
S_SW = "Sources: Texas Public Radio (Nov 5, 2026); USDA"
ALL = "Sources: UTRGV; KRGV; Texas Public Radio; The Monitor"
GC = json.load(open("assets/photos/ep21/ground/credits.json"))


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def GP(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5)):
    return {"image": f"assets/photos/ep21/ground/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": GC[name]["credit"]}


def BGP(name, mode="side", focus=(0.5, 0.5)):
    return {"bg": f"assets/photos/ep21/ground/{name}.jpg", "bg_mode": mode, "bg_focus": list(focus), "footer": GC[name]["credit"]}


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
    N("c00", [GP("g_edinburg_front", zoom=(1.0, 1.14), pan=(0.5, 0.5, 0.55, 0.45))], chapter="Cold open: a record first day", credit=S_EN),
    N("c01", [lst("UTRGV NOW", ["Enrollment: a record first day",
                                "A new Edinburg dorm",
                                "New health schools and a VA deal",
                                "What it means for you"], accent="blue",
              **BGP("g_science_bldg", "full"))], credit=ALL),
    # 2-6 chunk s184_record_36k
    section("PART 1", "A RECORD FIRST DAY", "Part 1: Enrollment", accent="blue"),
    N("e1", [GP("g_edinburg_front", zoom=(1.12, 1.0), pan=(0.4, 0.5, 0.6, 0.5))], credit=S_EN),
    N("e2", [stat("UTRGV freshmen, fall 2026 (first day)", "7,373", ["the largest freshman class,", "according to the university"],
                  accent="blue")], credit=S_EN),
    N("e3", [lst("TWO KINDS OF COUNTS", ["First day: 36,466 (UTRGV)",
                                         "Official count: after ~12 class days",
                                         "Official fall figure: not found yet"], accent="orange")], credit="Sources: UTRGV (Aug 26, 2026); KRGV (Aug 2026)"),
    N("e4", [bars("UTRGV STUDENTS", [["Spring 2026", 32429, "32,429"], ["Fall 2026, first day", 36466, "36,466"]],
                  accent="blue", note="Both reported by UTRGV as records for their semester")], credit=S_SP),
    # 7-10 chunk s185_dorm_550
    section("PART 2", "A NEW EDINBURG DORM", "Part 2: The new residence hall", accent="teal"),
    N("d1", [V(CDORM, 0.0, None)], credit=ZC),
    N("d2", [stat("Approved by UT System regents, May 2024", "~$135M", ["550-bed residence hall", "500-seat dining hall"],
                  accent="teal", **BGS("closeup_sugar_vanweek", 390, footer="N Sugar Rd at W Van Week St, Edinburg · " + ZC))], credit=S_DO),
    N("d3", [bars("ON-CAMPUS BEDS (REPORTED AT APPROVAL)", [["Before the new hall", 810, "810"], ["With the new hall", 1360, "1,360"]],
                  accent="teal", note="Completion expected early 2027; students moving in fall 2027")], credit=S_DO),
    # 11-14 chunk s186_health_schools
    section("PART 3", "NEW HEALTH SCHOOLS", "Part 3: Podiatry and optometry", accent="orange"),
    N("g1", [GP("g_brownsville_bridge", zoom=(1.0, 1.12), pan=(0.45, 0.5, 0.55, 0.5))], credit=S_HS),
    N("g2", [V(CBRO, 0.0, None)], credit=S_HS + " · " + ZC),
    N("g3", [tl("UTRGV SCHOOL OF OPTOMETRY", [["Fall 2027", "first class (planned)"], ["Pending", "accreditation"],
                                               ["~20-40", "students to start"]], accent="orange")], credit="Source: UTRGV (2025), via news reports"),
    # 15-18 chunk s187_va_specialists
    section("PART 4", "UTRGV DOCTORS AT THE VA", "Part 4: The Harlingen VA deal", accent="blue"),
    N("v1", [V(CHAR, 0.0, None)], credit=ZC),
    N("v2", [lst("UTRGV + HARLINGEN VA", ["Gastroenterology and orthopedics",
                                          "Inside VA facilities, incl. Harlingen's surgery center",
                                          "Start date: not announced"], accent="blue")], credit=S_VA),
    N("v3", [stat("VA Texas Valley Coastal Bend", "~52,000", ["veterans served", "Training for UTRGV students and residents"],
                  accent="blue", **BGS("closeup_harlingen_veterans", 390, footer="Veterans Dr at Treasure Hills Blvd, Harlingen · " + ZC))], credit=S_VA),
    # 19-22 chunk s188_screwworm
    section("PART 5", "HUNTING SCREWWORM", "Part 5: Screwworm research", accent="teal"),
    N("x1", [GP("g_sterile_fly", zoom=(1.0, 1.15), pan=(0.5, 0.55, 0.45, 0.5))], credit=S_SW),
    N("x2", [stat("USDA grant to UTRGV", "$2.2M", ["1 of 40 projects nationwide", "~$105M USDA round for early detection"],
                  accent="teal", **BGP("g_screwworm_fly", focus=(0.6, 0.5)))], credit=S_SW),
    N("x3", [GP("g_screwworm_fly", zoom=(1.12, 1.0), pan=(0.6, 0.5, 0.5, 0.5))], credit=S_SW),
    # 23-27 chunk s189_what_it_means
    section("PART 6", "WHAT IT MEANS FOR YOU", "Part 6: What it means for renters, families and investors", accent="orange"),
    N("m1", [GP("g_science_bldg", zoom=(1.0, 1.12), pan=(0.4, 0.5, 0.6, 0.5))], credit=ALL),
    N("m2", [V(LOC, 0.0, None)], credit="Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"),
    N("m3", [lst("IF YOU LIVE OR WORK HERE", ["More health programs in the Valley",
                                              "Optometry: still needs accreditation",
                                              "VA specialists: start date not announced"], accent="teal",
              **BGS("closeup_brownsville_univ", 390, footer="University Blvd at Ringgold Rd, Brownsville · " + ZC))], credit=ALL),
    N("m4", [lst("IF YOU INVEST", ["Seven first-day records in a row",
                                   "Watch dates, not announcements",
                                   "This is not financial advice"], accent="orange")], credit=S_EN),
    # 28 watch list
    N("w1", [lst("OUR WATCH LIST", ["Official fall enrollment count",
                                    "Optometry accreditation decision",
                                    "Edinburg dorm opening (2027)"], accent="blue")], pad=[0.3, 1.5], credit=ALL),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep21/episode21.mp4",
       "audio_dir": "episodes/2026-12-utrgv-now/audio",
       "narration_json": "episodes/2026-12-utrgv-now/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Inspired.mp3", "chapter": 0, "offset": 20},
           {"track": "assets/music/Dreamer.mp3", "chapter": 1, "offset": 40},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 2, "offset": 60},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 3, "offset": 90},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 4, "offset": 50},
           {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 5, "offset": 60},
           {"track": "assets/music/Inspired.mp3", "chapter": 6, "offset": 140}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
