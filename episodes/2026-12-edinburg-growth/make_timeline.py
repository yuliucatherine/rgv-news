"""Builds timeline.json for Episode 16 (Edinburg's growth: lots, retail, water, roads).
Neutral: city figures attributed to the city / Mayor Ochoa's Apr 9, 2026 State of the City; plans called plans.
Project sites (UTRGV research center, SH 68 alignment, water plant) are NOT pinned: no confirmed sites; photos labeled by area only.
New Blender angle: late afternoon, from north of Edinburg heading south toward downtown (Ep2's Edinburg shot was a morning SW->NE pass).
Run: python3 episodes/2026-12-edinburg-growth/make_timeline.py"""
import json, os

E = "demo/ep16"; E2 = "demo/ep16v2"   # Dec 9 refresh: new Blender shots in demo/ep16v2
P = [0.15, 0.3]
FLY = f"{E}/v_edinburg_south_s.mp4"   # v1 flyover (retired Dec 9)
RMAP = f"{E2}/v_roadmap_s.mp4"     # stylized road map, roads draw on (TIGER), slow high orbit
UTO = f"{E2}/v_utrgv_s.mp4"       # morning orbit over the UTRGV Edinburg campus, shallow focus
RF = "Roads: U.S. Census TIGER/Line · stylized USGS imagery"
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


GC = json.load(open("assets/photos/ep16/ground/credits.json"))


def GP(name, w=1.0, zoom=(1.0, 1.1), pan=(0.5, 0.5, 0.5, 0.5)):
    """Ground-level photo (Wikimedia Commons, credited on screen)."""
    return {"image": f"assets/photos/ep16/ground/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": GC[name]["credit"]}


def BGP(name, mode="side", focus=(0.5, 0.5)):
    """Card background from a ground photo: {"bg", "bg_mode", "bg_focus", "footer" (photo credit)}."""
    return {"bg": f"assets/photos/ep16/ground/{name}.jpg", "bg_mode": mode, "bg_focus": list(focus), "footer": GC[name]["credit"]}


def BGV(video, t, mode="side", footer=None):
    """Card background from a Blender shot: the raw render frame at video time t (no 2D labels baked in).
    The smoothed shots run 24 s from 288 frames, so frame = t * 12."""
    fdir = {RMAP: f"{E2}/roadmap", UTO: f"{E2}/utrgv"}[video]
    d = {"bg": f"{fdir}/f{max(1, min(288, round(t * 12))):04d}.png", "bg_mode": mode}
    if footer: d["footer"] = footer
    return d


def bars(title, rows, accent="orange", note=None, w=1.0, **bg):
    c = {"type": "bars", "title": title, "rows": rows, "accent": accent}
    if note: c["note"] = note
    c.update(bg); return C(c, w)


def IMG(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5), place=None, credit=None):
    d = next(f"assets/photos/{e}/aerial" for e in ("ep16", "ep15", "ep2") if os.path.exists(f"assets/photos/{e}/aerial/{name}.jpg"))
    return {"image": f"{d}/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan),
            "credit": credit or (f"{place} · {USGS}" if place else USGS)}


def C(card, w=1.0): return {"card": card, "weight": w}
def stat(label, big, lines, accent="orange", w=1.0, **bg): return C(dict({"type": "stat", "label": label, "big": big, "lines": lines, "accent": accent}, **bg), w)
def lst(title, items, accent="orange", w=1.0, **bg): return C(dict({"type": "list", "title": title, "items": items, "accent": accent}, **bg), w)
def tl(title, points, accent="orange", w=1.0, **bg): return C(dict({"type": "timeline", "title": title, "points": points, "accent": accent}, **bg), w)
def N(nid, visuals, **kw): return dict(narr=nid, visuals=visuals, pad=kw.pop("pad", P), **kw)
def K(words, at=0.4, step=0.4, hold=2.8, size=120):
    return {"words": words, "at": at, "step": step, "hold": hold, "size": size, "box": "0x091020@0.55"}


def section(tag, title, chapter, accent="orange", **bg):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C(dict({"type": "section", "tag": tag, "title": title, "accent": accent}, **bg))],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    N("n00", [V(RMAP, 6.0, 7.5, w=0.55),
              bars("NEW HOME LOTS IN EDINBURG", [["Recorded in 2025", 867, "867"], ["Proposed by April 2026", 1631, "1,631"]],
                   note="Proposed lots are plans, not finished homes", w=0.45, **BGV(RMAP, 23.0, "full"))],
      chapter="Cold open: Edinburg's growth", credit=LOTS),
    N("n01", [lst("ALSO IN THE MIX", ["Retail sales: $2B in 2025, a first",
                                      "Water: own supply promised by 2030",
                                      "SH 68: anticipated start 2029"], accent="teal", **BGP("g_city_hall_walk"))], credit=ALL),
    N("n02", [V(UTO, 0.5, 10.5)],
      kinetic=K(["BUILT", "OR PLANNED?"], at=0.6, step=0.5, size=120)),
    section("PART 1", "THE GROWTH", "Part 1: The growth", **BGP("g_city_hall", "full")),
    N("n03", [GP("g_old_jail", 0.4, zoom=(1.0, 1.1), pan=(0.5, 0.45, 0.5, 0.55)),
              stat("Edinburg population (city figures)", "108,733", ["2024: up 2.6% from 105,956",
                                                                    "City expects 113,000+ by 2028"], w=0.6, **BGP("g_city_hall"))], credit=SOTC),
    N("n04", [stat("Edinburg construction, 2025 (city)", "$407M+", ["Construction activity citywide",
                                                                   "Commercial permit value: +110% vs 2024"], accent="teal",
                   **BGV(RMAP, 21.5, footer=RF))], credit=SOTC),
    N("n05", [stat("Edinburg retail sales", "$2B", ["In 2025, a first for the city"], accent="blue", **BGP("g_city_hall_walk", focus=(0.5, 0.6)))], credit=SOTC),
    section("PART 2", "THE PIPELINE", "Part 2: The pipeline", **BGV(RMAP, 19.0, "full")),
    N("n06", [bars("SUBDIVISIONS", [["Recorded in 2025", 32, "32"], ["Proposals by April 2026", 45, "45"]],
                   note="Lots: 867 recorded in 2025 → 1,631 proposed by April", w=0.62, **BGV(RMAP, 22.5, "full")),
              V(RMAP, 13.0, None, w=0.38)], credit=LOTS),
    N("n07", [lst("THE 127 FIGURE", ["~127 more subdivisions in the city's count",
                                     "One report: under construction",
                                     "Another: planned (pipeline)",
                                     "Not the same as finished homes"], accent="teal", **BGV(UTO, 7.0, footer="Edinburg · Imagery: USGS The National Map"))], credit=PIPE),
    N("n08", [V(UTO, 12.0, None, w=0.45),
              stat("UTRGV biomedical research center", "$160M", ["Announced by Mayor Ochoa (Apr 9)",
                                                                "No timetable or street address given"], accent="blue", w=0.55,
                   bg="assets/photos/ep16/ground/g_utrgv_med.jpg", bg_mode="side",
                   footer="Pictured: existing UTRGV Medical Education Building · " + GC["g_utrgv_med"]["credit"].split(" · ")[1])], credit=UTRGV),
    section("PART 3", "WHAT COULD SLOW IT", "Part 3: What could slow it", **BGP("g_old_jail", "full")),
    N("n09", [lst("WATER", ["Mayor: own water supply by 2030",
                            "Studying: brackish groundwater desalination",
                            "Also: water reclamation",
                            "Site and cost: not announced"], accent="blue", **BGP("g_city_hall", focus=(0.6, 0.5)))], credit=SOTC),
    N("n10", [bars("WASTEWATER CAPACITY", [["Today", 12.3, "12.3"], ["After ~$33M expansion", 13.5, "13.5"]],
                   accent="teal", note="Million gallons a day. City capital plan: ~$275M over the next few years", **BGV(RMAP, 20.5, "full", footer=RF))], credit=SOTC),
    N("n11", [V(RMAP, 16.0, None, w=0.4),
              tl("STATE HIGHWAY 68 (~22 MILES)", [["2026", "start, per TxDOT in 2023"], ["2029", "north section, per Nov 2025"]], w=0.6,
                 **BGV(RMAP, 23.8, "full", footer="SH 68 route not shown · " + RF))], credit=SH68),
    section("PART 4", "WHAT IT MEANS IF YOU BUY, BUILD OR LEND", "Part 4: What it means for builders, buyers and lenders", **BGP("g_gazebo", "full")),
    N("n12", [lst("IF YOU BUILD", ["Lots proposed by April: ~2x 2025's total",
                                   "Price against new competition",
                                   "Check water and sewer capacity for your phase"], **BGV(RMAP, 18.5, footer=RF))], credit=LOTS),
    N("n13", [lst("IF YOU BUY", ["Growth and retail: real",
                                 "Water plan and SH 68: years out",
                                 "Ask which lines serve the lot today"], accent="teal", **BGP("g_gazebo"))], credit=ALL),
    N("n14", [lst("IF YOU LEND", ["Subdivisions aren't sales",
                                  "Check permits, closings, utility capacity",
                                  "No timeline, no underwriting credit"], accent="blue", **BGV(UTO, 18.0, footer="Edinburg · Imagery: USGS The National Map"))], credit=ALL),
    N("n15", [lst("OUR WATCH LIST", ["Water supply decision",
                                     "SH 68 letting date",
                                     "UTRGV research center timeline",
                                     "Next subdivision and permit counts"], **BGP("g_utrgv_library"))], credit=ALL),
    N("n16", [V(UTO, 15.0, 8.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep16v2/episode16.mp4",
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
