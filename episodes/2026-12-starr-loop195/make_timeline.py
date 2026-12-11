"""Builds timeline.json for Episode 19 (Starr County: State Loop 195, the U.S. 83 relief route, and Union WSC's new river intake).
Neutral: TxDOT/USDA/Census figures attributed; bid dates called expectations; the Edinburg extension called a study.
Pins only on Census TIGER intersections with U.S. 83 (labeled as such); the only TxDOT-named endpoint pinned is
U.S. 83 at Loma Blanca Rd in Roma. No project alignment drawn (no TxDOT schematic reachable here).
VISUAL RULE (owner Dec 10): 4 close street-level zooms (pipeline/closeup_zoom.py; day/dusk/mono/day, different drift),
ONE wide shot (locator_pins, sand palette), Commons ground photos, nothing from another episode, each clip/photo at most twice.
Run: python3 episodes/2026-12-starr-loop195/make_timeline.py"""
import json, os

E = "demo/ep19"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
C755, C3167, CROMA, C1430 = (f"{E}/v_closeup_{n}.mp4" for n in ("rgc_fm755", "fm3167", "roma_lomablanca", "fm1430"))
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line"
LC = "Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"
S_TX = "Sources: TxDOT via Texas Border Business (Dec 2, 2025); KRGV (Jul 1, 2026)"
S_ST = "Source: KRGV (Dec 15, 2025): TxDOT feasibility study"
S_WA = "Sources: USDA Rural Development (Oct 29, 2026); Bureau of Reclamation (2023 application)"
S_CE = "Source: U.S. Census Bureau QuickFacts (2025 estimate; ACS 2020-2024)"
ALL = "Sources: TxDOT; KRGV; USDA; Census Bureau"
GC = json.load(open("assets/photos/ep19/ground/credits.json"))


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def GP(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5)):
    return {"image": f"assets/photos/ep19/ground/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": GC[name]["credit"]}


def BGP(name, mode="side", focus=(0.5, 0.5)):
    return {"bg": f"assets/photos/ep19/ground/{name}.jpg", "bg_mode": mode, "bg_focus": list(focus), "footer": GC[name]["credit"]}


def BGS(clip, frame, mode="side", footer=ZC):
    """Card background: a still from one of this episode's clips (demo/ep19/<clip>/fNNNN.png, logged same_as the clip)."""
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
    N("n00", [V(C755, 0.0, None)], chapter="Cold open: Starr County's new highway", credit=ZC),
    N("n01", [lst("BUILT, BIDDING OR STUDY?", ["Under construction: Phase 1 ($62M)",
                                              "Waiting on a contract: Phase 2",
                                              "Bids tentatively Feb 2028: Phase 3",
                                              "A study: extension to Edinburg"], accent="teal",
              **BGP("g_rgc_courthouse", "full", focus=(0.5, 0.45)))], credit=ALL),
    section("PART 1", "A BYPASS FOR U.S. 83", "Part 1: What's being built"),
    N("n02", [GP("g_rgc_courthouse", zoom=(1.0, 1.14), pan=(0.4, 0.5, 0.6, 0.48))], credit=S_TX),
    N("n03", [V(LOC, 0.0, None)], credit=LC),
    N("n04", [V(C3167, 0.0, None)], credit=S_TX),
    N("n05", [stat("Phase 1 progress, per TxDOT (July 1, 2026)", "38%", ["complete", "Los Olmos Bridge: ~0.7 mile long",
                                                                          "Four lanes, divided"], accent="orange",
                   **BGS("closeup_fm3167", 60, footer="FM 3167 at U.S. 83 · " + ZC))], credit="Source: KRGV (Jul 1, 2026), TxDOT"),
    section("PART 2", "WHAT'S STILL AHEAD", "Part 2: Phases 2 and 3", **BGP("g_roma_plaza", "full")),
    N("n06", [tl("STATE LOOP 195: THE SCHEDULE", [["Dec 2025", "Phase 1 kicked off ($62M)"], ["Late 2026", "Phase 2: bids expected"],
                                                   ["Feb 2028", "Phase 3: bids (tentative)"]], accent="teal",
                 **BGS("locator", 300, "full", footer=LC))], credit=S_TX),
    N("n07", [V(CROMA, 0.0, None)], credit=S_TX),
    section("PART 3", "A ROAD TO EDINBURG?", "Part 3: The Edinburg extension study"),
    N("n08", [lst("LOOP 195 EXTENSION: WHERE IT STANDS", ["TxDOT feasibility study: Rio Grande City to Edinburg",
                                                         "Public meetings: Dec 16-18, 2025",
                                                         "Not a funded route",
                                                         "Findings: none published that we found"], accent="blue",
              **BGP("g_roma_a", focus=(0.5, 0.5)))], credit=S_ST),
    section("PART 4", "WATER: A NEW RIVER INTAKE", "Part 4: Union Water Supply's new intake", accent="teal"),
    N("n09", [V(C1430, 0.0, None)], credit=S_WA),
    N("n10", [bars("USDA MONEY FOR UNION WATER SUPPLY", [["Emergency grant: new river intake", 0.781, "$781K"],
                                                          ["Loan: plant and lines", 8.541, "$8.5M"],
                                                          ["Grant: plant and lines", 20.404, "$20.4M"]],
                   accent="teal", note="USDA Rural Development, Oct 29, 2026 · construction schedule: not found",
                   **BGS("closeup_fm1430", 60, footer="FM 1430 at U.S. 83 · " + ZC))], credit=S_WA),
    section("PART 5", "STARR COUNTY BY THE NUMBERS", "Part 5: Starr County by the numbers", **BGP("g_roma_a", "full")),
    N("n11", [stat("Starr County (Census estimate, 2025)", "~66,300", ["residents, roughly flat since 2020 (65,920)",
                                                                     "Median household income: $37,639",
                                                                     "Below the poverty line: 35.4%"], accent="blue",
                   **BGP("g_roma_plaza", focus=(0.5, 0.5)))], credit=S_CE),
    section("PART 6", "WHAT IT MEANS FOR YOU", "Part 6: What it means for residents, builders and lenders"),
    N("n12", [lst("IF YOU LIVE ALONG U.S. 83", ["Construction around FM 755 and FM 3167",
                                                "Goal: fewer cars at the signals in town",
                                                "Full route needs 2 more phases"], **BGS("closeup_rgc_fm755", 60, footer=ZC))], credit=S_TX),
    N("n13", [lst("IF YOU BUILD OR INVEST", ["Land near a new four-lane road",
                                             "Check TxDOT's schematic for access points",
                                             "Only Phase 1 is under construction"], accent="blue",
              **BGS("closeup_roma_lomablanca", 60, footer="U.S. 83 at Loma Blanca Rd (Roma area) · " + ZC))], credit=S_TX),
    N("n14", [lst("IF YOU LEND OR INSURE", ["Phase 2: waiting on a contract",
                                            "Phase 3: bids penciled in for 2028",
                                            "Edinburg extension: a study"], accent="teal")], credit=S_TX),
    N("n15", [stat("Union Water Supply customers", "$781K", ["announced for a new river intake",
                                                              "Construction schedule: not found yet"], accent="teal")], credit=S_WA),
    N("n16", [lst("OUR WATCH LIST", ["Phase 2 contract award",
                                     "Phase 1 finish date",
                                     "Edinburg study findings",
                                     "Union's construction schedule"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep19/episode19.mp4",
       "audio_dir": "episodes/2026-12-starr-loop195/audio",
       "narration_json": "episodes/2026-12-starr-loop195/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 0, "offset": 25},
           {"track": "assets/music/Inspired.mp3", "chapter": 1, "offset": 40},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 2, "offset": 10},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 20},
           {"track": "assets/music/Dreamer.mp3", "chapter": 4, "offset": 60},
           {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 5, "offset": 70},
           {"track": "assets/music/Crusade_Heavy_Industry.mp3", "chapter": 6, "offset": 35}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
