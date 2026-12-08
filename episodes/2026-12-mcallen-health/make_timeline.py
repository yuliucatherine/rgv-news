"""Builds timeline.json for Episode 15 (McAllen's health care and education jobs engine: what's built, what's planned, what could slow it).
Neutral: proposals attributed; status said plainly. Project sites are not pinned (exact parcels not confirmed); photos are labeled by town only.
New Blender angle: morning, north over central McAllen (town labels only).
Run: python3 episodes/2026-12-mcallen-health/make_timeline.py"""
import json, os

E = "demo/ep15"
P = [0.15, 0.3]
HL, FLY = f"{E}/headlines.mp4", f"{E}/v_mcallen_north_s.mp4"
USGS = "Imagery: USGS The National Map"
JOBS = "Source: RGV Business Journal (Nov 20, 2026), Texas Workforce Commission data"
SECT = "Sources: RGV Business Journal (Nov 20 and Jul 7, 2026); BLS industry definitions"
NURSE = "Source: RGV Business Journal (Jul 7, 2026): state records; South Texas College"
AM = "Sources: Texas A&M University System (Nov 12, 2026); KRGV (Nov 13, 2026); RGV Business Journal (Oct 22, 2026)"
UH = "Sources: Rio Grande Guardian (Apr 24, 2026); KRGV (Apr 2026); TDLR filing; KURV"
ER = "Source: RGV Business Journal (May 23, 2026)"
TGMC = "Source: RGV Business Journal (Apr 24, 2026)"
MED = "Source: RGV Business Journal (Sep 1, 2026): state records"
CHIRP = "Sources: Texas Tribune (Aug 31, 2026); Fierce Healthcare; Houston Chronicle (Sep 2026)"
ISD = "Sources: Texas Tribune Schools Explorer; RGV Business Journal (Nov 20, 2026)"
ALL = "Sources: RGV Business Journal; KRGV; Rio Grande Guardian; Texas Tribune; Texas A&M University System"


def V(path, ss=0, ln=None, w=1.0):
    v = {"video": path, "ss": ss, "weight": w}
    if ln: v["len"] = ln
    return v


def IMG(name, w=1.0, zoom=(1.0, 1.12), pan=(0.5, 0.5, 0.5, 0.5), place=None, credit=None):
    d = next(f"assets/photos/{e}/aerial" for e in ("ep15", "ep14", "ep13", "ep12", "ep10", "ep9", "ep6", "ep5", "ep4") if os.path.exists(f"assets/photos/{e}/aerial/{name}.jpg"))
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
              stat("McAllen metro · October 2026", "98,600", ["private education & health services jobs",
                                                              "of 311,800 nonfarm jobs: nearly 1 in 3",
                                                              "added the most jobs over the year"], w=0.4)],
      chapter="Cold open: McAllen's health care and education jobs", credit=JOBS),
    N("n01", [lst("IN THE WORKS", ["Texas A&M: $50M health building (construction set for Dec)",
                                   "UH + DHR Health: research center (broke ground in April)",
                                   "Texas General: 300-bed hospital (proposed)"], accent="teal")], credit=ALL),
    N("n02", [IMG("a_mcallen_central", zoom=(1.0, 1.12), place="McAllen")],
      kinetic=K(["REAL", "OR ON PAPER?"], at=0.6, step=0.5, size=120)),
    {"label": "on the record", "dur": 6.0, "visuals": [V(HL, 0, 6.0)], "pad": [0, 0]},
    section("PART 1", "THE JOBS ENGINE", "Part 1: The jobs engine"),
    N("n03", [stat("McAllen-Edinburg-Mission · year through October", "+4,500 JOBS", ["+1.46%, to 311,800",
                                                                                  "education & health: +1.86%, to 98,600"])], credit=JOBS),
    N("n04", [lst("WHAT THE SECTOR COUNTS", ["Hospitals, clinics, home health care",
                                             "Private schools, including charter school staff",
                                             "Brownsville-Harlingen: ~46,800 jobs, under 1% growth"], accent="teal")], credit=SECT),
    N("n05", [stat("Licensed nurses, 4 Valley counties (2025)", "12,485 RNs", ["7,163 licensed vocational nurses",
                                                                             "STC: among regions most affected by the",
                                                                             "nursing shortage through 2036"], accent="blue")], credit=NURSE),
    section("PART 2", "WHAT'S BEING BUILT", "Part 2: What's being built"),
    N("n06", [stat("Texas A&M · McAllen campus", "$50M", ["health education & research building (approved Nov 12)",
                                                          "pharmacy labs, clinical skills training",
                                                          "construction set for Dec 2026; ~2 years"], accent="teal", w=0.55),
              IMG("a_mcallen_north", 0.45, zoom=(1.0, 1.15), pan=(0.45, 0.5, 0.55, 0.45), credit="North McAllen · building site not shown · " + USGS)], credit=AM),
    N("n07", [stat("Texas A&M McAllen campus", "650+ STUDENTS", ["up ~30% in the last year",
                                                                "per the campus executive director"], accent="teal")],
      credit="Source: KRGV (Nov 13, 2026)"),
    N("n08", [lst("UH + DHR HEALTH CENTER", ["Broke ground Apr 23, 2026, on DHR's McAllen campus",
                                             "Backed by $15M in state funding",
                                             "Research, medical training, patient clinics",
                                             "4 stories, ~64,000 sq ft; completion: 2027"], accent="blue")], credit=UH),
    N("n09", [stat("Mission Regional + Prime Healthcare", "$10.5M", ["24-hour emergency department, Palmview",
                                                                     "~13,800 sq ft",
                                                                     "construction to finish by summer 2027"], w=0.55),
              IMG("a_palmview", 0.45, zoom=(1.0, 1.15), credit="Palmview · site not shown · " + USGS)], credit=ER),
    N("n10", [V(FLY, 12.0, 12.0, w=0.45),
              stat("Texas General Medical Center (proposed)", "300 BEDS", ["52-acre lot in Tres Lagos, north McAllen",
                                                                           "~4,000 employees needed",
                                                                           "~$1B, target opening 2028 (RGVBJ)"], w=0.55)], credit=TGMC),
    N("n11", [lst("WHERE IT STANDS", ["Apr 2026: no active state license found",
                                      "Developers quiet for months",
                                      "No construction start found since"])], credit=TGMC),
    section("PART 3", "WHAT COULD SLOW IT", "Part 3: What could slow it"),
    N("n12", [stat("Hidalgo County Medicaid (Jan 2026)", "~212,000", ["enrolled; ~152,000 of them children",
                                                                      "uninsured: ~28% (Texas: ~19%)"], accent="blue")], credit=MED),
    N("n13", [stat("Texas hospital Medicaid payments (Sept 2026)", "~$12B", ["released after a federal hold (Gov. Abbott)",
                                                                                 "during the hold, hospitals said: ~$27M a day lost",
                                                                                 "dispute: how local hospital taxes are calculated"], accent="blue")], credit=CHIRP),
    N("n14", [stat("McAllen ISD", "~19,400", ["students, down ~20% since 2016",
                                              "the jobs count includes private & charter schools"], accent="teal")], credit=ISD),
    section("PART 4", "WHAT IT MEANS FOR BUILDERS, BUYERS AND LENDERS", "Part 4: What it means for builders, buyers and lenders"),
    N("n15", [lst("IF YOU BUILD", ["Plan around funded projects with start dates",
                                   "A&M building; Palmview ER (summer 2027)",
                                   "Hospital proposal: wait for license, financing, groundbreaking"])], credit=ALL),
    N("n16", [lst("IF YOU BUY", ["Health & education: most new jobs over the year",
                                 "Many health jobs depend on Medicaid",
                                 "Watch Medicaid funding decisions"], accent="teal")], credit=JOBS),
    N("n17", [lst("IF YOU LEND", ["Check the tenant's payer mix",
                                  "Medicaid-heavy clinic: different risk",
                                  "Don't count announced projects"], accent="blue")], credit=MED),
    N("n18", [lst("OUR WATCH LIST", ["A&M construction start",
                                     "UH + DHR timeline",
                                     "Texas General: license or groundbreaking",
                                     "Hospital Medicaid payments",
                                     "Next jobs report"])], credit=ALL),
    N("n19", [V(FLY, 6.0, 10.0)], pad=[0.3, 1.5]),
]

for b in B:
    if b.get("narr"):
        b.setdefault("credit_y", 1000)

tl = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep15/episode15.mp4", "audio_dir": "episodes/2026-12-mcallen-health/audio",
      "narration_json": "episodes/2026-12-mcallen-health/narration.json",
      "music": {"level_lufs": -27, "segments": [
          {"track": "assets/music/Inspired.mp3", "chapter": 0, "offset": 20},
          {"track": "assets/music/I_Can_Feel_it_Coming.mp3", "chapter": 1, "offset": 50},
          {"track": "assets/music/Industrial_Cinematic.mp3", "chapter": 2, "offset": 30},
          {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 3, "offset": 90},
          {"track": "assets/music/Dreamer.mp3", "chapter": 4, "offset": 80}]},
      "blocks": B}
json.dump(tl, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
