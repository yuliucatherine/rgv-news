"""Builds timeline.json for Episode 10 (SpaceX's Starbase data center: what's done, what's undecided, Dec 9 vote).
Neutral (owner rule Nov 29): decided / built / spent / voted, company figures attributed. The site is shown as the AREA
between Boca Chica Blvd and the Port of Brownsville (no parcel pin: the exact parcel isn't published), never the
launch site. Imagery predates construction and says so. New Blender angle: midday, flying north from the airport side.
Run: python3 episodes/2026-12-starbase-datacenter/make_timeline.py"""
import json, os

E = "demo/ep10"
P = [0.15, 0.3]
HL, FLY = f"{E}/headlines.mp4", f"{E}/v_site_area_s.mp4"
USGS = "Imagery: USGS The National Map"
AREA = "Area between Boca Chica Blvd and the Port of Brownsville (approx.) · imagery predates construction · " + USGS
SITE = "Sources: Texas Tribune (Nov 10, 2026); MyRGV (Nov 11, 2026); Starbase public notice"
LAND = "Sources: Texas Tribune (Aug 31, 2026); KRGV; Water Tech Online"
PWR = "Sources: MyRGV (Nov 18, 2026); TCEQ via Politico / VoltGrid News (Nov 2026); Bloomberg (Nov 30, 2026)"
JOBS = "Sources: Cameron County application via MyRGV / Yahoo; KRGV; Fox 4 (Nov 2026)"
TAX = "Sources: MyRGV (Nov 17, 2026); Newsweek; VoltGrid News (Nov 2026)"
GOV = "Sources: ABC13; KSAT / Texas Tribune; U.S. News (Nov 4, 2026)"


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def IMG(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5), place=None, credit=None):
    d = next(f"assets/photos/{e}/aerial" for e in ("ep10", "ep9", "ep6", "ep5", "ep4") if os.path.exists(f"assets/photos/{e}/aerial/{name}.jpg"))
    return {"image": f"{d}/{name}.jpg", "weight": w, "zoom": list(zoom), "pan": list(pan),
            "credit": credit or (f"{place} · {USGS}" if place else USGS)}


def C(card, w=1.0): return {"card": card, "weight": w}
def stat(label, big, lines, accent="orange", w=1.0): return C({"type": "stat", "label": label, "big": big, "lines": lines, "accent": accent}, w)
def lst(title, items, accent="orange", w=1.0): return C({"type": "list", "title": title, "items": items, "accent": accent}, w)
def N(nid, visuals, **kw): return dict(narr=nid, visuals=visuals, pad=kw.pop("pad", P), **kw)
def K(words, at=0.4, step=0.4, hold=2.8, size=120):
    return {"words": words, "at": at, "step": step, "hold": hold, "size": size, "box": "0x091020@0.55"}


def section(tag, title, chapter, accent="orange"):
    return {"label": tag.lower(), "dur": 1.5, "visuals": [C({"type": "section", "tag": tag, "title": title, "accent": accent})],
            "chapter": chapter, "pad": [0.5, 0.8]}


B = [
    # ---------------- cold open
    N("n00", [V(FLY, 0, 14.0, w=0.65),
              stat("SpaceX · Starbase city limits", "$24B", ["computing complex + gas-fired power plant",
                                                              "~444 acres near the Port of Brownsville",
                                                              "not at the launch site"], w=0.35)],
      chapter="Cold open: what's done, what's undecided", credit=SITE),
    N("n01", [lst("WHERE IT STANDS", ["Done: land deal, water money, turbine air permit",
                                      "Not yet: fuel-cell permit, tax breaks, state's next move, operations",
                                      "Dec 9: Starbase public hearing on a tax break"], accent="teal")],
      credit=SITE),
    N("n02", [IMG("a_port_wide", zoom=(1.0, 1.12), place="Port of Brownsville")]),
    {"label": "on the record", "dur": 6.0, "visuals": [V(HL, 0, 6.0)], "pad": [0, 0]},
    # ---------------- part 1: the land
    section("PART 1", "THE LAND", "Part 1: The land"),
    N("n03", [IMG("a_brownsville_n", 0.5, zoom=(1.0, 1.12), place="Brownsville"),
              stat("Disannexed by Brownsville, late Aug 2026", "444 ACRES", ["removed from city limits and ETJ",
                                                                            "annexed by Starbase in September"], w=0.5)],
      credit=LAND),
    N("n04", [stat("SpaceX water funding (MOU)", "UP TO $220M", ["$40M into escrow",
                                                                 "then 6 quarterly payments of $30M"])], credit=LAND),
    N("n05", [stat("Two Brownsville water projects", "8 + 10 MGD", ["wastewater reclamation: ~8 million gallons/day",
                                                                     "Southmost Regional Water Authority plant: ~10 MGD",
                                                                     "SpaceX rep: payments don't buy water"], accent="teal", w=0.55),
              IMG("a_sh4_west", 0.45, zoom=(1.0, 1.1), place="West end of SH 4 (Boca Chica Blvd), toward Brownsville")],
      credit=LAND),
    # ---------------- part 2: what's planned
    section("PART 2", "WHAT'S PLANNED", "Part 2: What's planned"),
    N("n06", [IMG("a_dc_area", 0.55, zoom=(1.0, 1.15), credit=AREA),
              stat("Tax application", "$24B", ["super-compute facility + gas-fired power plant",
                                               "taxable value ~$13.8B"], w=0.45)], credit=SITE),
    N("n07", [stat("Gas turbines (designed off-grid)", "~750 MW", ["35 gas turbines",
                                                                     "TCEQ air permit issued Nov 16, 2026",
                                                                     "after the state's grid-review hold"], accent="teal", w=0.4),
              V(FLY, 14.0, 10.0, w=0.25),
              stat("Second application: pending", "~4.3 GW", ["Bloom Energy fuel cells (TCEQ filing, Nov 13)",
                                                               "reported by Bloomberg, Nov 30",
                                                               "no comment from SpaceX or Bloom at the time"], accent="blue", w=0.35)],
      credit=PWR),
    N("n08", [stat("Construction (SpaceX says)", "3,000+", ["construction jobs supported so far",
                                                            "not running yet: computing halls, power plant"])], credit=JOBS),
    N("n09", [stat("Jobs ahead", "~5,500", ["peak construction workers (application)",
                                            "500+ permanent jobs expected (SpaceX)"], w=0.55),
              IMG("a_dc_area", 0.45, zoom=(1.15, 1.0), pan=(0.35, 0.4, 0.6, 0.55), credit=AREA)], credit=JOBS),
    # ---------------- part 3: the taxes
    section("PART 3", "THE TAXES", "Part 3: The tax decisions"),
    N("n10", [lst("CAMERON COUNTY", ["Request: 10-year, 100% property tax abatement",
                                     "Nov 17: 3-2 vote not to schedule a public hearing",
                                     "Ends the county application at this stage",
                                     "Doesn't stop the project"])], credit=TAX),
    N("n11", [lst("CITY OF STARBASE", ["A separate taxing unit",
                                       "Dec 9 public hearing: abatement + economic development agreement",
                                       "Notice doesn't give the size or length"], accent="teal")], credit=TAX),
    N("n12", [stat("Starbase city commission", "3 MEMBERS", ["Newsweek: two are SpaceX executives"], accent="blue")],
      credit="Source: Newsweek (Nov 2026)"),
    N("n13", [lst("STATE LEVEL", ["Gov.-elect Gina Hinojosa takes office in January",
                                  "Pledged a moratorium on new data center approvals",
                                  "One report: not for projects under construction",
                                  "Analysts question a governor's authority alone"], accent="blue")], credit=GOV),
    # ---------------- part 4: what it means
    section("PART 4", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 4: What it means for builders, buyers and lenders"),
    N("n14", [lst("IF YOU BUILD", ["Peak: ~5,500 construction workers (application)",
                                   "Site just east of Brownsville",
                                   "No construction schedule published",
                                   "Plan around confirmed phases"], w=0.55),
              IMG("a_sh4_west", 0.45, zoom=(1.12, 1.0), pan=(0.6, 0.5, 0.4, 0.5), place="West end of SH 4 (Boca Chica Blvd), toward Brownsville")],
      credit=JOBS),
    N("n15", [lst("IF YOU INVEST", ["Each taxing unit decides its own abatement",
                                    "A Starbase abatement covers Starbase city taxes",
                                    "Not the county's (the county declined)"], accent="teal", w=0.55),
              IMG("a_port_wide", 0.45, zoom=(1.12, 1.0), place="Port of Brownsville")], credit=TAX),
    N("n16", [lst("IF YOU LEND", ["Done: land deal, water money, turbine air permit",
                                  "Pending: fuel-cell permit, city tax break, state action, operations"], accent="blue")],
      credit=SITE),
    N("n17", [lst("OUR WATCH LIST", ["Dec 9: Starbase hearing",
                                     "State decision on the fuel-cell air permit",
                                     "January: new governor, state action on data centers",
                                     "First sign the plant or computing halls are running"])], credit=SITE),
    N("n18", [V(FLY, 4.0, 10.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl = {"fps": 60, "trim_narration": True, "out": "demo/ep10/episode10.mp4", "audio_dir": "episodes/2026-12-starbase-datacenter/audio",
      "narration_json": "episodes/2026-12-starbase-datacenter/narration.json",
      "music": {"level_lufs": -27, "segments": [
          {"track": "assets/music/Inspired.mp3", "chapter": 0, "offset": 10},
          {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 1, "offset": 60},
          {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 2, "offset": 70},
          {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 45},
          {"track": "assets/music/Rising_Tide.mp3", "chapter": 4, "offset": 60}]},
      "blocks": B}
json.dump(tl, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
