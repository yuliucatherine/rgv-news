"""Builds timeline.json for Episode 17 (Starbase approves SpaceX tax agreements, Dec 9, 2026).
Neutral: city figures attributed to the city/KRGV; critics attributed; mayor quoted; pending items called pending.
VISUAL RULE (owner Dec 10): 3 street-level close-ups (closeup_zoom: Boca Chica Blvd at the port road, SH 4 at Starbase,
downtown Brownsville), ONE wide (Cameron County locator, sand palette), 2021/2023 Commons photos of Starbase (year in the
credit). Nothing from Ep10 (demo/ep10, assets/photos/ep10). Project site and hearing site not pinned.
Run: python3 episodes/2026-12-starbase-hearing/make_timeline.py"""
import json, os

E = "demo/ep17"
P = [0.15, 0.3]
LOC = f"{E}/v_locator.mp4"
CPORT, CSH4, CBRO = (f"{E}/v_closeup_{n}.mp4" for n in ("bocachica_port", "starbase_sh4", "brownsville"))
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line"
LC = "Map: U.S. Census Bureau boundaries, TIGER/Line roads and water"
K = "Source: KRGV (Dec 9, 2026)"
S_CO = "Sources: KRGV (Dec 9, 2026); MyRGV (Nov 17, 2026)"
S_CR = "Sources: Newsweek (Nov 2026); Rio Grande Guardian (Nov 2026)"
S_PM = "Sources: MyRGV (Nov 18, 2026); Power Magazine; Bloomberg via DCD (Nov 30, 2026)"
S_GV = "Sources: ABC13; KSAT / Texas Tribune (Nov 4, 2026)"
S_PK = "Source: Texas Tribune via KBTX (Nov 13, 2026)"
S_JB = "Sources: KRGV (Dec 9, 2026); SpaceX's county tax application via MyRGV (Nov 2026)"
ALL = "Sources: KRGV; MyRGV; Newsweek; Texas Tribune; Power Magazine"
GC = json.load(open("assets/photos/ep17/ground/credits.json"))


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def BGP(name, mode="side", focus=(0.5, 0.5)):
    return {"bg": f"assets/photos/ep17/ground/{name}.jpg", "bg_mode": mode, "bg_focus": list(focus), "footer": GC[name]["credit"]}


def BGS(clip, frame, mode="side", footer=ZC):
    return {"bg": f"{E}/{clip}/f{frame:04d}.png", "bg_mode": mode, "footer": footer}


def C(card, w=1.0): return {"card": card, "weight": w}
def stat(label, big, lines, accent="orange", w=1.0, **bg): return C(dict({"type": "stat", "label": label, "big": big, "lines": lines, "accent": accent}, **bg), w)
def lst(title, items, accent="orange", w=1.0, **bg): return C(dict({"type": "list", "title": title, "items": items, "accent": accent}, **bg), w)
def bars(title, rows, accent="orange", note=None, w=1.0, **bg):
    c = {"type": "bars", "title": title, "rows": rows, "accent": accent}
    if note: c["note"] = note
    c.update(bg); return C(c, w)
def N(nid, visuals, **kw): return dict(narr=nid, visuals=visuals, pad=kw.pop("pad", P), **kw)
def section(tag, title, chapter, accent="orange", **bg):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C(dict({"type": "section", "tag": tag, "title": title, "accent": accent}, **bg))],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    N("n00", [V(LOC, 0.0, None)], chapter="Cold open: Starbase says yes, the county said no", credit=LC),
    N("n01", [lst("IN THIS EPISODE", ["Approved Dec 9: tax abatement + development agreement",
                                                                   "Not disclosed: vote count, abatement size",
                                                                   "Still pending: fuel cells, park land",
                                                                   "What it means for you"], accent="teal",
              **BGP("g_starbase_sign", "full"))], credit=S_CO),
    section("PART 1", "WHAT STARBASE APPROVED", "Part 1: What Starbase approved"),
    N("n02", [V(CPORT, 0.0, None)], credit=K),
    N("n03", [stat("SpaceX's commitments (tax abatement agreement)", "$5B+", ["Invest at least $5 billion",
                                                                             "100+ full-time jobs by Dec 31, 2030",
                                                                             "Hiring preference: Cameron County residents"],
                   **BGS("closeup_bocachica_port", 45, footer="Boca Chica Blvd area (project site not shown) · " + ZC))], credit=K),
    N("n04", [stat("26 fixed payments to the city", "$556M+", ["Through 2051",
                                                               "City: public safety, resident services, beach cleaning"],
                   accent="teal", **BGP("g_build_site"))], credit=K),
    N("n05", [lst("NOT IN KRGV'S REPORT", ["Vote count", "Abatement percentage", "Abatement length"], accent="blue")], credit=K),
    section("PART 2", "THE PROPERTY TAX PROMISE", "Part 2: The property tax promise"),
    N("n06", [lst("STARBASE CITY PROPERTY TAX", ["Intends to eliminate it in fiscal 2027",
                                                 "Non-binding resolution",
                                                 "County and school taxes: not affected"], **BGP("g_starbase_2021", "full"))], credit=K),
    N("n07", [lst("MAYOR BOBBY PEDEN (STATEMENT)", ["“a path to a city tax bill of zero for our residents”",
                                                    "“a generational investment, with guaranteed payments”"], accent="teal",
              **BGP("g_starbase_sign", focus=(0.5, 0.45)))], credit=K),
    section("PART 3", "THE OTHER SIDE", "Part 3: The other side", **BGS("closeup_brownsville", 45, "full")),
    N("n08", [V(CSH4, 0.0, None)], credit=S_CR),
    N("n09", [V(CBRO, 0.0, None)], credit=S_CO),
    section("PART 4", "STILL PENDING", "Part 4: Still pending"),
    N("n10", [lst("STATE AIR PERMITS", ["Turbines: permit issued Nov 16 (35 turbines, ~750 MW)",
                                        "Fuel cells: application filed Nov 13",
                                        "Fuel-cell decision: not confirmed"], accent="blue")], credit=S_PM),
    N("n11", [stat("Governor-elect Gina Hinojosa", "Jan 19", ["Takes office",
                                                              "Pledged pause on new data center approvals",
                                                              "Effect on this project: unclear"], accent="blue")], credit=S_GV),
    N("n12", [stat("Boca Chica State Park land (Texas Tribune, Nov 2026)", "~1,200 acres", ["SpaceX confirmed purchase talks",
                                                                                         "Would preserve about half; not the beach",
                                                                                         "No decision found"], accent="teal",
                   **BGP("g_starbase_2021"))], credit=S_PK),
    section("PART 5", "WHAT IT MEANS FOR YOU", "Part 5: What it means for residents, workers and investors", **BGP("g_build_site", "full")),
    N("n13", [lst("IF YOU LIVE IN STARBASE", ["City intends to drop its property tax (fiscal 2027)",
                                              "County and school taxes stay"], **BGS("closeup_starbase_sh4", 45, footer="State Highway 4 near Starbase · " + ZC))], credit=K),
    N("n14", [bars("JOBS: COMMITTED VS ESTIMATED", [["Committed jobs", 100, "100+"], ["Construction peak", 5500, "~5,500"]],
                   accent="teal", note="Jobs: committed by Dec 31, 2030 (KRGV) · Peak: SpaceX tax application")], credit=S_JB),
    N("n15", [lst("OPEN QUESTIONS", ["Fuel-cell permit", "State park land", "State policy after Jan 19"], accent="blue")], credit=ALL),
    N("n16", [lst("WE'LL KEEP TRACKING", ["Every source is in the description"], accent="orange")], pad=[0.3, 1.5], credit=ALL),
]

for b in B:
    if b.get("narr"): b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep17/episode17.mp4",
       "audio_dir": "episodes/2026-12-starbase-hearing/audio",
       "narration_json": "episodes/2026-12-starbase-hearing/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 0, "offset": 15},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 1, "offset": 40},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 2, "offset": 100},
           {"track": "assets/music/I_Can_Feel_it_Coming.mp3", "chapter": 3, "offset": 60},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 4, "offset": 110},
           {"track": "assets/music/Dreamer.mp3", "chapter": 5, "offset": 60}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
