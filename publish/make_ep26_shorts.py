"""Writes Metricool payloads for the 5 Episode 26 Shorts (s212-s216, care and college closer to home; chunked). Captions from claims.md (Ep26, Dec 17).
Usage: python3 publish/make_ep26_shorts.py <ep26_youtube_url> <slots.json> [r2_day]
slots.json: {"s212_specialty_hospital": "2026-12-20T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-17"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
MAPS = "Close-up maps over USGS imagery with Census street names (pins mark intersections, not buildings)."
PHOTO = "Photo: Baylor Scott & White Medical Center, Buda, Texas (not the Valley site), Larry D. Moore, CC BY 4.0, via Wikimedia Commons."
VIS = {"s212_specialty_hospital": PHOTO, "s213_epilepsy_first": MAPS, "s214_free_clinic": MAPS,
       "s215_early_college": MAPS, "s216_what_it_means": MAPS + " " + PHOTO}
S = [
 ("s212_specialty_hospital", "UTRGV and Baylor Scott & White plan a Valley specialty hospital. No site, cost or date yet",
  "On Dec. 11, the UT System regents approved a formal partnership between UTRGV and Baylor Scott & White Health to develop an academic health campus in the Valley with a specialty hospital and a medical office building. The partners haven't announced a site, cost, bed count or opening date; the plan is in its early stages and still needs other approvals.",
  "Source: RGV Business Journal (Dec 12, 2026).", "Rising Tide",
  ["UTRGV", "Baylor Scott & White", "hospital", "health care", "Rio Grande Valley", "Texas"], "#UTRGV #Health #Hospital #RioGrandeValley #Texas"),
 ("s213_epilepsy_first", "DHR Health says it did the Valley's first deep brain stimulation for epilepsy",
  "DHR Health in Edinburg says it performed the Rio Grande Valley's first deep brain stimulation procedure for drug-resistant epilepsy; before, patients traveled to Houston or San Antonio, its neurosurgeon said. DHR says it's an option for some adults whose seizures continue despite medication and who can't have surgery to remove the seizure area. It hasn't said how many patients it can treat or what it costs.",
  "Source: RGV Business Journal (Dec 13, 2026), citing DHR Health.", "Unanswered Questions",
  ["DHR Health", "epilepsy", "Edinburg", "health care", "Rio Grande Valley", "Texas"], "#Edinburg #Health #Epilepsy #RioGrandeValley #Texas"),
 ("s214_free_clinic", "Free breast exams and birth control for uninsured Valley women. Next stop: Donna, Jan. 13",
  "UT Health RGV's Healthy Mujeres mobile clinic offers free screenings, including breast exams and birth control, for qualifying uninsured women, and sees about 15 patients a stop. The next clinic is Jan. 13 at the Valverde Flea Market, 935 W. Business Hwy 83, in Donna. Appointments are encouraged and walk-ins are welcome: 833-887-4863 (as published by KRGV).",
  "Source: KRGV (Dec 12, 2026).", "Dreamer",
  ["free clinic", "women's health", "Donna", "UT Health RGV", "uninsured", "Texas"], "#Donna #Health #FreeClinic #RioGrandeValley #Texas"),
 ("s215_early_college", "227 Pharr high schoolers are up for college degrees and certificates this fall",
  "PSJA ISD says 227 of its high school students are candidates for associate degrees and certificates this fall, up from 174 a year earlier, including 124 associate degree candidates. State data the district cites show 18% of its 2025 graduates earned an associate degree, compared with 7% across the region and 3% statewide. The district says families have saved more than $96 million in tuition since 2013; it hasn't published how it calculated that.",
  "Source: Texas Border Business (Dec 7, 2026), PSJA ISD figures; 2025 TAPR.", "Deliberate Thought",
  ["PSJA ISD", "early college", "Pharr", "South Texas College", "education", "Texas"], "#Pharr #EarlyCollege #Schools #RioGrandeValley #Texas"),
 ("s216_what_it_means", "A hospital plan, a free clinic, college degrees in high school: what it means for Valley families",
  "Patients: more care may be closer to home, but check that your insurance covers a new procedure first. Parents: early college can cut tuition costs, so ask your district which programs your child can join and when to sign up. Investors and landlords: a new hospital campus could bring jobs and housing demand wherever it's built, but no site has been announced.",
  "Sources: RGV Business Journal; KRGV; Texas Border Business (Dec 2026).", "I Can Feel it Coming",
  ["health care", "education", "Rio Grande Valley", "real estate", "families", "Texas"], "#Health #Education #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s212_specialty_hospital": "What care do you or your family travel outside the Valley for? Tell us below.",
 "s213_epilepsy_first": "Have you had to travel to Houston or San Antonio for treatment? Tell us below.",
 "s214_free_clinic": "Know someone who could use this clinic? Share it with them.",
 "s215_early_college": "Would your kid do early college? Tell us below.",
 "s216_what_it_means": "What would you want built in the Valley next? Tell us below."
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
json.dump(out, open("publish/ep26_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep26_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep26_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep26_shorts.json deleted"); raise SystemExit(1)
