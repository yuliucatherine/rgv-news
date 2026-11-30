"""Builds timeline.json for Episode 13 (Valley trucking under pressure: filings, diesel, driver rules, what still grows).
Neutral: filings, prices and rules as reported; company statements attributed; company locations not pinned.
New Blender angle: morning, from Pharr heading south toward the Pharr International Bridge.
Run: python3 episodes/2026-12-valley-trucking/make_timeline.py"""
import json, os

E = "demo/ep13"
P = [0.15, 0.3]
HL, FLY = f"{E}/headlines.mp4", f"{E}/v_pharr_north_s.mp4"
USGS = "Imagery: USGS The National Map"
FIL = "Sources: RGV Business Journal (Nov 23, 2026); Trucking Dive (Sep 2026); FreightWaves (Sep 2026)"
XOCO = "Source: Trucking Dive (Sep 2026), Chapter 11 petition"
BK = "Source: RGV Business Journal (Mar 7, 2026)"
DSL = "Sources: Fox 4; Texas Tribune; KERA (Sep 2026); EIA (Nov 10, 2026)"
ELP = "Sources: Truck News (Feb 2026); Overdrive (2026); Texas DPS / Texas Tribune (Jun 1, 2026)"
CAB = "Sources: Transport Topics; Overdrive; FreightWaves (2026); RGV Business Journal (Jun 12, 2026)"
GROW = "Sources: RGV Business Journal (Oct 8 and Jun 12, 2026); Rio Grande Guardian; RGV Business Journal (Feb 26, 2026)"
LAW = "Source: U.S. Bankruptcy Code, 11 U.S.C. section 365"


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def IMG(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5), place=None, credit=None):
    d = next(f"assets/photos/{e}/aerial" for e in ("ep13", "ep12", "ep10", "ep9", "ep6", "ep5", "ep4") if os.path.exists(f"assets/photos/{e}/aerial/{name}.jpg"))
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
    N("n00", [V(FLY, 0, 12.0, w=0.6),
              stat("Trucking bankruptcy filings, recent months", "2 + 3", ["two Valley carriers (Chapter 11)",
                                                                         "three more in Laredo",
                                                                         "16+ nationwide, late Aug to Sep 21 (FreightWaves)"], w=0.4)],
      chapter="Cold open: what's squeezing Valley carriers", credit=FIL),
    N("n01", [lst("WHAT'S SQUEEZING CARRIERS", ["Record diesel prices",
                                                "Immigration policy changes affecting the workforce",
                                                "Slower economy, lower revenue",
                                                "Heavy debt on truck fleets"], accent="teal")],
      credit="Source: RGV Business Journal (Nov 23, 2026)"),
    N("n02", [IMG("a_pharr_bridge", zoom=(1.0, 1.12), place="Pharr International Bridge")]),
    {"label": "on the record", "dur": 6.0, "visuals": [V(HL, 0, 6.0)], "pad": [0, 0]},
    section("PART 1", "THE FILINGS", "Part 1: The filings"),
    N("n03", [stat("Xoco Transport (Hidalgo) · Chapter 11, Sep 16", "$15.4M → $11.3M", ["revenue, 2024 to 2025",
                                                                                      "assets ~$2.2M, liabilities ~$3.3M"], w=0.55),
              IMG("a_hidalgo", 0.45, zoom=(1.0, 1.12), credit="Hidalgo · company location not shown · " + USGS)], credit=XOCO),
    N("n04", [lst("CHAPTER 11 VS. CHAPTER 7", ["Chapter 11: reorganize, keep operating",
                                              "Xoco: still operating; 40+ tractors, 65 drivers",
                                              "American Petroleum Carriers (McAllen): Chapter 11",
                                              "Laredo: 2 of 3 filings were Chapter 7 liquidations"])], credit=FIL),
    N("n05", [stat("Valley business bankruptcies", "62 → 127", ["2024 to 2025: more than doubled"], accent="blue")], credit=BK),
    section("PART 2", "FUEL AND DRIVERS", "Part 2: Fuel and drivers"),
    N("n06", [stat("Texas diesel, September 2026", "RECORD ~$6", ["Sep 28: statewide disaster proclamation",
                                                                 "dyed diesel allowed on roads for 30 days",
                                                                 "national average ~$6.13 on Nov 10 (EIA)"], accent="orange")], credit=DSL),
    N("n07", [lst("DRIVER RULES", ["English proficiency: drivers can be placed out of service",
                                   "Border-zone exception narrowed in April 2026",
                                   "Texas CDL knowledge tests English-only since Jun 1"], accent="teal", w=0.6),
              IMG("a_pharr_industrial", 0.4, zoom=(1.0, 1.12), place="Pharr, north of the international bridge")], credit=ELP),
    N("n08", [lst("CABOTAGE ENFORCEMENT", ["B-1 visas cover international loads only",
                                           "Visas revoked for domestic hauls",
                                           "Reported counts: hundreds to thousands",
                                           "Uber Freight (June): drivers left the market"], accent="blue")], credit=CAB),
    N("n09", [V(FLY, 12.0, 10.5)]),
    section("PART 3", "WHAT'S STILL GROWING", "Part 3: What's still growing"),
    N("n10", [IMG("a_pharr_bridge", 0.45, zoom=(1.15, 1.0), pan=(0.55, 0.45, 0.5, 0.5), place="Pharr International Bridge"),
              stat("Pharr International Bridge", "4 → 8 LANES", ["doubled this fall",
                                                                "20-acre truck park expected early 2027"], accent="teal", w=0.55)], credit=GROW),
    N("n11", [lst("ALSO MOVING", ["Uber Freight: warehouses McAllen-Brownsville; may lease more",
                                  "Harlingen port director: 3 heavyweight corridors don't connect"], w=0.6),
              IMG("a_harlingen", 0.4, zoom=(1.0, 1.1), place="Harlingen")], credit=GROW),
    section("PART 4", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 4: What it means for builders, buyers and lenders"),
    N("n12", [lst("IF YOU BUILD", ["Done: bridge expansion",
                                   "Expected early 2027: truck park",
                                   "Watch who's adding trucks and yards"], w=0.55),
              IMG("a_pharr_n", 0.45, zoom=(1.0, 1.1), place="Pharr")], credit=GROW),
    N("n13", [lst("IF YOU OWN YARDS OR WAREHOUSES", ["Tenant fleet size and debt matter more",
                                                     "Chapter 11 tenants can keep operating",
                                                     "...and can reject leases (11 U.S.C. 365)"], accent="teal")], credit=LAW),
    N("n14", [lst("IF YOU LEND", ["Diesel exposure",
                                  "Driver turnover",
                                  "Share of the fleet that's financed"], accent="blue")], credit=FIL),
    N("n15", [lst("OUR WATCH LIST", ["Federal English proficiency rule: final or not",
                                     "Diesel through the winter",
                                     "Any new Valley filings",
                                     "Pharr truck park"])], credit=ELP),
    N("n16", [V(FLY, 2.0, 10.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl = {"fps": 60, "trim_narration": True, "out": "demo/ep13/episode13.mp4", "audio_dir": "episodes/2026-12-valley-trucking/audio",
      "narration_json": "episodes/2026-12-valley-trucking/narration.json",
      "music": {"level_lufs": -27, "segments": [
          {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 0, "offset": 20},
          {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 1, "offset": 60},
          {"track": "assets/music/Crusade_Heavy_Industry.mp3", "chapter": 2, "offset": 40},
          {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 45},
          {"track": "assets/music/Rising_Tide.mp3", "chapter": 4, "offset": 60}]},
      "blocks": B}
json.dump(tl, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
