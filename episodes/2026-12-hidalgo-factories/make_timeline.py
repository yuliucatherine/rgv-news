"""Builds timeline.json for Episode 18 (Hidalgo County's December building news: Mission, Pharr, Weslaco, Edinburg).
Neutral: plans called plans; figures attributed. No project sites pinned (no confirmed coordinates); close-ups land on
Census TIGER intersections and the road to the Pharr International Bridge, labeled as such.
VISUAL RULE (owner Dec 10): 4 close street-level zooms (pipeline/closeup_zoom.py, each a different grade), ONE wide shot
(locator_pins county map), ground photos from Commons, no asset from another episode, each clip used at most twice
(stills count against their clip via publish/visual_ledger.json "same_as").
Run: python3 episodes/2026-12-hidalgo-factories/make_timeline.py"""
import json, os

E = "demo/ep18"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
CM, CP, CW, CE = (f"{E}/v_closeup_{n}.mp4" for n in ("mission", "pharr_bridge", "weslaco", "edinburg"))
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line"
LC = "Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"
S_MI = "Sources: RGV Business Journal (Dec 6, 2026, state filing); KRGV (Jul 2026)"
S_PH = "Source: RGV Business Journal (Dec 8, 2026)"
S_WE = "Source: RGV Business Journal (Dec 4, 2026), Texas Water Development Board"
S_ED = "Sources: RGV Business Journal (Dec 2, 2026); IRS Opportunity Zones FAQ"
ALL = "Sources: RGV Business Journal (Dec 2-8, 2026); KRGV; IRS"
GC = json.load(open("assets/photos/ep18/ground/credits.json"))


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def GP(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5)):
    return {"image": f"assets/photos/ep18/ground/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": GC[name]["credit"]}


def BGP(name, mode="side", focus=(0.5, 0.5)):
    return {"bg": f"assets/photos/ep18/ground/{name}.jpg", "bg_mode": mode, "bg_focus": list(focus), "footer": GC[name]["credit"]}


def BGS(clip, frame, mode="side", footer=ZC):
    """Card background: a still from one of this episode's clips (demo/ep18/<clip>/fNNNN.png, logged same_as the clip)."""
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
def K(words, at=0.4, step=0.4, hold=2.8, size=120):
    return {"words": words, "at": at, "step": step, "hold": hold, "size": size, "box": "0x091020@0.55"}
def section(tag, title, chapter, accent="orange", **bg):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C(dict({"type": "section", "tag": tag, "title": title, "accent": accent}, **bg))],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    N("n00", [V(LOC, 0.0, None)], chapter="Cold open: four December projects", credit=LC),
    N("n01", [lst("APPROVED, FILED OR PLANNED?", ["Approved: $33M state loan for Weslaco's sewer plant",
                                                  "Approved: 17 Edinburg opportunity zones",
                                                  "Filed: Mission plant's $9.7M first project",
                                                  "Planned: $106M Pharr plant"], accent="teal",
              **BGS("locator", 260, "full", footer=LC))], credit=ALL,
      kinetic=None),
    section("PART 1", "MISSION: AN ALUMINUM PLANT", "Part 1: Mission's aluminum plant", **BGP("g_mission", "full")),
    N("n02", [V(CM, 0.0, None)], credit=S_MI),
    N("n03", [bars("MISSION PLANT (ZERLUMA)", [["First project, state filing", 9.7, "$9.7M"], ["Planned investment", 50, "$50M"]],
                   note="~98,000 sq ft industrial shell building, Expressway Business Park", **BGP("g_mission", focus=(0.5, 0.55)))], credit=S_MI),
    N("n04", [tl("STATE FILING: CONSTRUCTION", [["Jan 10, 2027", "scheduled start"], ["Sept 1, 2027", "scheduled finish"]], w=0.5,
                 **BGS("closeup_mission", 205, "full")),
              stat("Projected at the July groundbreaking", "~70", ["permanent jobs", "plus 250-300 construction jobs over 2-3 years"],
                   accent="teal", w=0.5)], credit=S_MI),
    section("PART 2", "PHARR: A $106M PLAN", "Part 2: Pharr's planned plant"),
    N("n05", [V(CP, 0.0, None)], credit=S_PH),
    N("n06", [stat("Marmon Foodservice Technologies (Berkshire Hathaway)", "$106M",
                   ["Planned plant near the Pharr bridge, west of U.S. 281",
                    "Already: McAllen warehouse, 200+ employees in Reynosa"], accent="orange",
                   **BGS("closeup_pharr_downtown", 200, footer="Downtown Pharr (plant site not shown) · " + ZC))], credit=S_PH),
    N("n07", [lst("PHARR PLANT: WHAT WE KNOW", ["Plan reported Dec 8, 2026",
                                                "No construction start found",
                                                "No opening date found",
                                                "Site not shown on our maps"], accent="blue", **BGS("closeup_pharr_downtown", 60, "full", footer="Downtown Pharr · " + ZC))], credit=S_PH),
    section("PART 3", "WESLACO: $33M FOR SEWERS", "Part 3: Weslaco's wastewater plant", **BGP("g_weslaco_station", "full")),
    N("n08", [V(CW, 0.0, None)], credit=S_WE),
    N("n09", [bars("WESLACO'S $33M FROM THE STATE", [["30-year loan at 1.4%-2.8%", 23, "$23M"], ["Principal forgiveness", 10, "$10M"]],
                   accent="teal", note="Clean Water State Revolving Fund · approved Dec 3, 2026")], credit=S_WE),
    N("n10", [GP("g_weslaco_library", 0.4, zoom=(1.0, 1.1), pan=(0.45, 0.5, 0.55, 0.5)),
              stat("Weslaco", "~43,000", ["residents", "12,520 wastewater connections", "Construction timeline: not yet reported"],
                   accent="blue", w=0.6, **BGP("g_weslaco_station"))], credit=S_WE),
    section("PART 4", "EDINBURG: 17 TAX ZONES", "Part 4: Edinburg's opportunity zones"),
    N("n11", [V(CE, 0.0, None)], credit=S_ED),
    N("n12", [tl("OPPORTUNITY ZONES", [["Jan 1, 2027", "17 Edinburg tracts take effect"], ["10+ years", "hold for the biggest tax break"],
                                       ["Dec 31, 2036", "designations end"]], accent="teal")], credit=S_ED),
    section("PART 5", "WHAT IT MEANS FOR YOU", "Part 5: What it means for workers, builders and investors", **BGP("g_weslaco_library", "full")),
    N("n13", [lst("IF YOU'RE LOOKING FOR WORK", ["Mission plant: construction set for Jan 2027",
                                                 "~70 permanent jobs projected",
                                                 "250-300 construction jobs over 2-3 years"], **BGS("closeup_weslaco", 200, footer=ZC))], credit=S_MI),
    N("n14", [lst("IF YOU BUILD OR INVEST NEAR PHARR", ["Marmon's plant is a plan",
                                                         "Watch: city and county approvals",
                                                         "Watch: a state construction filing"], accent="blue",
              **BGS("closeup_pharr_bridge", 200, footer=ZC))], credit=S_PH),
    N("n15", [lst("IF YOU BUILD IN WESLACO", ["Plant capacity matters for new connections",
                                              "Money approved Dec 3",
                                              "Watch: the construction schedule"], accent="teal",
              **BGS("closeup_edinburg", 200, footer=ZC))], credit=S_WE),
    N("n16", [lst("OUR WATCH LIST", ["Mission: construction start (Jan 10)",
                                     "Pharr: approvals and filings",
                                     "Weslaco: construction schedule",
                                     "Edinburg: zones open Jan 1"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)
        if b.get("kinetic") is None: b.pop("kinetic", None)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep18/episode18.mp4",
       "audio_dir": "episodes/2026-12-hidalgo-factories/audio",
       "narration_json": "episodes/2026-12-hidalgo-factories/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 0, "offset": 10},
           {"track": "assets/music/Crusade_Heavy_Industry.mp3", "chapter": 1, "offset": 20},
           {"track": "assets/music/Inspired.mp3", "chapter": 2, "offset": 90},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 3, "offset": 60},
           {"track": "assets/music/Dreamer.mp3", "chapter": 4, "offset": 25},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 5, "offset": 45}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
