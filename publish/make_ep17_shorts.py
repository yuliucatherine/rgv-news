"""Writes Metricool payloads for the 6 Episode 17 Shorts (s167-s172, Starbase approves SpaceX tax agreements). Captions from claims.md (Ep17, Dec 10).
Usage: python3 publish/make_ep17_shorts.py <ep17_youtube_url> <slots.json> [r2_day]
slots.json: {"s167_starbase_approved": "2026-12-11T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-10"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Photos: Wikimedia Commons (credited on screen). Close-up maps over USGS imagery with Census street names (project and hearing sites not pinned)."
VIS_BY = {"s171_jobs_100": "Close-up maps over USGS imagery with Census street names (project and hearing sites not pinned)."}   # Dec 14: s171 shows no photos
S = [
 ("s167_starbase_approved", "Starbase approved a tax deal for SpaceX's $24B data center project. What's in it",
  "On Dec. 9, the Starbase City Commission approved a tax abatement agreement and an economic development agreement with SpaceX for a gas-fired power plant and super-compute facility. SpaceX committed to invest at least $5 billion and create at least 100 full-time jobs by Dec. 31, 2030, with hiring preference for Cameron County residents, KRGV reports. City officials estimate a $24 billion investment.",
  "Source: KRGV (Dec 9, 2026).", "Deliberate Thought",
  ["Starbase", "SpaceX", "tax abatement", "data center", "Cameron County", "Texas"], "#Starbase #SpaceX #CameronCounty #RioGrandeValley #Texas"),
 ("s168_payments_556m", "$556M+ in payments through 2051: what Starbase gets from the SpaceX deal",
  "The agreements set 26 fixed payments to the city of Starbase totaling more than $556 million through 2051. The city says the money would help fund public safety, resident services, and cleaning and maintenance of Boca Chica Beach. KRGV's report didn't include the vote count or the abatement's size or length.",
  "Source: KRGV (Dec 9, 2026).", "Rising Tide",
  ["Starbase", "SpaceX", "city budget", "Boca Chica", "Cameron County", "Texas"], "#Starbase #SpaceX #BocaChica #RioGrandeValley #Texas"),
 ("s169_property_tax_zero", "Starbase says it intends to take its city property tax to zero. The catch",
  "The Starbase City Commission adopted a non-binding resolution saying it intends to eliminate the city's own property taxes in fiscal year 2027. County and school district taxes are not affected. Mayor Bobby Peden called it a path to a city tax bill of zero for residents.",
  "Source: KRGV (Dec 9, 2026).", "Unanswered Questions",
  ["Starbase", "property tax", "SpaceX", "Cameron County", "taxes", "Texas"], "#Starbase #PropertyTax #SpaceX #RioGrandeValley #Texas"),
 ("s170_county_no_city_yes", "Cameron County said no. Starbase said yes. Same SpaceX project, 22 days apart",
  "On Nov. 17, Cameron County commissioners voted not to take up SpaceX's county tax break request. On Dec. 9, the city of Starbase approved its own agreements. In Texas, each taxing unit decides its own abatement. Critics point out that two of the city's three commissioners work for SpaceX, Newsweek reported.",
  "Sources: KRGV (Dec 9, 2026); MyRGV (Nov 17, 2026); Newsweek (Nov 2026).", "I Can Feel it Coming",
  ["Starbase", "Cameron County", "SpaceX", "tax abatement", "Brownsville", "Texas"], "#Starbase #CameronCounty #SpaceX #RioGrandeValley #Texas"),
 ("s171_jobs_100", "At least 100 jobs by 2030: what SpaceX committed to in Starbase",
  "Under the tax abatement agreement, SpaceX committed to create at least 100 full-time jobs by Dec. 31, 2030, with hiring preference for Cameron County residents, and to invest at least $5 billion. The company's county tax application estimated about 5,500 construction workers at peak.",
  "Sources: KRGV (Dec 9, 2026); SpaceX's county tax application via MyRGV (Nov 2026).", "Inspired",
  ["SpaceX", "jobs", "Starbase", "Cameron County", "hiring", "Texas"], "#SpaceX #Jobs #Starbase #RioGrandeValley #Texas"),
 ("s172_still_pending", "The city's SpaceX tax deal is done. Three things still pending at Boca Chica",
  "State regulators issued an air permit in November for 35 gas turbines (about 750 MW); we couldn't confirm a decision on a separate fuel-cell application filed Nov. 13. SpaceX has confirmed talks to buy about 1,200 acres of Boca Chica State Park land, the Texas Tribune reported; no decision found. And Governor-elect Gina Hinojosa has pledged a pause on new data center approvals.",
  "Sources: MyRGV (Nov 18, 2026); Power Magazine; Texas Tribune via KBTX (Nov 13, 2026); ABC13.", "Dreamer",
  ["SpaceX", "Boca Chica", "TCEQ", "state park", "Starbase", "Texas"], "#SpaceX #BocaChica #Starbase #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s167_starbase_approved": "Should cities give big tax breaks for projects like this? Tell us below.",
 "s168_payments_556m": "Live near Boca Chica? What should Starbase fund first? Tell us below.",
 "s169_property_tax_zero": "Would a $0 city tax bill change much for you? Tell us below.",
 "s170_county_no_city_yes": "Who should decide tax breaks like this: cities, counties, or voters? Tell us below.",
 "s171_jobs_100": "Would you apply for jobs at this project? Tell us below.",
 "s172_still_pending": "What should we watch next at Boca Chica? Tell us below."
}   # owner Dec 8: caption question
out = []
for n, title, body, src, track, tags, hashtags in S:
    if n not in SLOTS: continue
    when = SLOTS[n]
    assert len(title) <= 100, title
    text = f"{trust_line.TRUST_SHORT}\n\n{body}\n\nWatch the full breakdown on YouTube: {LINK}\n\n{src} {VIS_BY.get(n, VIS)} {MUS.format(track)} {TAIL}\n\n{hashtags}"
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
json.dump(out, open("publish/ep17_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep17_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep17_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep17_shorts.json deleted"); raise SystemExit(1)
