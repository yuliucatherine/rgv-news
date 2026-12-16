"""Writes Metricool payloads for the 6 Episode 23 Shorts (s195-s200, training the Valley's doctors; chunked). Captions from claims.md (Ep23, Dec 14).
Usage: python3 publish/make_ep23_shorts.py <ep23_youtube_url> <slots.json> [r2_day]
slots.json: {"s195_twelve_stay": "2026-12-17T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-14"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
MAPS = "Close-up maps over USGS imagery with Census street names (pins mark intersections, not buildings)."
VIS = {"s195_twelve_stay": "Photo: Elmopancakes, CC BY-SA 4.0, via Wikimedia Commons (UTRGV School of Medicine building, 2010).",
       "s196_class_of_56": MAPS, "s197_mcallen_center": MAPS, "s199_dhr_residents": MAPS,
       "s198_nurses_mcallen": "Photo: Anthony Acosta, CC BY-SA 4.0, via Wikimedia Commons (McAllen street, not a campus).",
       "s200_what_it_means": "Photo: Anthony Acosta, CC BY-SA 4.0, via Wikimedia Commons (McAllen street, not a campus). County map from Census boundaries and TIGER/Line data."}
S = [
 ("s195_twelve_stay", "53 UTRGV medical grads matched to residencies. 12 are staying in the Valley",
  "Of 53 UTRGV medical students who matched to residencies on Match Day in March, 31 are staying in Texas and 12 will keep training in the Rio Grande Valley, KRGV reported. Texas health officials report fewer health care providers per person in border counties than in the rest of the state.",
  "Sources: KRGV (Mar 2026); Texas DSHS (Jun 2025).", "Rising Tide",
  ["UTRGV", "medical school", "Match Day", "residency", "doctors", "Texas"], "#UTRGV #MedicalSchool #Doctors #RioGrandeValley #Texas"),
 ("s196_class_of_56", "UTRGV's medical school welcomed 56 new students. 35 grew up in the Valley",
  "UTRGV's School of Medicine welcomed 56 new students in July; 35 grew up in the Valley, KRGV reported. Earlier classes were about 55, and school leaders had said they hoped to grow toward 80 to 100 a year. Four years of medical school plus at least three of residency means this class finishes training around 2033 at the earliest.",
  "Sources: KRGV (Jul 2026); The Rider.", "Inspired",
  ["UTRGV", "medical school", "students", "doctors", "Harlingen", "Texas"], "#UTRGV #MedicalSchool #Students #RioGrandeValley #Texas"),
 ("s197_mcallen_center", "A new medical training and research center is going up in McAllen. What we know",
  "The University of Houston and DHR Health broke ground on April 23 on a medical research and education center on East Dove Avenue in McAllen, backed by a $15 million state appropriation. Plans describe a four-story building with classrooms, simulation space and research labs. We haven't found an opening date.",
  "Sources: University of Houston (Apr 23, 2026); DHR Health (Apr 27, 2026); KRGV.", "Dreamer",
  ["McAllen", "University of Houston", "DHR Health", "medical school", "research", "Texas"], "#McAllen #DHRHealth #MedicalSchool #RioGrandeValley #Texas"),
 ("s198_nurses_mcallen", "Texas A&M opened a new nursing building in McAllen. Its first group: 24 students",
  "Texas A&M opened its $49.9 million Nursing Education and Research Building at the Higher Education Center at McAllen in January, with a first cohort of 24 bachelor's nursing students. A third building there, for health education and research, has a $50 million budget in A&M's capital plan and is still in design, with no construction date released.",
  "Sources: Texas A&M (2024-2026); Texas A&M System capital plan.", "Deliberate Thought",
  ["Texas A&M", "nursing", "McAllen", "nursing school", "health care", "Texas"], "#Nursing #TexasAM #McAllen #RioGrandeValley #Texas"),
 ("s199_dhr_residents", "Where new doctors train in the Valley: residencies in Edinburg and Harlingen",
  "DHR Health in Edinburg graduated residents in June in emergency, family and internal medicine, general surgery and urology, and UTRGV runs residency programs in Harlingen. Residency is the hospital training new doctors finish before they practice on their own. DHR's orthopedic program listing pitches Edinburg's below-average cost of living.",
  "Sources: DHR Health (Jun 19, 2026); AMA FREIDA program listings.", "Unanswered Questions",
  ["DHR Health", "residency", "Edinburg", "Harlingen", "doctors", "Texas"], "#Edinburg #Harlingen #Doctors #RioGrandeValley #Texas"),
 ("s200_what_it_means", "New doctors, new buildings: what the Valley's medical pipeline means for you",
  "Patients and families: more training programs can mean more appointments over time, but doctors take years to train. Students and parents: 35 of 56 new UTRGV medical students are from the Valley. Investors and landlords: students, residents and new buildings near hospitals can add demand for rentals and offices, so watch opening dates, not groundbreakings.",
  "Sources: KRGV; University of Houston; DHR Health; Texas A&M.", "Industrial Cinematic",
  ["doctors", "health care", "real estate", "UTRGV", "Rio Grande Valley", "Texas"], "#Health #RealEstate #Doctors #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s195_twelve_stay": "Should more new doctors train and stay here? Tell us below.",
 "s196_class_of_56": "Know a Valley student headed into medicine? Tell us below.",
 "s197_mcallen_center": "What should McAllen's new medical center focus on? Tell us below.",
 "s198_nurses_mcallen": "Nurses: where did you train? Tell us below.",
 "s199_dhr_residents": "Have you been seen by a resident at a Valley clinic? Tell us below.",
 "s200_what_it_means": "How long do you wait to see a doctor in the Valley? Tell us below."
}   # owner Dec 8: caption question
out = []
for n, title, body, src, track, tags, hashtags in S:
    if n not in SLOTS: continue
    when = SLOTS[n]
    assert len(title) <= 100, title
    text = f"{trust_line.TRUST_SHORT}\n\n{body}\n\nWatch the full breakdown on YouTube: {LINK}\n\n{src} {VIS[n]} {MUS.format(track)} {TAIL}\n\n{hashtags}"
    base = {"autoPublish": True, "descendants": [], "draft": False, "firstCommentText": "", "hasNotReadNotes": False,
            "media": [f"{R2}/shorts/{DAY}/{n}.mp4"], "mediaAltText": [],
            "publicationDate": {"dateTime": when, "timezone": "America/Chicago"}, "shortener": False,
            "smartLinkData": {"ids": []}, "text": text}
    yt = dict(base, providers=[{"network": "youtube"}],
              youtubeData={"title": title, "type": "short", "privacy": "public", "tags": tags, "category": "NEWS_POLITICS",
                           "madeForKids": False, "isAiGeneratedContent": True})
    soc = dict(base, providers=[{"network": "facebook"}, {"network": "instagram"}, {"network": "tiktok"}],
               videoThumbnailUrl=f"{R2}/covers/{DAY}/{n}.jpg",
               facebookData={"type": "REEL", "title": title},
               instagramData={"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True},
               tiktokData={"privacyOption": "PUBLIC_TO_EVERYONE", "title": title, "isAigc": True})
    out.append({"name": n, "date": when + "-06:00", "youtube": yt, "social": soc})
out = post_rules.apply(out, globals().get("QUESTIONS"))   # owner Dec 8: hook first, TikTok AI toggle off, IG/TikTok slots, questions
json.dump(out, open("publish/ep23_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep23_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep23_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep23_shorts.json deleted"); raise SystemExit(1)
