"""Builds timeline.json for Episode 16 (Edinburg's growth: lots, retail, water, roads).
Neutral: city figures attributed to the city / Mayor Ochoa's Apr 9, 2026 State of the City; plans called plans.
Project sites (UTRGV research center, SH 68 alignment, water plant) are NOT pinned: no confirmed sites; photos labeled by area only.
New Blender angle: late afternoon, from north of Edinburg heading south toward downtown (Ep2's Edinburg shot was a morning SW->NE pass).
Run: python3 episodes/2026-12-edinburg-growth/make_timeline.py"""
import json, os

E = "demo/ep16"
P = [0.15, 0.3]
FLY = f"{E}/v_edinburg_south_s.mp4"
USGS = "Imagery: USGS The National Map"
SOTC = "Source: RGV Business Journal (Apr 9, 2026), Mayor Ochoa's State of the City"
LOTS = "Sources: Valley Business Report; UTRGV Rider (State of the City coverage, Apr 2026)"
PIPE = "Sources: RGV Business Journal (Apr 9, 2026); Valley Business Report (Apr 2026)"
UTRGV = "Source: KRGV (Apr 21, 2026)"
SH68 = "Sources: TxDOT SH 68 materials (Feb 2023); Rio Grande Guardian (Nov 26, 2025)"
ALL = "Sources: RGV Business Journal; Valley Business Report; KRGV; Rio Grande Guardian; TxDOT"


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def IMG(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5), place=None, credit=None):
    d = next(f"assets/photos/{e}/aerial" for e in ("ep16", "ep15", "ep2") if os.path.exists(f"assets/photos/{e}/aerial/{name}.jpg"))
    return {"image": f"{d}/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan),
            "credit": credit or (f"{place} · {USGS}" if place else USGS)}


def C(card, w=1.0): return {"card": card, "weight": w}
def stat(label, big, lines, accent="orange", w=1.0): return C({"type": "stat", "label": label, "big": big, "lines": lines, "accent": accent}, w)
def lst(title, items, accent="orange", w=1.0): return C({"type": "list", "title": title, "items": items, "accent": accent}, w)
def tl(title, points, accent="orange", w=1.0): return C({"type": "timeline", "title": title, "points": points, "accent": accent}, w)
def N(nid, visuals, **kw): return dict(narr=nid, visuals=visuals, pad=kw.pop("pad", P), **kw)
def K(words, at=0.4, step=0.4, hold=2.8, size=120):
    return {"words": words, "at": at, "step": step, "hold": hold, "size": size, "box": "0x091020@0.55"}


def section(tag, title, chapter, accent="orange"):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C({"type": "section", "tag": tag, "title": title, "accent": accent})],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    N("n00", [V(FLY, 0, 12.0, w=0.6),
              stat("Edinburg · new home lots", "867 → 1,631", ["recorded in 2025 → proposed by April 2026",
                                                              "population +2.6% in a year (city)"], w=0.4)],
      chapter="Cold open: Edinburg's growth", credit=LOTS),
    N("n01", [lst("ALSO IN THE MIX", ["Retail sales: $2B in 2025, a first",
                                      "Water: own supply promised by 2030",
                                      "SH 68: anticipated start 2029"], accent="teal")], credit=ALL),
    N("n02", [IMG("a_edinburg_north", zoom=(1.0, 1.12), place="North Edinburg")],
      kinetic=K(["BUILT", "OR PLANNED?"], at=0.6, step=0.5, size=120)),
    section("PART 1", "THE GROWTH", "Part 1: The growth"),
    N("n03", [IMG("a_edinburg_downtown", 0.45, zoom=(1.0, 1.12), pan=(0.45, 0.5, 0.55, 0.45), place="Downtown Edinburg"),
              stat("Edinburg population (city figures)", "108,733", ["2024, up 2.6% from 105,956 in 2023",
                                                                    "city expects 113,000+ by 2028"], w=0.55)], credit=SOTC),
    N("n04", [stat("Edinburg construction, 2025 (city)", "$407M+", ["construction activity citywide",
                                                                   "commercial permit value: +110% vs 2024"], accent="teal")], credit=SOTC),
    N("n05", [stat("Edinburg retail sales", "$2B", ["in 2025, a first for the city"], accent="blue")], credit=SOTC),
    section("PART 2", "THE PIPELINE", "Part 2: The pipeline"),
    N("n06", [tl("SUBDIVISIONS: RECORDED → PROPOSED", [["32", "2025: 867 lots, 248 acres"], ["45", "2026 by April: 1,631 lots"]]),
              IMG("a_edinburg_north", 0.4, zoom=(1.08, 1.2), pan=(0.4, 0.55, 0.55, 0.45), place="North Edinburg")], credit=LOTS),
    N("n07", [lst("THE 127 FIGURE", ["~127 more subdivisions in the city's count",
                                     "One report: under construction",
                                     "Another: planned (pipeline)",
                                     "Not the same as finished homes"], accent="teal")], credit=PIPE),
    N("n08", [IMG("a_utrgv_edinburg", 0.45, zoom=(1.0, 1.12), place="UTRGV Edinburg campus", credit="UTRGV Edinburg campus · project site not shown · " + USGS),
              stat("UTRGV biomedical research center", "$160M", ["announced by Mayor Ochoa (Apr 9)",
                                                                "no timetable or street address given"], accent="blue", w=0.55)], credit=UTRGV),
    section("PART 3", "WHAT COULD SLOW IT", "Part 3: What could slow it"),
    N("n09", [lst("WATER", ["Mayor: own water supply by 2030",
                            "Studying: brackish groundwater desalination",
                            "Also: water reclamation",
                            "Site and cost: not announced"], accent="blue")], credit=SOTC),
    N("n10", [stat("Edinburg wastewater plant", "~$33M", ["expansion: 12.3 → 13.5 million gallons a day",
                                                         "city capital plan: ~$275M over the next few years"], accent="teal")], credit=SOTC),
    N("n11", [IMG("a_edinburg_east", 0.4, zoom=(1.0, 1.12), place="East Edinburg", credit="East Edinburg · SH 68 route not shown · " + USGS),
              tl("STATE HIGHWAY 68 (~22 MILES)", [["2026", "start, per TxDOT in 2023"], ["2029", "north section, per Nov 2025"]], w=0.6)], credit=SH68),
    section("PART 4", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 4: What it means for builders, buyers and lenders"),
    N("n12", [lst("IF YOU BUILD", ["Lots proposed by April: ~2x 2025's total",
                                   "Price against new competition",
                                   "Check water and sewer capacity for your phase"])], credit=LOTS),
    N("n13", [lst("IF YOU BUY", ["Growth and retail: real",
                                 "Water plan and SH 68: years out",
                                 "Ask which lines serve the lot today"], accent="teal")], credit=ALL),
    N("n14", [lst("IF YOU LEND", ["Subdivisions aren't sales",
                                  "Check permits, closings, utility capacity",
                                  "No timeline, no underwriting credit"], accent="blue")], credit=ALL),
    N("n15", [lst("OUR WATCH LIST", ["Water supply decision",
                                     "SH 68 letting date",
                                     "UTRGV research center timeline",
                                     "Next subdivision and permit counts"])], credit=ALL),
    N("n16", [V(FLY, 6.0, 9.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep16/episode16.mp4",
       "audio_dir": "episodes/2026-12-edinburg-growth/audio",
       "narration_json": "episodes/2026-12-edinburg-growth/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 0, "offset": 15},
           {"track": "assets/music/Inspired.mp3", "chapter": 1, "offset": 60},
           {"track": "assets/music/I_Can_Feel_it_Coming.mp3", "chapter": 2, "offset": 20},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 40},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 4, "offset": 30}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
