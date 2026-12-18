"""Builds timeline.json for Episode 26 (Care and college closer to home; education & health beat). Chunked (owner Dec 10).
VISUAL RULE: 3 street-level close-ups (Edinburg dusk, Donna day, Pharr mono), no wide shot, 1 Commons photo (BSW Buda, not the
Valley site), each clip at most twice, nothing reused. Pins only on TIGER intersections (verified Dec 17); pins are not DHR, the
clinic or any campus. Run: python3 episodes/2026-12-care-close-to-home/make_timeline.py"""
import json, os

E = "demo/ep26"
P = [0.15, 0.3]
CED, CDN, CPH = (f"{E}/v_closeup_{n}.mp4" for n in ("edinburg_jackson", "donna_salinas", "pharr_cage"))
PH = "assets/photos/ep26/ground/g_bsw_buda.jpg"
PHC = "Baylor Scott & White Medical Center, Buda, Texas (not the Valley site) · Photo: Larry D. Moore, CC BY 4.0"
ZC = "Imagery: USGS The National Map · Streets: U.S. Census TIGER/Line (pins mark intersections, not buildings)"
S_BSW = "Source: RGV Business Journal (Dec 12, 2026)"
S_DHR = "Source: RGV Business Journal (Dec 13, 2026), citing DHR Health"
S_CLN = "Source: KRGV (Dec 12, 2026)"
S_PSJA = "Source: Texas Border Business (Dec 7, 2026), PSJA ISD figures; 2025 TAPR"
ALL = "Sources: RGV Business Journal; KRGV; Texas Border Business"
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
    N("c00", [V(CED, 0.0, None)], chapter="Cold open: care and college closer to home", credit=ZC),
    N("c01", [lst("CARE AND COLLEGE CLOSE TO HOME", ["A specialty hospital plan",
                                                     "Valley's first epilepsy implant (DHR says)",
                                                     "Free clinic for uninsured women",
                                                     "College degrees in high school"], accent="blue")], credit=ALL),
    section("PART 1", "A SPECIALTY HOSPITAL PLAN", "Part 1: UTRGV and Baylor Scott & White's hospital plan", accent="blue"),
    N("h1", [I(PH)], credit=PHC),
    N("h2", [stat("UT System regents approved the partnership", "Dec 11", ["academic campus: specialty hospital",
                  "+ medical office building"], accent="blue")], credit=S_BSW),
    N("h3", [lst("NOT ANNOUNCED YET", ["Site", "Cost", "Number of beds", "Opening date"], accent="orange")], credit=S_BSW),
    section("PART 2", "EPILEPSY CARE IN EDINBURG", "Part 2: The Valley's first epilepsy brain implant, DHR says", accent="teal"),
    N("e1", [V(CED, 5.0, None)], credit=ZC),
    N("e2", [stat("Deep brain stimulation for epilepsy", "1st in Valley", ["DHR Health's claim; patients went to",
                  "Houston or San Antonio before"], accent="teal")], credit=S_DHR),
    N("e3", [lst("NOT STATED", ["How many patients", "Cost", "Ask your neurologist and insurer"], accent="orange")], credit=S_DHR),
    section("PART 3", "A FREE CLINIC FOR WOMEN", "Part 3: A free mobile clinic for uninsured women", accent="orange"),
    N("f1", [V(CDN, 0.0, None)], credit=ZC),
    N("f2", [stat("Next Healthy Mujeres stop, Donna", "Jan 13", ["Valverde Flea Market, 935 W. Business 83",
                  "about 15 patients a stop"], accent="orange")], credit=S_CLN),
    N("f3", [stat("Healthy Mujeres booking (walk-ins welcome)", "833-887-4863", ["UT Health RGV mobile clinic"], accent="teal")], credit=S_CLN),
    section("PART 4", "COLLEGE DEGREES IN HIGH SCHOOL", "Part 4: Pharr high schoolers earning college degrees", accent="blue"),
    N("k1", [V(CPH, 0.0, None)], credit=ZC),
    N("k2", [bars("2025 GRADUATES WITH AN ASSOCIATE DEGREE", [["PSJA ISD", 18, "18%"], ["Region", 7, "7%"], ["Texas", 3, "3%"]],
                  accent="blue", note="State accountability data cited by PSJA ISD")], credit=S_PSJA),
    N("k3", [stat("PSJA's tuition-savings claim since 2013", "$96M+", ["district figure; method not published"], accent="orange")], credit=S_PSJA),
    section("PART 5", "WHAT IT MEANS FOR YOU", "Part 5: What it means for patients, parents and investors", accent="orange"),
    N("m1", [V(CPH, 8.0, None)], credit=ZC),
    N("m2", [lst("IF YOU'RE A PATIENT", ["Care may be closer to home", "Check insurance coverage first"], accent="teal")], credit=ALL),
    N("m3", [lst("IF YOU'RE A PARENT", ["Early college can cut tuition", "Ask your district how to sign up"], accent="blue")], credit=S_PSJA),
    N("m4", [I(PH)], credit=PHC),
    N("w1", [lst("OUR WATCH LIST", ["Hospital site", "Jan 13 clinic in Donna", "Spring early college numbers"], accent="orange")],
      pad=[0.3, 1.5], credit=ALL),
]
for b in B:
    if b.get("narr"): b.setdefault("credit_y", 1000)

tl_ = {"fps": 60, "trim_narration": True, "lively": True, "source_tags": True, "out": "demo/ep26/episode26.mp4",
       "audio_dir": "episodes/2026-12-care-close-to-home/audio",
       "narration_json": "episodes/2026-12-care-close-to-home/narration.json",
       "music": {"level_lufs": -27, "segments": [
           {"track": "assets/music/Inspired.mp3", "chapter": 0, "offset": 60},
           {"track": "assets/music/Rising_Tide.mp3", "chapter": 1, "offset": 90},
           {"track": "assets/music/Unanswered_Questions.mp3", "chapter": 2, "offset": 45},
           {"track": "assets/music/Dreamer.mp3", "chapter": 3, "offset": 60},
           {"track": "assets/music/Deliberate_Thought.mp3", "chapter": 4, "offset": 20},
           {"track": "assets/music/I_Can_Feel_it_Coming.mp3", "chapter": 5, "offset": 30}]},
       "blocks": B}
json.dump(tl_, open(os.path.join(os.path.dirname(__file__), "timeline.json"), "w"), indent=1, ensure_ascii=False)
print(len(B), "blocks")
