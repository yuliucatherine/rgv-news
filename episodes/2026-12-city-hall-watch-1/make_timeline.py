"""Builds timeline.json for Episode 25 (CITY HALL WATCH #1). Chunked (owner Dec 10): each Part is a self-contained chunk whose
first line is its Short's hook, opening on a close-up or ground photo. Owner Dec 16: city/county meeting beat (publish/civic_watch.md).
VISUAL RULE: 5 street-level close-ups (Harlingen day, Brownsville airport dusk, Brownsville downtown mono, Mission day, Los Fresnos dusk),
no wide shot, 1 Commons photo (Old Cameron County Courthouse), each clip at most twice, nothing reused from another episode.
Pins only on TIGER intersections (verified Dec 16). Run: python3 episodes/2026-12-city-hall-watch-1/make_timeline.py"""
import json, os

E = "demo/ep25"
P = [0.15, 0.3]
CHC, CBA, CBE, CMI, CLF = (f"{E}/v_closeup_{n}.mp4" for n in ("harlingen_commerce", "bro_airport", "bro_elizabeth", "mission_conway", "losfresnos"))
PH = "assets/photos/ep25/ground/g_old_courthouse.jpg"
PHC = "Old Cameron County Courthouse, Brownsville · Photo: 25or6to4, CC BY-SA 3.0"
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line (pins mark intersections)"
S_HAR = "Source: KRGV (Dec 5, 2026)"
S_DRN = "Sources: RGV Business Journal (Oct 7 and Nov 3, 2026); Rio Grande Guardian (Sept 23, 2026)"
S_DRS = "Sources: RGV Business Journal (Dec 2, 2026); KRGV (Dec 6, 2026)"
S_VOTE = "Sources: KRGV; Texas Border Business (Dec 12, 2026). Unofficial results"
S_AIR = "Source: Texas Border Business (Dec 9, 2026)"
ALL = "Sources: KRGV; RGV Business Journal; Texas Border Business; Rio Grande Guardian"


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def I(path, w=1.0): return {"image": path, "weight": w}
def C(card, w=1.0): return {"card": card, "weight": w}
def stat(label, big, lines, accent="orange", w=1.0): return C({"type": "stat", "label": label, "big": big, "lines": lines, "accent": accent}, w)
def lst(title, items, accent="orange", w=1.0): return C({"type": "list", "title": title, "items": items, "accent": accent}, w)
def bars(title, rows, accent="orange", note=None, w=1.0):
    c = {"type": "bars", "title": title, "rows": rows, "accent": accent}
    if note: c["note"] = note
    return C(c, w)
def N(nid, visuals, **kw): return dict(narr=nid, visuals=visuals, pad=kw.pop("pad", P), **kw)
def section(tag, title, chapter, accent="orange"):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C({"type": "section", "tag": tag, "title": title, "accent": accent})],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    N("c00", [V(CHC, 0.0, None)], chapter="Cold open: what Valley city halls decided", credit=ZC),
    N("c01", [lst("CITY HALL WATCH #1", ["Harlingen: Commerce Street",
                                         "Brownsville: drainage fee",
                                         "Cameron County: children's care",
                                         "Mission, Los Fresnos: new mayors",
                                         "Brownsville: airport heights"], accent="blue")], credit=ALL),
    section("PART 1", "HARLINGEN'S COMMERCE STREET", "Part 1: Harlingen's $25M Commerce Street plan", accent="blue"),
    N("g1", [V(CHC, 9.0, None)], credit=ZC),
    N("g2", [stat("Commerce Street project, Harlingen", "~$25M", ["federal + state money; city pays about 2%",
                  "Phase 1: E Buchanan St to 77 (about 1 mile)"], accent="blue")], credit=S_HAR),
    N("g3", [lst("WHAT HAPPENS NEXT", ["Phase 1 start hoped: October 2027",
                                       "18 to 24 months of work",
                                       "Phases 2 and 3: still seeking money"], accent="orange")], credit=S_HAR),
    section("PART 2", "BROWNSVILLE'S DRAINAGE FEE", "Part 2: Brownsville's new drainage fee", accent="teal"),
    N("r1", [V(CBE, 0.0, None)], credit=ZC),
    N("r2", [bars("PROPOSED MONTHLY DRAINAGE FEE", [["Most homes", 6.25, "$6.25"], ["Smallest homes", 3.0, "$3.00"]],
                  accent="teal", note="Businesses: $6.25 per 3,600 sq ft of roofs and pavement")], credit=S_DRN),
    N("r3", [stat("Brownsville drainage utility", "$6.2-6.6M", ["a year, city estimates",
                  "rates: final vote still needed (Nov 3 report)"], accent="orange")], credit=S_DRN),
    section("PART 3", "CHILDREN'S HOSPITAL CARE", "Part 3: Cameron County's $600K for Driscoll", accent="orange"),
    N("p1", [I(PH)], credit=PHC),
    N("p2", [stat("For Driscoll in Brownsville", "$1.2M", ["$600K county grant (federal ARP money)",
                  "+ $600K anonymous donor match"], accent="orange")], credit=S_DRS),
    N("p3", [stat("Brownsville expansion, hoped timeline", "12-18 mo", ["Commissioner Garza (also on Driscoll's board)",
                  "opening date: not announced"], accent="teal")], credit=S_DRS),
    section("PART 4", "NEW MAYORS", "Part 4: New mayors in Mission and Los Fresnos", accent="blue"),
    N("n1", [V(CMI, 0.0, None)], credit=ZC),
    N("n2", [bars("MISSION MAYOR RUNOFF, DEC 12", [["Rick Salinas", 4315, "4,315"], ["Norie Gonzalez Garza", 3229, "3,229"]],
                  accent="blue", note="Unofficial results", w=0.55), V(CLF, 0.0, None, w=0.45)], credit=S_VOTE),
    N("n3", [stat("Weslaco at-large commission seat", "942-703", ["Johnny Salinas Jr. over Israel Gonzalez Jr.",
                  "unofficial until canvassed"], accent="orange")], credit=S_VOTE),
    section("PART 5", "AIRPORT HEIGHT RULES", "Part 5: Brownsville's airport height rules on hold", accent="teal"),
    N("f1", [V(CBA, 0.0, None)], credit=ZC),
    N("f2", [V(CBA, 9.0, None, w=0.45), stat("Outside the runway protection zone", "~100 ft", ["height airport staff said you could still build",
                  "Brownsville South Padre Island Intl. Airport"], accent="teal", w=0.55)], credit=S_AIR),
    N("f3", [lst("AIRPORT OVERLAY: WHAT'S NEXT", ["Outreach through Feb 2",
                                                  "Public forum: January",
                                                  "No vote before February"], accent="teal")], credit=S_AIR),
    section("PART 6", "WHAT IT MEANS FOR YOU", "Part 6: What it means for residents and investors", accent="orange"),
    N("m1", [V(CMI, 9.0, None)], credit=ZC),
    N("m2", [lst("IF YOU LIVE HERE", ["Brownsville: watch your bill once rates are set",
                                      "Harlingen: plan for Commerce St work"], accent="teal")], credit=ALL),
    N("m3", [I(PH)], credit=PHC),
    N("m4", [lst("IF YOU OWN OR BUILD", ["Drainage fee based on paved area",
                                         "Height rules near the airport",
                                         "New leaders in Mission, Los Fresnos"], accent="orange")], credit=ALL),
    N("w1", [lst("OUR WATCH LIST", ["McAllen's new city golf course",
                                    "Brownsville drainage rates",
                                    "February airport vote"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]
for b in B:
    if b.get("narr"): b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep25/episode25.mp4",
       "audio_dir": "episodes/2026-12-city-hall-watch-1/audio",
       "narration_json": "episodes/2026-12-city-hall-watch-1/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 0, "offset": 30},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 1, "offset": 60},
           {"track": "assets/music/Inspired.mp3", "chapter": 2, "offset": 40},
           {"track": "assets/music/Dreamer.mp3", "chapter": 3, "offset": 20},
           {"track": "assets/music/Crusade_Heavy_Industry.mp3", "chapter": 4, "offset": 50},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 5, "offset": 30},
           {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 6, "offset": 20}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
