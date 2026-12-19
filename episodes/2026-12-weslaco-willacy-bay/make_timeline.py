"""Builds timeline.json for Episode 27 (Weslaco, Willacy and the Bay; under-covered places + env-econ chunk w3). Chunked.
VISUAL RULE: 3 street-level close-ups (Weslaco S Texas/18th mono, Lyford W Main/US 77 Bus dusk, Weslaco N Airport/E Pike day),
no wide shot, 1 Commons photo (Port Isabel Lighthouse; not the reef or gateway site), each clip at most twice, nothing reused.
Pins only on TIGER intersections (verified Dec 18); pins are not the plant, the Soluna site or the airport.
Run: python3 episodes/2026-12-weslaco-willacy-bay/make_timeline.py"""
import json, os

E = "demo/ep27"
P = [0.15, 0.3]
CW, CL, CA = (f"{E}/v_closeup_{n}.mp4" for n in ("weslaco_texas18", "lyford_main", "weslaco_airport"))
PH = "assets/photos/ep27/ground/g_pi_lighthouse.jpg"
PHC = "Port Isabel Lighthouse (not the reef site) · Photo: Billy D. Wagner, CC BY-SA 4.0"
PHC2 = "Port Isabel Lighthouse, on the way to the island (not the project site) · Photo: Billy D. Wagner, CC BY-SA 4.0"
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line (pins mark intersections, not buildings)"
S_WES = "Source: Texas Border Business (Dec 11, 2026); KRGV (Dec 18, 2026)"
S_AIR = "Source: Texas Border Business (Dec 11, 2026), citing the 2026 Texas Aviation Economic Impact Study"
S_SOL = "Source: KRGV (Dec 15, 2026)"
S_REEF = "Source: KRGV (Dec 15, 2026)"
S_SPI = "Source: KRGV (Dec 15, 2026)"
ALL = "Sources: Texas Border Business; KRGV"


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
    N("c00", [V(CW, 0.0, None)], chapter="Cold open: Weslaco, Willacy and the Bay", credit=ZC),
    N("c01", [lst("WESLACO, WILLACY AND THE BAY", ["Weslaco's $33M sewer plan", "An airport's estimated payroll",
                                                  "A second data center tax break?", "Reef balls near Port Isabel",
                                                  "South Padre's new entrance"], accent="blue")], credit=ALL),
    section("PART 1", "WHO PAYS FOR A SEWER PLANT", "Part 1: Weslaco's $33 million sewer plant plan", accent="teal"),
    N("w1", [V(CW, 6.0, None)], credit=ZC),
    N("w2", [bars("WHERE WESLACO'S $33M COMES FROM", [["State financing", 23, "$23M"], ["Forgiven", 10, "$10M"]],
                  accent="teal", note="Forgiven = principal the city does not repay (TWDB Clean Water State Revolving Fund)")], credit=S_WES),
    N("w3", [lst("WHY THE STATE SHARES THE COST", ["Clean water helps people downstream too", "Plant designed so treated water",
                                                   "could be reused for irrigation (state documents)"], accent="teal")], credit=S_WES),
    N("w4", [stat("Construction expected", "2028-2030", ["a yearlong study comes first", "no sewer rate change in either report"],
                  accent="orange")], credit=S_WES),
    section("PART 2", "AN AIRPORT'S PAYCHECKS", "Part 2: Mid Valley Airport's estimated impact", accent="blue"),
    N("a1", [V(CA, 0.0, None)], credit=ZC),
    N("a2", [stat("Estimated yearly economic activity", "$17M", ["about 100 jobs, $5.6M payroll (estimates)",
                  "TxDOT + Texas A&M Transportation Institute"], accent="blue")], credit=S_AIR),
    N("a3", [V(CA, 3.5, None)], credit=ZC),
    section("PART 3", "A SECOND TAX BREAK?", "Part 3: Willacy County and Soluna's data center near Lyford", accent="orange"),
    N("d1", [V(CL, 0.0, None)], credit=ZC),
    N("d2", [lst("SOLUNA NEAR LYFORD", ["Kati One (Bitcoin): 15-year abatement, approved", "Second site (A.I.): across the road",
                                       "Second abatement: application in progress"], accent="orange")], credit=S_SOL),
    N("d3", [stat("Permanent jobs Soluna expects", "about 40", ["first A.I. phase by mid-2028 (company)",
                  "closed-loop cooling reuses the same water"], accent="orange")], credit=S_SOL),
    section("PART 4", "REEF BALLS IN THE BAY", "Part 4: Reef balls in the Bahia Grande near Port Isabel", accent="teal"),
    N("r1", [I(PH)], credit=PHC),
    N("r2", [stat("Concrete reef balls, by helicopter", "740", ["about 70-80 a day", "goal: done before February nesting"],
                  accent="teal")], credit=S_REEF),
    N("r3", [lst("WHO PAYS", ["National Fish and Wildlife Foundation", "Support: U.S. Fish and Wildlife Service",
                              "Total cost: not given"], accent="orange")], credit=S_REEF),
    section("PART 5", "THE ISLAND'S NEW ENTRANCE", "Part 5: South Padre Island's $1.2 million entrance project", accent="blue"),
    N("g1", [I(PH)], credit=PHC2),
    N("g2", [stat("Entrance medians project", "$1.2M", ["native plants, lighting, walkable medians",
                  "about 3 months; paid by island-area property taxes"], accent="blue")], credit=S_SPI),
    section("PART 6", "WHAT IT MEANS FOR YOU", "Part 6: What it means for you", accent="orange"),
    N("m1", [V(CL, 7.0, None)], credit=ZC),
    N("m2", [lst("IF YOU LIVE IN WESLACO", ["Plant work is years away", "A yearlong study comes first"], accent="teal")], credit=S_WES),
    N("m3", [lst("WILLACY AND THE ISLAND", ["A 2nd tax break would go to commissioners",
                                                              "Entrance median work: about 3 months"], accent="blue")], credit=ALL),
    N("x1", [lst("OUR WATCH LIST", ["Weslaco's study", "Soluna's second abatement request", "Reef balls in before nesting"],
                 accent="orange")], pad=[0.3, 1.5], credit=ALL),
]
for b in B:
    if b.get("narr"): b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep27/episode27.mp4",
       "audio_dir": "episodes/2026-12-weslaco-willacy-bay/audio",
       "narration_json": "episodes/2026-12-weslaco-willacy-bay/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 0, "offset": 40},
           {"track": "assets/music/Dreamer.mp3", "chapter": 1, "offset": 20},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 2, "offset": 30},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 90},
           {"track": "assets/music/Inspired.mp3", "chapter": 4, "offset": 20},
           {"track": "assets/music/I_Can_Feel_it_Coming.mp3", "chapter": 5, "offset": 70},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 6, "offset": 100}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
