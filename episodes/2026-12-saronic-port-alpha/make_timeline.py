"""Builds timeline.json for Episode 11 (Saronic Port Alpha). Based on the Episode 10 builder.
Original note: Episode 10 (SpaceX's Starbase data center: what's done, what's undecided, Dec 9 vote).
Neutral (owner rule Nov 29): decided / built / spent / voted, company figures attributed. The site is shown as the AREA
between Boca Chica Blvd and the Port of Brownsville (no parcel pin: the exact parcel isn't published), never the
launch site. Imagery predates construction and says so. New Blender angle: midday, flying north from the airport side.
Run: python3 episodes/2026-12-starbase-datacenter/make_timeline.py"""
import json, os

E = "demo/ep11"
P = [0.15, 0.3]
HL, FLY = f"{E}/headlines.mp4", f"{E}/v_port_east_s.mp4"
USGS = "Imagery: USGS The National Map"
AREA = "Area between Boca Chica Blvd and the Port of Brownsville (approx.) · imagery predates construction · " + USGS
SITE = "Sources: Texas Tribune (Nov 10, 2026); MyRGV (Nov 11, 2026); Starbase public notice"
LAND = "Sources: Texas Tribune (Aug 31, 2026); KRGV; Water Tech Online"
PWR = "Sources: MyRGV (Nov 18, 2026); TCEQ via Politico / VoltGrid News (Nov 2026)"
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



SAR = "Sources: USNI News (Jul 16, 2026); Office of the Governor; Defense News (Jul 17, 2026)"
GB = "Sources: JE Dunn / Alberici (Oct 6, 2026); Port of Brownsville; BTX Today"
HIRE = "Sources: RGV Business Journal (Sep 22, 2026); BTX Today; City of Brownsville"
INC = "Sources: Office of the Governor (Jul 16, 2026); ValleyCentral; RGV Business Journal; Texas Tribune via Defense News"
PORT = "Port of Brownsville"
B = [
    N("n00", [V(FLY, 0, 14.0, w=0.65),
              stat("Saronic · Port Alpha", "UP TO 10,000", ["direct jobs over the next decade (company estimate)",
                                                           "$3B+ planned investment", "Port of Brownsville"], w=0.35)],
      chapter="Cold open: what's real so far", credit=SAR),
    N("n01", [lst("WHAT TO KNOW", ["Jobs come in phases", "Hiring has just begun",
                                   "Part of the incentives depends on local hiring"], accent="teal")],
      kinetic=K(["WHAT'S", "REAL", "SO FAR"], at=8.0, step=0.4, size=120), credit=HIRE),
    {"label": "on the record", "dur": 6.0, "visuals": [V(HL, 0, 6.0)], "pad": [0, 0]},
    section("PART 1", "WHAT'S BEING BUILT", "Part 1: What's being built"),
    N("n02", [IMG("a_port_wide", 0.5, zoom=(1.0, 1.12), place=PORT),
              stat("Announced Jul 16, 2026", "835 ACRES", ["at the Port of Brownsville", "room to grow to nearly 4,400 acres"], w=0.5)],
      credit=SAR),
    N("n03", [stat("Governor's office", "$3.25B", ["capital investment", "vessels up to 850 feet"], accent="teal", w=0.5),
              IMG("a_port_docks", 0.5, zoom=(1.12, 1.0), place=PORT + " docks")], credit=SAR),
    N("n04", [V(FLY, 14.0, 10.0, w=0.5),
              lst("TIMELINE", ["Sep 30, 2026: ceremonial groundbreaking", "JE Dunn-Alberici JV: first phases",
                               "Operations: as soon as 2028 (company)"], w=0.5)], credit=GB),
    section("PART 2", "THE JOBS", "Part 2: The jobs"),
    N("n05", [stat("Company estimate · a ceiling", "UP TO 10,000", ["direct jobs over about a decade",
                                                                   "welding, machining, fabrication",
                                                                   "robotics, software, naval architecture"])], credit=SAR),
    N("n06", [stat("Hiring so far (Sept 2026)", "15 OPENINGS", ["in Brownsville, mostly engineering",
                                                               "mayor: initial hiring ~250 positions"], accent="teal", w=0.55),
              IMG("a_brownsville_n", 0.45, zoom=(1.0, 1.12), place="Brownsville")], credit=HIRE),
    N("n07", [stat("Greater Brownsville EDC", "$10M", ["workforce training for the shipyard jobs"], accent="blue")], credit=HIRE),
    section("PART 3", "THE INCENTIVES", "Part 3: The incentives"),
    N("n08", [lst("INCENTIVES", ["State: $80M Texas Enterprise Fund grant (performance-based)",
                                 "Cameron County, June 2026: 95% abatement",
                                 "~$211M, phases starting 2029",
                                 "County vote delayed more than once"])], credit=INC),
    N("n09", [stat("Texas Tribune (via Defense News)", "35% LOCAL", ["of the yard's jobs for local residents",
                                                                    "tax break shrinks if targets are missed"], accent="teal")],
      credit=INC),
    section("PART 4", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 4: What it means for builders, buyers and lenders"),
    N("n10", [lst("IF YOU BUILD", ["Plan in phases", "Operations: as soon as 2028", "Jobs estimate runs over a decade",
                                   "Housing demand tracks actual hiring"], w=0.55),
              IMG("a_brownsville_n", 0.45, zoom=(1.12, 1.0), pan=(0.6, 0.5, 0.4, 0.5), place="Brownsville")], credit=HIRE),
    N("n11", [lst("IF YOU INVEST", ["Shipyard land is leased from the port", "Opportunity is around it: housing, retail, services",
                                    "City: preparing for more demand"], accent="teal", w=0.55),
              IMG("a_port_wide", 0.45, zoom=(1.12, 1.0), place=PORT)], credit="Sources: Baker Botts; Cameron County; KRGV (Sep 30, 2026)"),
    N("n12", [lst("IF YOU LEND", ["Done: site, incentives, groundbreaking", "Ahead: hiring ramp, start of operations"], accent="blue")],
      credit=GB),
    N("n13", [lst("OUR WATCH LIST", ["Saronic hiring in Brownsville", "First operations: as soon as 2028",
                                     "Local hiring targets"])], credit=HIRE),
    N("n14", [V(FLY, 6.0, 10.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl = {"fps": 60, "trim_narration": True, "out": "demo/ep11/episode11.mp4", "audio_dir": "episodes/2026-12-saronic-port-alpha/audio",
      "narration_json": "episodes/2026-12-saronic-port-alpha/narration.json",
      "music": {"level_lufs": -27, "segments": [
          {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 0, "offset": 15},
          {"track": "assets/music/Inspired.mp3", "chapter": 1, "offset": 40},
          {"track": "assets/music/Rising_Tide.mp3", "chapter": 2, "offset": 20},
          {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 3, "offset": 90},
          {"track": "assets/music/Crusade_Heavy_Industry.mp3", "chapter": 4, "offset": 60}]},
      "blocks": B}
json.dump(tl, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
