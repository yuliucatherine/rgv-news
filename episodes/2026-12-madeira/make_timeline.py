"""Builds timeline.json for Episode 14 (Madeira master-planned community, Brownsville: what's built, what's planned, who pays).
Neutral: plans attributed to the developer; prices are listings. Madeira's exact boundaries are not confirmed, so no visual pins the site.
New Blender angle: dusk, north along I-69E from Brownsville toward Olmito (town labels only).
Run: python3 episodes/2026-12-madeira/make_timeline.py"""
import json, os

E = "demo/ep14"
P = [0.15, 0.3]
HL, FLY = f"{E}/headlines.mp4", f"{E}/v_nbrownsville_s.mp4"
USGS = "Imagery: USGS The National Map"
PLAN = "Sources: City of Brownsville; MyRGV / Brownsville Herald (Feb 28, 2025)"
DATES = "Sources: MyRGV (Feb 28, 2022; Feb 28, 2025); City of Brownsville; VirtualBX"
PRICE = "Sources: Villa Homes; Trulia / Zillow listings; eXp Realty listings (Aug 2026)"
TIRZ = "Sources: Cameron County; Virtual Builders Exchange; Texas Tax Code Ch. 311"
ARENA = "Sources: MyRGV (Nov 3, 2021; May 7, 2022; Apr 17 and May 5, 2025)"
EST = "Sources: Brownsville City Commission (Jul 7, 2026) via Govly; Citizen Portal; KRGV"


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
              stat("Madeira · master-planned community", "~1,300 ACRES", ["~3,000 home lots planned",
                                                                         "240 acres commercial / mixed-use",
                                                                         "between Brownsville and Harlingen"], w=0.4)],
      chapter="Cold open: what's built, what's planned, who pays", credit=PLAN),
    N("n01", [lst("WHERE IT STANDS", ["Selling now: phase 1 homes (builders)",
                                      "Years out: most of the plan",
                                      "Arena: turned down by voters 3 times"], accent="teal")], credit=PLAN),
    N("n02", [IMG("a_brownsville_n", zoom=(1.0, 1.12), place="Brownsville")]),
    {"label": "on the record", "dur": 6.0, "visuals": [V(HL, 0, 6.0)], "pad": [0, 0]},
    section("PART 1", "WHAT'S THERE", "Part 1: What's there"),
    N("n03", [lst("TIMELINE", ["Dec 2020: tax zone (TIRZ) created",
                               "Feb 2022: ceremonial groundbreaking",
                               "Apr 2025: city marks the opening",
                               "Phase 1: south end of the site"])], credit=DATES),
    N("n04", [stat("Villa Homes at Madeira", "FROM $350s", ["lots 8,000-16,000 sq ft",
                                                            "Acacia Place plans from ~$435K (listing)",
                                                            "lots listed ~$87K-$92K (Aug 2026)"], accent="teal", w=0.6),
              V(FLY, 12.0, 8.0, w=0.4)], credit=PRICE),
    N("n05", [lst("PLANNED AMENITIES", ["~13 miles of hike-and-bike trails",
                                        "Parks, pools, clubhouses, tennis",
                                        "Next to South Texas Academy for Medical Professions",
                                        "Los Fresnos ISD elementary planned nearby"], accent="teal")], credit=PLAN),
    section("PART 2", "WHO PAYS", "Part 2: Who pays"),
    N("n06", [lst("HOW A TIRZ WORKS", ["Base value: taxes flow as before",
                                       "New value: part of the tax growth goes to the zone",
                                       "The zone pays for roads, water, sewer"], accent="blue")], credit=TIRZ),
    N("n07", [stat("Madeira TIRZ No. 4", "~$90M", ["city infrastructure, repaid from 50% of future tax revenue (VirtualBX)",
                                                   "Cameron County: 60% of its operating tax on new value"], accent="blue")], credit=TIRZ),
    N("n08", [lst("WHAT IT DEPENDS ON", ["More homes and businesses: more to reimburse",
                                         "Slow growth: less to reimburse"], accent="blue")], credit=TIRZ),
    section("PART 3", "THE ARENA", "Part 3: The arena"),
    N("n09", [stat("Proposed Cameron County arena", "$125M-$150M", ["county study cost estimate",
                                                                    "funding: venue tax on hotel rooms and car rentals"])], credit=ARENA),
    N("n10", [lst("ARENA VOTES", ["Nov 2021: no, by 75 votes",
                                  "May 2022: no, by 209 votes",
                                  "May 2025: no, about 61% to 39%"])], credit=ARENA),
    N("n11", [stat("Developer's timeline", "~10 YEARS", ["to build out the site",
                                                         "commercial after enough homes"], accent="teal")],
      credit="Source: MyRGV / Brownsville Herald (Feb 28, 2025)"),
    N("n12", [stat("Estrella Reinvestment Zone No. 6 (July 2026)", "~1,000 ACRES", ["north of the toll road",
                                                                                     "anticipated taxable value $2B+"], accent="blue", w=0.55),
              IMG("a_brownsville_n", 0.45, zoom=(1.15, 1.0), pan=(0.6, 0.3, 0.5, 0.5), credit="Brownsville · Estrella site not shown · " + USGS)], credit=EST),
    section("PART 4", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 4: What it means for builders, buyers and lenders"),
    N("n13", [lst("IF YOU BUILD", ["Lots sold to builders phase by phase",
                                   "Commercial comes after homes (developer)",
                                   "Plan around the residential phases"])], credit=PLAN),
    N("n14", [lst("IF YOU BUY", ["Compare builders, lot sizes, price per sq ft",
                                 "Ask which taxes and fees apply",
                                 "A TIRZ redirects taxes; it isn't a new tax"], accent="teal")], credit=TIRZ),
    N("n15", [lst("IF YOU LEND", ["Payback depends on growth in the zone",
                                  "Developer's timeline: ~10 years",
                                  "Underwrite each phase on its own sales"], accent="blue")], credit=TIRZ),
    N("n16", [lst("OUR WATCH LIST", ["How fast phase 1 fills in",
                                     "When phases 2 and 3 start",
                                     "Whether commercial building begins",
                                     "Estrella's next steps"])], credit=PLAN),
    N("n17", [V(FLY, 2.0, 10.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl = {"fps": 60, "trim_narration": True, "lively": True, "out": "demo/ep14/episode14.mp4", "audio_dir": "episodes/2026-12-madeira/audio",
      "narration_json": "episodes/2026-12-madeira/narration.json",
      "music": {"level_lufs": -27, "segments": [
          {"track": "assets/music/Dreamer.mp3", "chapter": 0, "offset": 40},
          {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 1, "offset": 60},
          {"track": "assets/music/Inspired.mp3", "chapter": 2, "offset": 70},
          {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 45},
          {"track": "assets/music/Rising_Tide.mp3", "chapter": 4, "offset": 60}]},
      "blocks": B}
json.dump(tl, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
