"""Builds timeline.json for Episode 9 (Brownsville's energy bets: Rio Grande LNG, Texas LNG, America First Refining).
Episodes 1-3 voice, real imagery first, a new Blender angle (dusk, westward along the Brownsville Ship Channel),
a new channel map, USGS aerials. Accuracy gate: every visual that names a place is in that place; pins are "(approx.)";
the LNG-site aerial is labeled as predating construction; Texas LNG gets no pin (site not confirmed).
Run: python3 episodes/2026-12-energy-bets/make_timeline.py"""
import json, os

E9 = "demo/ep9"
P = [0.15, 0.3]
HL, DUSK, MAP = f"{E9}/headlines.mp4", f"{E9}/v_channel_dusk_s.mp4", f"{E9}/map_channel.mp4"
DUSKNL = f"{E9}/v_channel_dusk_nolabels_s.mp4"   # no pins: for Texas LNG lines (its site is not confirmed)
USGS = "Imagery: USGS The National Map"
ND = "Source: NextDecade Q3 2026 business update (Oct 29, 2026)"
GF = "Sources: Glenfarne / Texas LNG releases (Jan-Jul 2026); P&GJ; Business Wire"
AFR = "Sources: Port of Brownsville; KBTX (Mar 11, 2026); Reuters via Energy Connects and BIC Magazine (Oct-Nov 2026)"
PHOTO_DIRS = {"r": "assets/photos/ep6"}
CRED = json.load(open("assets/photos/ep6/credits.json"))


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def IMG(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5), place=None):
    if name.startswith("a_"):
        d = next(f"assets/photos/{e}/aerial" for e in ("ep9", "ep6", "ep5", "ep4") if os.path.exists(f"assets/photos/{e}/aerial/{name}.jpg"))
        path, credit = f"{d}/{name}.jpg", (f"{place} · {USGS}" if place else USGS)
    else:
        c = CRED[name]; path = f"{PHOTO_DIRS[name[0]]}/{name}.jpg"
        credit = f"Photo: {c['artist']}, {c['license']}" + (f" · {place}" if place else "")
    return {"image": path, "weight": w, "zoom": list(zoom), "pan": list(pan), "credit": credit}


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
    N("n00", [V(DUSK, 0, 11.5, w=0.6),
              stat("Brownsville Ship Channel", "3 PROJECTS", ["Rio Grande LNG: first gas expected by end of 2026",
                                                              "Texas LNG: no final go-ahead yet",
                                                              "Refinery: still raising money"], w=0.4)],
      chapter="Cold open: three projects, three stages", credit=ND + "; MyRGV, Nov 20, 2026; Reuters via Energy Connects, Oct 2026"),
    N("n01", [IMG("a_port_wide", zoom=(1.0, 1.12), place="Port of Brownsville and the ship channel")],
      kinetic=K(["ONLY ONE", "IS FULLY", "FINANCED"], at=5.0, step=0.4, size=120)),
    N("n02", [IMG("a_brownsville_n", 0.5, zoom=(1.0, 1.12), place="Brownsville"),
              IMG("a_port_isabel", 0.5, zoom=(1.12, 1.0), place="Port Isabel")]),
    {"label": "on the record", "dur": 6.0, "visuals": [V(HL, 0, 6.0)], "pad": [0, 0]},
    {"label": "title", "dur": 2.5, "visuals": [C({"type": "title", "title": "BROWNSVILLE'S ENERGY BETS",
                                                "sub": "One plant being built. Two still waiting on money."})], "pad": [0.5, 0.8]},
    # ---------------- part 1
    section("PART 1", "THE ONE THAT'S BEING BUILT", "Part 1: Rio Grande LNG, the one that's being built"),
    N("n03", [V(MAP, 0, 15.0)], credit="Sources: NextDecade; Rigzone (Oct 17, 2025)"),
    N("n04", [stat("Rio Grande LNG · NextDecade", "79.7%", ["Trains 1 and 2 built, end of September 2026",
                                                            "first gas expected by end of 2026",
                                                            "first LNG expected Q2 2027"], "teal", w=0.5),
              IMG("a_rglng_site", 0.5, zoom=(1.0, 1.12), place="Rio Grande LNG site, north bank (imagery predates construction)")],
      credit=ND),
    N("n05", [stat("Trains 4 and 5 · financed", "~$6.7B EACH", ["final investment decisions Sep 9 and Oct 16, 2025",
                                                                "completion expected 2030 and 2031",
                                                                "Train 6: early federal review"], "teal", w=0.5),
              V(DUSK, 12.0, w=0.5)], credit="Sources: NextDecade (SEC filing); Rigzone; JPT"),
    N("n06", [stat("Rio Grande LNG jobs", "~700", ["permanent jobs once it runs",
                                                   "peak construction: 5,500 to 7,500 (company documents)"], w=0.5),
              IMG("a_port_wide", 0.5, zoom=(1.15, 1.0), pan=(0.6, 0.4, 0.5, 0.5), place="Port of Brownsville area")],
      credit="Source: NextDecade project page and one-pager (2026)"),
    N("n07", [lst("TAXES", ["Cameron County: property tax abatement approved",
                            "Point Isabel ISD: school tax break rejected (2016)"], w=0.55),
              IMG("a_port_isabel", 0.45, zoom=(1.0, 1.12), place="Port Isabel")],
      credit="Sources: Inside Climate News (Mar 3, 2026); Texas Public Radio (Jan 10, 2024)"),
    # ---------------- part 2
    section("PART 2", "READY, BUT WAITING", "Part 2: Texas LNG, ready but waiting", "blue"),
    N("n08", [V(DUSKNL, 3.0, 7.5)], credit="Texas LNG's exact site is not shown: location not confirmed"),
    N("n09", [lst("TEXAS LNG · GLENFARNE: WHAT IT HAS", ["Buyers for all its output (RWE 20-year deal, Jan 2026)",
                                                         "~$5.7B bank group lined up (Feb 2026)",
                                                         "$500M from HPS / BlackRock funds (Jul 2026)",
                                                         "Kiewit: early work only (Jul 2026)"], "blue", w=0.55),
              V(DUSKNL, 12.0, w=0.45)], credit=GF),
    N("n10", [stat("Texas LNG · final investment decision", "NOT YET", ["had targeted Q2 2026; none announced as of Nov 29",
                                                                        "Sept 28: asked the U.S. Energy Dept. for 5 more years to start exports",
                                                                        "company: production around 2030"], "blue", w=0.55),
              IMG("a_laguna", 0.45, zoom=(1.0, 1.12), place="Laguna Madre")],
      credit="Sources: Texas LNG update (Jul 2, 2026); Federal Register (Oct 20, 2026); MyRGV (Nov 20, 2026)"),
    N("n11", [lst("LOCAL DEALS", ["Cameron County abatement: approved 2024",
                                  "Point Isabel ISD: rejected $160M break (Mar 2026)",
                                  "~110 permanent jobs (state filing)"], "blue", w=0.5),
              IMG("a_port_isabel", 0.5, zoom=(1.15, 1.0), pan=(0.4, 0.6, 0.5, 0.5), place="Port Isabel")],
      credit="Sources: LNG Prime (Jun 2024); KRGV, Inside Climate News (Mar 2026); Texas Comptroller JETI J0023"),
    # ---------------- part 3
    section("PART 3", "THE REFINERY ON PAPER", "Part 3: The refinery on paper"),
    N("n12", [IMG("a_port_docks", 0.55, zoom=(1.0, 1.12), place="Port of Brownsville"),
              stat("America First Refining", "MARCH 2026", ["announced for the Port of Brownsville",
                                                            "billed as first new U.S. refinery in ~50 years"], w=0.45)],
      credit="Sources: KBTX (Mar 11, 2026); Port of Brownsville"),
    N("n13", [stat("The plan (company figures)", "160,000 BBL/DAY", ["Permian Basin shale oil · 240 acres leased from the port",
                                                                     "~$4B · ~500 permanent jobs",
                                                                     "operations targeted for 2029"], w=0.5),
              V(MAP, 2.5, 4.5, w=0.25),   # ends before the Rio Grande LNG pin appears (7.2 s)
              IMG("a_port_wide", 0.25, zoom=(1.0, 1.15), pan=(0.35, 0.55, 0.45, 0.5), place="Port of Brownsville area")], credit=AFR),
    N("n14", [lst("WHERE IT STANDS", ["Same owners as Element Fuels' earlier refinery plan",
                                      "April groundbreaking: not confirmed",
                                      "Financing: still being raised (Oct 2026)",
                                      "Permit: construction must start by Oct 19, 2027"], w=0.55),
              IMG("a_port_docks", 0.45, zoom=(1.15, 1.0), pan=(0.6, 0.5, 0.5, 0.5), place="Port of Brownsville")],
      credit="Sources: Inside Climate News (Mar 12, 2026); Reuters via Energy Connects (Oct 2026); TCEQ via news reports"),
    N("n15", [IMG("a_port_wide", zoom=(1.12, 1.0), pan=(0.4, 0.5, 0.5, 0.5), place="Port of Brownsville area")],
      kinetic=K(["A PROPOSAL,", "NOT A PLANT"], at=1.0, step=0.5, size=120), credit="Source: BIC Magazine (company statement)"),
    # ---------------- part 4
    section("PART 4", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 4: What it means for builders, buyers and lenders", "teal"),
    N("n16", [lst("IF YOU BUILD", ["Follow construction schedules, not announcements",
                                   "Rio Grande LNG: first train producing in 2027",
                                   "Trains 4 and 5: crews toward 2031"], "teal", w=0.5),
              V(DUSK, 1.0, w=0.5)]),
    N("n17", [lst("TEXAS LNG: AN OPTION", ["Final decision = another multi-year build",
                                           "No decision = nothing to underwrite"], "blue", w=0.55),
              IMG("a_laguna", 0.45, zoom=(1.15, 1.0), place="Laguna Madre")]),
    N("n18", [IMG("a_port_docks", zoom=(1.0, 1.1), pan=(0.4, 0.5, 0.5, 0.5), place="Port of Brownsville")],
      kinetic=K(["NO CLOSED", "FINANCING YET"], at=0.6, step=0.4, size=120)),
    N("n19", [lst("IF YOU LEND", ["Which project does the income depend on?",
                                  "Does that project have its financing?",
                                  "Crew rentals lose tenants as phases finish"], "teal", w=0.55),
              IMG("a_brownsville_n", 0.45, zoom=(1.15, 1.0), place="Brownsville")]),
    N("n20", [lst("LOCAL POLITICS", ["Port Isabel, South Padre Island, Laguna Madre Water District: resolutions against LNG since 2015",
                                     "Texas LNG: timeline stretched by litigation"], w=0.55),
              IMG("a_spi_north", 0.45, zoom=(1.0, 1.12), place="South Padre Island")],
      credit="Sources: Pulitzer Center / Texas Standard; MyRGV (Nov 20, 2026)"),
    N("n21", [lst("OUR WATCH LIST", ["Rio Grande LNG: first gas by end of 2026",
                                     "Texas LNG: final decision; Energy Dept. extension request",
                                     "Refinery: financing vs. Oct 2027 permit deadline"], "teal", w=0.55),
              V(DUSK, 16.0, w=0.45)]),
    N("n22", [V(DUSK, 13.0, 11.0)]),
    {"label": "end", "dur": 3, "visuals": [C({"type": "title", "title": "RGV NEWS",
                                              "sub": "Not financial advice · Sources in the description"})], "pad": [0.5, 0.8]},
]

for b in B:
    if b.get("credit") and any(any(k in v.get("video", "") for k in ("v_", "map_", "chart_", "doc_")) for v in b["visuals"]):
        b.setdefault("credit_y", 1000)

tl = {"fps": 60, "trim_narration": True, "out": "demo/ep9/episode9.mp4", "audio_dir": "episodes/2026-12-energy-bets/audio",
      "narration_json": "episodes/2026-12-energy-bets/narration.json",
      "music": {"level_lufs": -27, "segments": [
          {"track": "assets/music/Crusade_Heavy_Industry.mp3", "chapter": 0, "offset": 20},
          {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 1, "offset": 40},
          {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 2, "offset": 25},
          {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 20},
          {"track": "assets/music/Rising_Tide.mp3", "chapter": 4, "offset": 30}]},
      "blocks": B}
json.dump(tl, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
