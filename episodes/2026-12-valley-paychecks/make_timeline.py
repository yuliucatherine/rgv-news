"""Builds timeline.json for Episode 24 (Valley paychecks vs. costs). Chunked (owner Dec 10): each Part is a self-contained chunk
whose first line is its Short's hook, opening on a close-up. Not education (after Ep21-23). Neutral: averages called averages.
VISUAL RULE: 3 street-level close-ups (San Benito dusk, Mercedes day, McAllen mono), ONE wide (Cameron locator, navy), each clip
at most twice, nothing reused from another episode. No Commons photo (Commons searches timed out Dec 15). Pins only on TIGER intersections.
Run: python3 episodes/2026-12-valley-paychecks/make_timeline.py"""
import json, os

E = "demo/ep24"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
CSB, CMER, CMN = (f"{E}/v_closeup_{n}.mp4" for n in ("sanbenito", "mercedes", "mcallen_nolana"))
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line (pins mark intersections)"
S_BLS = "Source: U.S. Bureau of Labor Statistics, County Employment and Wages, Q2 2026 (Dec 2026)"
S_FUEL = "Sources: AAA Texas (Dec 4, 2026); LendingTree analysis of AAA data (Dec 8, 2026)"
S_HOME = "Source: Texas A&M Real Estate Center via RGV Business Journal (Nov 23, 2026)"
ALL = "Sources: BLS; AAA; Texas A&M Real Estate Center"


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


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
    # 0-1 cold open
    N("c00", [V(LOC, 2.0, None)], chapter="Cold open: fastest wage growth, still behind", credit="Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"),
    N("c01", [lst("VALLEY PAYCHECKS VS. COSTS", ["Cameron County wages",
                                                 "Hidalgo County wages",
                                                 "Gas and diesel now",
                                                 "Home sales"], accent="blue")], credit=ALL),
    # 2-5 chunk s201_cameron_wages
    section("PART 1", "CAMERON PAYCHECKS", "Part 1: Cameron County wages", accent="blue"),
    N("a1", [V(CSB, 0.0, None)], credit=ZC),
    N("a2", [bars("AVG WEEKLY WAGE, Q2 2026", [["U.S.", 1500, "$1,500"], ["Texas", 1487, "$1,487"], ["Cameron Co.", 973, "$973"]],
                  accent="blue", note="Change over the year: U.S. +4.5%, Texas +4.7%, Cameron +10.9%")], credit=S_BLS),
    N("a3", [V(LOC, 0.0, None)], credit="Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"),
    # 6-9 chunk s202_hidalgo_wages
    section("PART 2", "HIDALGO PAYCHECKS", "Part 2: Hidalgo County wages", accent="orange"),
    N("b1", [V(CMER, 0.0, None)], credit=ZC),
    N("b2", [stat("Hidalgo County avg weekly wage, Q2 2026", "$873", ["+3.7% in a year (Texas: +4.7%)",
                  "lowest among Texas's large counties"], accent="orange")], credit=S_BLS),
    N("b3", [bars("JOBS, JUNE 2026", [["Hidalgo Co.", 297100, "297,100"], ["Cameron Co.", 154900, "154,900"]],
                  accent="teal", note="Change over the year: Hidalgo +0.7%, Cameron +0.3%")], credit=S_BLS),
    # 10-13 chunk s203_fuel_prices
    section("PART 3", "GAS AND DIESEL", "Part 3: What fuel costs now", accent="teal"),
    N("f1", [V(CMER, 9.0, None)], credit=ZC),
    N("f2", [bars("U.S. PRICE CHANGE IN A YEAR", [["Diesel", 48, "+48%"], ["Gas", 17, "+17%"]],
                  accent="orange", note="LendingTree analysis of AAA data, Dec 8, 2026")], credit=S_FUEL),
    N("f3", [stat("Texas averages, Dec 4 (AAA)", "$4.99", ["diesel, per gallon",
                  "regular gas: about $3.04"], accent="teal")], credit=S_FUEL),
    # 14-17 chunk s204_home_sales
    section("PART 4", "HOME SALES", "Part 4: Valley home sales", accent="blue"),
    N("h1", [V(CMN, 0.0, None)], credit=ZC),
    N("h2", [bars("OCTOBER HOME SALES, McALLEN METRO", [["Oct 2025", 370, "370"], ["Oct 2026", 344, "344"]],
                  accent="blue", note="Brownsville-Harlingen metro: about -8%")], credit=S_HOME),
    N("h3", [stat("Valley home sales, Jan-Oct 2026", "~6,000", ["about 4% ahead of 2025",
                  "November data: later this month"], accent="orange")], credit=S_HOME),
    # 18-22 chunk s205_what_it_means
    section("PART 5", "WHAT IT MEANS FOR YOU", "Part 5: What it means for workers, buyers and investors", accent="orange"),
    N("m1", [V(CSB, 9.0, None, w=0.5), V(CMN, 9.0, None, w=0.5)], credit=ZC),
    N("m2", [lst("IF YOU WORK HERE", ["Compare your pay with county averages",
                                      "Averages don't mean every paycheck rose"], accent="teal")], credit=S_BLS),
    N("m3", [lst("IF YOU'RE BUYING", ["Fewer sales: room to negotiate",
                                      "Get preapproved, compare 2+ lenders"], accent="blue")], credit=S_HOME),
    N("m4", [lst("IF YOU INVEST OR RUN A BUSINESS", ["Wages lift spending power",
                                                    "Diesel raises costs",
                                                    "Next county wage data: March"], accent="orange")], credit=ALL),
    # 23 watch list
    N("w1", [lst("OUR WATCH LIST", ["November home sales",
                                    "Fuel prices into 2027",
                                    "Next federal wage report"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]
for b in B:
    if b.get("narr"): b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep24/episode24.mp4",
       "audio_dir": "episodes/2026-12-valley-paychecks/audio",
       "narration_json": "episodes/2026-12-valley-paychecks/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 0, "offset": 45},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 1, "offset": 60},
           {"track": "assets/music/Inspired.mp3", "chapter": 2, "offset": 20},
           {"track": "assets/music/Crusade_Heavy_Industry.mp3", "chapter": 3, "offset": 30},
           {"track": "assets/music/Dreamer.mp3", "chapter": 4, "offset": 90},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 5, "offset": 60}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
