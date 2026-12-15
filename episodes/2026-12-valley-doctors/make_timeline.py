"""Builds timeline.json for Episode 23 (Training the Valley's doctors). Chunked (owner Dec 10): each Part is a self-contained chunk
whose first line is its Short's hook, opening on a close-up or a ground photo. Education & health beat (owner Dec 11).
Neutral: figures attributed; plans called plans; no opening dates claimed.
VISUAL RULE: 3 street-level close-ups (McAllen E Dove/N McColl day, Edinburg-McAllen McColl/Trenton mono, Harlingen Treasure Hills/Haine dusk),
ONE wide (Hidalgo locator, sand), Commons photos new to the channel, each clip/photo at most twice. Pins only on TIGER intersections (not building sites).
Run: python3 episodes/2026-12-valley-doctors/make_timeline.py"""
import json, os

E = "demo/ep23"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
CDM, CMT, CTH = (f"{E}/v_closeup_{n}.mp4" for n in ("dove_mccoll", "mccoll_trenton", "treasure_haine"))
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line (pins mark intersections, not buildings)"
S_MATCH = "Source: KRGV (Match Day, Mar 2026)"
S_DSHS = "Sources: KRGV (Mar 2026); Texas DSHS border health workforce (Jun 2025)"
S_CLASS = "Sources: KRGV (Jul 2026); The Rider"
S_UH = "Sources: University of Houston (Apr 23, 2026); DHR Health; KRGV"
S_AM = "Sources: Texas A&M (2024-2026); Texas A&M System capital plan"
S_DHR = "Sources: DHR Health (Jun 19, 2026); AMA FREIDA program listings"
ALL = "Sources: KRGV; University of Houston; DHR Health; Texas A&M"
GC = json.load(open("assets/photos/ep23/ground/credits.json"))


def V(path, ss=0, ln=None, w=1.0, credit=None):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    if credit: v["credit"] = credit
    return v


def GP(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5)):
    return {"image": f"assets/photos/ep23/ground/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": GC[name]["credit"]}


def C(card, w=1.0): return {"card": card, "weight": w}
def stat(label, big, lines, accent="orange", w=1.0): return C({"type": "stat", "label": label, "big": big, "lines": lines, "accent": accent}, w)
def lst(title, items, accent="orange", w=1.0): return C({"type": "list", "title": title, "items": items, "accent": accent}, w)
def tl(title, points, accent="orange", w=1.0): return C({"type": "timeline", "title": title, "points": points, "accent": accent}, w)
def bars(title, rows, accent="orange", note=None, w=1.0):
    c = {"type": "bars", "title": title, "rows": rows, "accent": accent}
    if note: c["note"] = note
    return C(c, w)
def N(nid, visuals, **kw): return dict(narr=nid, visuals=visuals, pad=kw.pop("pad", P), **kw)
def section(tag, title, chapter, accent="orange"):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C({"type": "section", "tag": tag, "title": title, "accent": accent})],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    # 0-1 cold open
    N("c00", [GP("g_utrgv_med", zoom=(1.0, 1.12), pan=(0.5, 0.55, 0.5, 0.5))], chapter="Cold open: 53 matched, 12 staying", credit=S_MATCH),
    N("c01", [lst("THE VALLEY'S DOCTOR PIPELINE", ["Match Day: who stays",
                                                   "A new medical school class",
                                                   "New buildings in McAllen",
                                                   "Residencies in Edinburg and Harlingen"], accent="blue")], credit=ALL),
    # 2-5 chunk s195_twelve_stay
    section("PART 1", "WHO STAYS", "Part 1: Match Day: who stays in the Valley", accent="blue"),
    N("a1", [GP("g_utrgv_med", zoom=(1.12, 1.0), pan=(0.55, 0.5, 0.45, 0.5))], credit=S_MATCH),
    N("a2", [bars("UTRGV MATCH DAY 2026", [["Matched", 53, "53"], ["Staying in Texas", 31, "31"], ["Training in the Valley", 12, "12"]],
                  accent="blue", note="KRGV, March 2026. Valley count is part of the Texas count")], credit=S_MATCH),
    N("a3", [lst("WHY IT MATTERS", ["Residency: the last step before practice",
                                    "Border counties: fewer providers per person (Texas DSHS)"], accent="orange")], credit=S_DSHS),
    # 6-9 chunk s196_class_of_56
    section("PART 2", "THE NEW CLASS", "Part 2: UTRGV's new medical school class", accent="orange"),
    N("b1", [V(CTH, 0.0, None)], credit=ZC),
    N("b2", [stat("UTRGV School of Medicine, entering class (Jul 2026)", "56", ["35 grew up in the Valley (KRGV)",
                  "leaders' stated goal: 80-100 a year"], accent="orange")], credit=S_CLASS),
    N("b3", [tl("FROM FIRST DAY TO DOCTOR", [["Jul 2026", "medical school starts"], ["2030", "M.D. (4 years)"], ["~2033", "residency done (3+ years)"]], accent="teal")], credit="Standard U.S. training length"),
    # 10-13 chunk s197_mcallen_center
    section("PART 3", "THE McALLEN CENTER", "Part 3: The UH and DHR center in McAllen", accent="teal"),
    N("k1", [V(CDM, 0.0, None)], credit=ZC),
    N("k2", [stat("UH + DHR Health center, McAllen", "$15M", ["state appropriation",
                  "4 stories: classrooms, simulation, research"], accent="teal")], credit=S_UH),
    N("k3", [V(CDM, 9.0, None)], credit=ZC),
    # 14-17 chunk s198_nurses_mcallen
    section("PART 4", "NURSES", "Part 4: Texas A&M's nursing building", accent="blue"),
    N("d1", [GP("g_mcallen_ridge", zoom=(1.0, 1.12), pan=(0.45, 0.55, 0.55, 0.5))], credit=S_AM),
    N("d2", [stat("Texas A&M nursing building, McAllen", "~$50M", ["opened January 2026",
                  "first cohort: 24 bachelor's nursing students"], accent="blue")], credit=S_AM),
    N("d3", [stat("Planned third building, A&M McAllen", "$50M", ["budget in A&M's capital plan",
                  "still in design: no construction date"], accent="orange")], credit=S_AM),
    # 18-21 chunk s199_dhr_residents
    section("PART 5", "RESIDENCIES", "Part 5: Residencies in Edinburg and Harlingen", accent="orange"),
    N("e1", [V(CMT, 0.0, None)], credit=ZC),
    N("e2", [V(CTH, 8.0, None)], credit=ZC),
    N("e3", [lst("DHR HEALTH RESIDENTS (JUNE 2026 GRADS)", ["Emergency, family, internal medicine",
                                                           "General surgery, urology",
                                                           "Pitch: cost of living below U.S. average"], accent="teal")], credit=S_DHR),
    # 22-26 chunk s200_what_it_means
    section("PART 6", "WHAT IT MEANS FOR YOU", "Part 6: What it means for patients, students and investors", accent="blue"),
    N("m1", [GP("g_mcallen_ridge", zoom=(1.12, 1.0), pan=(0.55, 0.5, 0.45, 0.5))], credit=ALL),
    N("m2", [lst("PATIENTS & FAMILIES", ["More programs: more appointments over time",
                                         "Training takes years"], accent="teal")], credit=ALL),
    N("m3", [V(LOC, 0.0, None)], credit="Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"),
    N("m4", [lst("INVESTORS & LANDLORDS", ["Students and residents need housing",
                                           "Watch opening dates, not groundbreakings"], accent="orange")], credit=ALL),
    # 27 watch list
    N("w1", [lst("OUR WATCH LIST", ["Match Day, March 2027",
                                    "UH + DHR center opening date",
                                    "A&M's third McAllen building"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]

PHOTO_HOOKS = {"c00", "a1", "d1", "m1"}   # photo credit + sources stack: sit below the captions (QC Dec 12)
for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1052 if b["narr"] in PHOTO_HOOKS else 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep23/episode23.mp4",
       "audio_dir": "episodes/2026-12-valley-doctors/audio",
       "narration_json": "episodes/2026-12-valley-doctors/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 0, "offset": 20},
           {"track": "assets/music/Inspired.mp3", "chapter": 1, "offset": 40},
           {"track": "assets/music/Dreamer.mp3", "chapter": 2, "offset": 60},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 3, "offset": 90},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 4, "offset": 40},
           {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 5, "offset": 60},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 6, "offset": 120}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
