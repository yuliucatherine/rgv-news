"""Writes Metricool payloads for the 6 Episode 21 Shorts (s184-s189, UTRGV now; chunked). Captions from claims.md (Ep21, Dec 12).
Usage: python3 publish/make_ep21_shorts.py <ep21_youtube_url> <slots.json> [r2_day]
slots.json: {"s184_record_36k": "2026-12-15T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-12"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Close-up maps over USGS imagery with Census street names (pins mark intersections, not buildings)."
NO_MAPS = {"s184_record_36k", "s188_screwworm"}   # Dec 15: photo-only Shorts
COUNTY_ONLY = {"s189_what_it_means"}   # Dec 17: photo + Hidalgo locator, no close-up
PHOTO = {"s184_record_36k": "Photo: Alex Garrido, CC BY 3.0, via Wikimedia Commons.",
         "s186_health_schools": "Photo: De88, CC BY-SA 4.0, via Wikimedia Commons.",
         "s188_screwworm": "Photos: USDA (public domain); Judy Gallagher, CC BY 2.0, via Wikimedia Commons (not from UTRGV's project).",
         "s189_what_it_means": "Photo: Alex Garrido, CC BY 3.0, via Wikimedia Commons."}
S = [
 ("s184_record_36k", "UTRGV counted 36,466 students on the first day this fall, its 7th record in a row",
  "UTRGV counted 36,466 students on the first day of the fall 2026 semester, its seventh consecutive first-day enrollment record, including 7,373 freshmen, which the university called its largest freshman class. The official census count comes later; we haven't found it published yet. In January, UTRGV reported 32,429 students for spring 2026.",
  "Sources: UTRGV (Jan 20 and Aug 26, 2026); The Monitor (Aug 28, 2026).", "Dreamer",
  ["UTRGV", "enrollment", "Edinburg", "Brownsville", "college", "Texas"], "#UTRGV #College #Edinburg #RioGrandeValley #Texas"),
 ("s185_dorm_550", "UTRGV's next Edinburg dorm adds 550 beds, with completion expected in early 2027",
  "In May 2024, the UT System regents approved about $135 million for a 550-bed residence hall and a 500-seat dining hall at N. Sugar Road and W. Van Week Street in Edinburg. Reports at the time said on-campus housing would rise from 810 to 1,360 beds; completion is expected in early 2027, with students moving in that fall.",
  "Sources: UT System regents (May 2024) via MyRGV, The Rider and ConnectCRE; City of Edinburg.", "Rising Tide",
  ["UTRGV", "student housing", "Edinburg", "dorm", "Hidalgo County", "Texas"], "#UTRGV #StudentHousing #Edinburg #RioGrandeValley #Texas"),
 ("s186_health_schools", "UTRGV opened Texas' first podiatric medical school. Next: optometry, planned for 2027",
  "KRGV reported 18 students were set to receive the UTRGV School of Podiatric Medicine's first doctor's degrees on May 2 in Brownsville; the school earned initial accreditation in December 2025. A UTRGV School of Optometry aims to seat its first class in fall 2027, pending accreditation, with roughly 20 to 40 students.",
  "Sources: KRGV (Apr 27, 2026); UTRGV (2025-2026).", "Deliberate Thought",
  ["UTRGV", "podiatry", "optometry", "medical school", "Brownsville", "Texas"], "#UTRGV #Health #MedicalSchool #RioGrandeValley #Texas"),
 ("s187_va_specialists", "Valley veterans could soon see UTRGV specialists inside the Harlingen VA",
  "Under an agreement reported Nov. 21, UT Health RGV gastroenterologists and orthopedists will begin seeing patients in VA facilities, including the surgery center in Harlingen. No start date was given. The VA's Texas Valley Coastal Bend system serves about 52,000 veterans, and the deal also opens training for UTRGV medical students and residents.",
  "Source: KRGV (Nov 21, 2026).", "Unanswered Questions",
  ["veterans", "VA", "Harlingen", "UTRGV", "health care", "Texas"], "#Veterans #Harlingen #UTRGV #RioGrandeValley #Texas"),
 ("s188_screwworm", "A $2.2M federal grant has UTRGV testing thermal cameras and drones to spot screwworm",
  "UTRGV was one of five Texas universities among 40 projects nationwide in a roughly $105 million USDA round for early detection of New World screwworm in livestock and wildlife, Texas Public Radio reported. The plan, a UTRGV researcher says: handheld thermal cameras first, then cameras mounted on drones.",
  "Sources: Texas Public Radio (Nov 5, 2026); USDA.", "Industrial Cinematic",
  ["screwworm", "USDA", "cattle", "UTRGV", "ranching", "Texas"], "#Screwworm #Cattle #UTRGV #RioGrandeValley #Texas"),
 ("s189_what_it_means", "36,466 UTRGV students, 550 new dorm beds: what it means for renters, families and investors",
  "Even with the new Edinburg hall (on-campus beds going from 810 to 1,360, per 2024 reports), most of UTRGV's 36,466 students will still live off campus or commute. New health programs could mean more Valley-trained specialists over time; the optometry school still needs accreditation. Investors: seven first-day records in a row, but watch dates, not announcements.",
  "Sources: UTRGV (Aug 26, 2026); UT System regents (May 2024) via MyRGV; KRGV (2026).", "Inspired",
  ["UTRGV", "rentals", "real estate", "Edinburg", "Rio Grande Valley", "Texas"], "#UTRGV #RealEstate #Rentals #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s184_record_36k": "Is UTRGV growing fast enough for the Valley? Tell us below.",
 "s185_dorm_550": "Students and parents: where should UTRGV students live? Tell us below.",
 "s186_health_schools": "Which health program should the Valley add next? Tell us below.",
 "s187_va_specialists": "Veterans: how long do you wait for a specialist? Tell us below.",
 "s188_screwworm": "Ranchers: are you watching for screwworm? Tell us below.",
 "s189_what_it_means": "Rent, own or invest near UTRGV? What are you seeing? Tell us below."
}   # owner Dec 8: caption question
out = []
for n, title, body, src, track, tags, hashtags in S:
    if n not in SLOTS: continue
    when = SLOTS[n]
    assert len(title) <= 100, title
    PH = PHOTO[n] + " " if n in PHOTO else ""
    text = f"{trust_line.TRUST_SHORT}\n\n{body}\n\nWatch the full breakdown on YouTube: {LINK}\n\n{src} {PH}{"" if n in NO_MAPS else ("County map from Census boundaries. " if n in COUNTY_ONLY else VIS + " ")}{MUS.format(track)} {TAIL}\n\n{hashtags}"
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
json.dump(out, open("publish/ep21_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep21_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep21_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep21_shorts.json deleted"); raise SystemExit(1)
