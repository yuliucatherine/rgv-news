"""Builds timeline.json for Episode 12 (South Padre Island: what's growing, what's still on paper).
Neutral (owner rule Nov 29): voted / filed / spent; officials' and companies' statements attributed. No parcel pins:
the rezoned tract, the desal site and the causeway landing are not pinned (exact locations not shown).
New Blender angle: morning, from the Gulf side, dollying north along the beach.
Run: python3 episodes/2026-12-spi-coast/make_timeline.py"""
import json, os

E = "demo/ep12"
P = [0.15, 0.3]
HL, FLY = f"{E}/headlines.mp4", f"{E}/v_spi_gulf_s.mp4"
USGS = "Imagery: USGS The National Map"
MONEY = "Sources: RGV Business Journal (Nov 6, 2026), Texas Comptroller data"
STR = "Sources: KRGV; Port Isabel-South Padre Press (Feb 2026); City of South Padre Island"
HOT = "Source: City of South Padre Island, Hotel Occupancy Tax"
MAYOR = "Sources: MyRGV; Port Isabel-South Padre Press (Nov 5, 2026)"
CONV = "Sources: MyRGV (Jun 20, 2025); KRGV; Port Isabel-South Padre Press (Apr 23, 2026)"
CSWY = "Sources: TxDOT (Nov 2025); Port Isabel-South Padre Press (Jul 9, 2026); MyRGV"
DESAL = "Sources: RGV Business Journal (Jun 24, 2026); MyRGV (Aug 11, 2026)"
ZONE = "Sources: RGV Business Journal (Aug 11, 2026); Cameron County Commissioners Court"
TWIA = "Source: Texas Windstorm Insurance Association (2026)"
GLO = "Source: Texas General Land Office (FY2026 project listing)"


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def IMG(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5), place=None, credit=None):
    d = next(f"assets/photos/{e}/aerial" for e in ("ep12", "ep10", "ep9", "ep6", "ep5", "ep4") if os.path.exists(f"assets/photos/{e}/aerial/{name}.jpg"))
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
    N("n00", [V(FLY, 0, 13.0, w=0.65),
              stat("South Padre Island lodging receipts, Jan-Sep 2026", "$191M", ["up nearly 22% from a year earlier",
                                                                                  "Texas Comptroller data"], w=0.35)],
      chapter="Cold open: what's growing, what's on paper", credit=MONEY),
    N("n01", [lst("WHERE IT STANDS", ["Growing: room receipts",
                                      "Tighter: short-term rental rules",
                                      "New mayor elected Nov 3",
                                      "Still on paper: causeway, desal plant, convention center expansion"], accent="teal")],
      credit=MONEY),
    N("n02", [IMG("a_spi_town", zoom=(1.0, 1.12), place="South Padre Island")]),
    {"label": "on the record", "dur": 6.0, "visuals": [V(HL, 0, 6.0)], "pad": [0, 0]},
    # ---------------- part 1: the money
    section("PART 1", "THE MONEY", "Part 1: The money"),
    N("n03", [stat("Valley lodging receipts, Jan-Sep", "$347M", ["up from about $307M a year earlier",
                                                                  "South Padre Island: about $191M, more than half"], w=0.55),
              IMG("a_spi_town", 0.45, zoom=(1.15, 1.0), pan=(0.6, 0.4, 0.45, 0.6), place="South Padre Island")], credit=MONEY),
    N("n04", [stat("Hotel tax on stays under 30 days", "17%", ["city 8.5% + city venue 2%",
                                                               "county venue 0.5% + state 6%",
                                                               "rentals often chosen over hotels (RGVBJ)"], accent="teal", w=0.55),
              IMG("a_spi_mid", 0.45, zoom=(1.0, 1.12), place="South Padre Island")], credit=HOT),
    N("n05", [lst("RENTAL RULES (FEB 2026)", ["3 convictions in a year: license could be suspended (KRGV)",
                                             "City council has the final say",
                                             "Critics: owners held responsible for guests"])], credit=STR),
    # ---------------- part 2: the new mayor
    section("PART 2", "THE NEW MAYOR", "Part 2: The new mayor"),
    N("n06", [stat("Elected Nov 3, 2026 (unofficial)", "~2/3", ["Barry Patel, mayor 2013-2016",
                                                               "over incumbent Patrick McNulty",
                                                               "priorities: spending, oversight, infrastructure"], accent="blue", w=0.55),
              IMG("a_spi_town", 0.45, zoom=(1.12, 1.0), pan=(0.4, 0.6, 0.5, 0.5), place="South Padre Island")], credit=MAYOR),
    # ---------------- part 3: still on paper
    section("PART 3", "STILL ON PAPER", "Part 3: Still on paper"),
    N("n07", [lst("CONVENTION CENTER", ["County owns the land (1992 lease)",
                                        "June 2025: county denied the request (bird habitat)",
                                        "Revised design builds up: up to ~$98M",
                                        "April 2026: council voted 4-2 to keep exploring"], w=0.55),
              IMG("a_spi_mid", 0.45, zoom=(1.12, 1.0), pan=(0.4, 0.5, 0.45, 0.5), place="South Padre Island")], credit=CONV),
    N("n08", [IMG("a_causeway", 0.45, zoom=(1.0, 1.12), place="Queen Isabella Causeway, Port Isabel to South Padre Island"),
              stat("Second causeway (future SH 104)", "~$750M", ["TxDOT draft 10-year plan (earlier: up to $1B)",
                                                                 "hearing on environmental study: late 2026 or 2027",
                                                                 "construction not expected before 2029"], accent="teal", w=0.55)],
      credit=CSWY),
    N("n09", [stat("RGV Desal (proposed)", "50 MGD", ["about $1B, privately funded",
                                                       "expandable to 100 MGD",
                                                       "summer 2026: still preparing state permits"], accent="blue", w=0.5),
              V(FLY, 13.0, 11.0, w=0.5)], credit=DESAL),
    N("n10", [IMG("a_spi_north_end", 0.5, zoom=(1.0, 1.12), credit="North end of South Padre Island · rezoned tract not shown · " + USGS),
              stat("Rezoned by Cameron County", "~78 ACRES", ["single-family to resort use",
                                                              "north of Beach Access No. 6",
                                                              "owner weighing hotel or townhomes"], w=0.5)], credit=ZONE),
    # ---------------- part 4: insurance and the beach
    section("PART 4", "INSURANCE AND THE BEACH", "Part 4: Insurance and the beach"),
    N("n11", [stat("TWIA windstorm rates", "0%", ["no increase for 2026 policies",
                                                 "board directed a 0% filing for 2027",
                                                 "renewals from Sep 1: dwelling coverage up ~3%"], accent="teal")], credit=TWIA),
    N("n12", [IMG("a_spi_town", 0.55, zoom=(1.12, 1.0), pan=(0.75, 0.5, 0.75, 0.3), place="South Padre Island"),
              stat("GLO beach nourishment, FY2026", "~9,000 FT", ["of island shoreline",
                                                                  "erosion and dune scarping"], w=0.45)], credit=GLO),
    # ---------------- part 5: what it means
    section("PART 5", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 5: What it means for builders, buyers and lenders"),
    N("n13", [lst("IF YOU BUILD", ["Near-term: rentals, hotels, repairs",
                                   "Causeway: environmental study",
                                   "Desal plant: permits not yet filed (summer reports)"], w=0.55),
              IMG("a_spi_mid", 0.45, zoom=(1.0, 1.1), pan=(0.5, 0.7, 0.5, 0.4), place="South Padre Island")], credit=CSWY),
    N("n14", [lst("IF YOU INVEST", ["Room receipts up nearly 22% (Jan-Sep)",
                                    "Repeat convictions: possible license suspension",
                                    "17% hotel tax on stays under 30 days",
                                    "Check a street's zoning before you buy"], accent="teal")], credit=STR),
    N("n15", [lst("IF YOU LEND", ["TWIA rates flat; coverage amounts up on renewals",
                                  "Look at the full insurance cost",
                                  "Causeway and desal: possibilities, not certainties"], accent="blue")], credit=TWIA),
    N("n16", [lst("OUR WATCH LIST", ["The new mayor's first budget moves",
                                     "TxDOT's causeway hearing",
                                     "RGV Desal's permit filings",
                                     "The convention center's next step"])], credit=MAYOR),
    N("n17", [V(FLY, 3.0, 10.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl = {"fps": 60, "trim_narration": True, "out": "demo/ep12/episode12.mp4", "audio_dir": "episodes/2026-12-spi-coast/audio",
      "narration_json": "episodes/2026-12-spi-coast/narration.json",
      "music": {"level_lufs": -27, "segments": [
          {"track": "assets/music/Dreamer.mp3", "chapter": 0, "offset": 10},
          {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 1, "offset": 60},
          {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 2, "offset": 70},
          {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 45},
          {"track": "assets/music/Rising_Tide.mp3", "chapter": 4, "offset": 60}]},
      "blocks": B}
json.dump(tl, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
