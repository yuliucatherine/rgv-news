"""Writes Metricool payloads for the Episode 9 Shorts (s63-s68): per Short, one YouTube post (no cover) and one
Facebook/Instagram/TikTok post with the cover. Captions come from episodes/<ep>/claims.md. Usage: python3 publish/make_ep9_shorts.py <youtube_url>"""
import json, sys
LINK = sys.argv[1]
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = "2026-11-29"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
S = [
 ("s63_one_of_three", "2026-12-05T22:20:00", "3 energy projects on the Brownsville Ship Channel. Only 1 is fully financed",
  "Rio Grande LNG is being built and expects first gas before the end of 2026. Texas LNG has buyers, banks and a contractor but no final investment decision. America First Refining is still raising its money.",
  "Sources: NextDecade (Oct 29, 2026); MyRGV (Nov 20, 2026); Reuters via Energy Connects (Oct 2026).", "Crusade - Heavy Industry",
  ["Brownsville", "LNG", "refinery", "Port of Brownsville", "Rio Grande Valley", "Texas"], "#Brownsville #LNG #Refinery #PortOfBrownsville #Texas"),
 ("s64_rglng_first_gas", "2026-12-06T10:20:00", "Rio Grande LNG: first gas expected by year end, about 700 permanent jobs",
  "NextDecade says Rio Grande LNG's first two trains were 79.7% complete at the end of September. It expects first gas before the end of 2026 and first LNG in Q2 2027. Trains 4 and 5 are financed. Once running: about 700 permanent jobs.",
  "Sources: NextDecade Q3 2026 update (Oct 29, 2026); NextDecade project page.", "Industrial Cinematic",
  ["Rio Grande LNG", "NextDecade", "LNG", "Brownsville", "jobs", "Texas"], "#RioGrandeLNG #LNG #Brownsville #Jobs #Texas"),
 ("s65_texas_lng_waiting", "2026-12-06T14:20:00", "Texas LNG: buyers, banks, a contractor, but no final go-ahead",
  "Glenfarne's Texas LNG has a 20-year deal with RWE, a bank group lined up for about $5.7 billion and Kiewit doing early work, but no final investment decision has been announced. In September it asked the U.S. Energy Department for five more years to start exports, citing litigation.",
  "Sources: Glenfarne releases (2026); Federal Register (Oct 20, 2026); MyRGV (Nov 20, 2026).", "Deliberate Thought",
  ["Texas LNG", "Glenfarne", "LNG", "Brownsville", "Port Isabel", "Texas"], "#TexasLNG #LNG #Brownsville #PortIsabel #Texas"),
 ("s66_refinery_raising_money", "2026-12-06T18:20:00", "Brownsville's announced refinery is still raising its money",
  "America First Refining, announced in March and billed as the first new U.S. refinery in nearly 50 years, says Morgan Stanley is still raising its equity and debt. A groundbreaking announced for April couldn't be confirmed.",
  "Sources: KBTX (Mar 11, 2026); Reuters via Energy Connects (Oct 2026); BIC Magazine (Nov 2026).", "Unanswered Questions",
  ["America First Refining", "refinery", "Port of Brownsville", "Brownsville", "oil", "Texas"], "#Refinery #Brownsville #PortOfBrownsville #Oil #Texas"),
 ("s67_refinery_permit_clock", "2026-12-06T22:20:00", "A Brownsville refinery promises 500 jobs. Construction must start by Oct 2027",
  "America First Refining's plan: about 160,000 barrels a day of Permian Basin shale oil on 240 acres leased from the Port of Brownsville, about $4 billion and about 500 permanent jobs. Its state air permit requires construction to begin by Oct 19, 2027.",
  "Sources: Port of Brownsville; Reuters via Energy Connects (Oct 2026); TCEQ via news reports (Feb 2026).", "Rising Tide",
  ["America First Refining", "refinery", "permit", "Port of Brownsville", "jobs", "Texas"], "#Refinery #Brownsville #Jobs #PortOfBrownsville #Texas"),
 ("s68_crews_leave", "2026-12-07T10:20:00", "Renting to LNG crews near the port? Here's when construction phases end",
  "Rio Grande LNG's first train should start producing in 2027, but Trains 4 and 5 keep crews working toward 2031. If Texas LNG reaches a final decision, that's another multi-year build. Rentals tied to construction crews lose tenants as each phase finishes.",
  "Sources: NextDecade (2025-2026); Glenfarne (2026).", "Rising Tide",
  ["rentals", "LNG", "Brownsville", "construction workers", "real estate", "Texas"], "#RealEstate #Rentals #LNG #Brownsville #Texas"),
]
out = []
for n, when, title, body, src, track, tags, hashtags in S:
    assert len(title) <= 100, title
    text = f"{body}\n\nWatch the full breakdown on YouTube: {LINK}\n\n{src} {MUS.format(track)} {TAIL}\n\n{hashtags}"
    base = {"autoPublish": True, "descendants": [], "draft": False, "firstCommentText": "", "hasNotReadNotes": False,
            "media": [f"{R2}/shorts/{DAY}/{n}.mp4"], "mediaAltText": [],
            "publicationDate": {"dateTime": when, "timezone": "America/Chicago"}, "shortener": False,
            "smartLinkData": {"ids": []}, "text": text}
    yt = dict(base, providers=[{"network": "youtube"}],
              youtubeData={"title": title, "type": "short", "privacy": "public", "tags": tags, "category": "NEWS_POLITICS",
                           "madeForKids": False, "isAiGeneratedContent": False})
    soc = dict(base, providers=[{"network": "facebook"}, {"network": "instagram"}, {"network": "tiktok"}],
               videoThumbnailUrl=f"{R2}/covers/{DAY}/{n}.jpg",
               facebookData={"type": "REEL", "title": title},
               instagramData={"type": "REEL", "showReelOnFeed": True, "isAiGenerated": True},
               tiktokData={"privacyOption": "PUBLIC_TO_EVERYONE", "title": title, "isAigc": True})
    out.append({"name": n, "date": when + "-06:00", "youtube": yt, "social": soc})
json.dump(out, open("publish/ep9_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out), "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable if "sys" in dir() else "python3", "pipeline/headline_check.py", "--payload", "publish/ep9_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep9_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep9_shorts.json deleted; fix the titles/captions or add hook:<name> headline-ok rows"); raise SystemExit(1)
