"""Writes Metricool payloads for the Episode 8 Shorts (s55-s62): per Short, one YouTube post (no cover) and one
Facebook/Instagram/TikTok post with the cover. Captions come from episodes/<ep>/claims.md. Usage: python3 publish/make_ep8_shorts.py <youtube_url>"""
import json, sys
LINK = sys.argv[1]
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = "2026-11-29"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
S = [
 ("s55_bridge_vs_vacancy", "2026-12-02T18:20:00", "Pharr bridge: 8 lanes. Reynosa factory vacancy: a 10-year high",
  "This fall the Pharr International Bridge doubled from four lanes to eight. Across the river, Reynosa's industrial vacancy reached about 10.4% in the first quarter, the highest DATOZ has recorded since 2016. Other trackers put it closer to 8%.",
  "Sources: RGV Business Journal (Oct 8 and Jun 22, 2026), citing DATOZ.", "Rising Tide",
  ["Pharr International Bridge", "Reynosa", "industrial real estate", "border trade", "Rio Grande Valley", "Texas"], "#Pharr #Reynosa #Trade #RioGrandeValley #Texas"),
 ("s56_50b_bridge", "2026-12-04T10:20:00", "About $50B a year crosses one Valley bridge, and it just doubled",
  "The Texas Comptroller puts trade across the Pharr International Bridge at about $50 billion a year, supporting about 92,000 jobs. This fall its second structure opened, doubling it to eight lanes. Bridge director Luis Bazan says about 5,000 trucks cross daily, both directions.",
  "Sources: RGV Business Journal (Oct 8, 2026); Texas Comptroller; Rio Grande Guardian.", "Industrial Cinematic",
  ["Pharr International Bridge", "trade", "trucks", "McAllen", "Rio Grande Valley", "Texas"], "#Pharr #Trade #McAllen #RioGrandeValley #Texas"),
 ("s57_reynosa_empty", "2026-12-04T14:20:00", "About 4 million sq ft of factory space sits empty in Reynosa",
  "In the first quarter, about 4.2 million square feet of industrial space sat empty in Reynosa, a vacancy rate near 10.4% by DATOZ's count. DATOZ says it's move-outs, corporate adjustments and paused expansions, not a wave of speculative building. In the third quarter, Solili reported negative net absorption in Reynosa, meaning more space emptied than was filled.",
  "Sources: DATOZ via RGV Business Journal (Jun 22, 2026); Solili Q3 2026 industrial report.", "Unanswered Questions",
  ["Reynosa", "industrial vacancy", "maquilas", "nearshoring", "Rio Grande Valley", "Mexico"], "#Reynosa #Industrial #Nearshoring #RioGrandeValley #Mexico"),
 ("s58_usmca_one_year", "2026-12-04T18:20:00", "No long-term renewal: the U.S.-Mexico trade deal is now reviewed every year",
  "On July 1, the U.S. declined to renew the U.S.-Mexico-Canada Agreement for the long term. The deal stays in force, but it now goes through a review every year. Mexico's economy secretary has called it a ten-year deal with an annual review.",
  "Sources: RGV Business Journal (Jul 1, 2026); White & Case; Rio Times (Oct 2026).", "Deliberate Thought",
  ["USMCA", "trade deal", "tariffs", "border trade", "Rio Grande Valley", "Texas"], "#USMCA #Trade #Tariffs #RioGrandeValley #Texas"),
 ("s59_vertiv_1000_jobs", "2026-12-04T22:20:00", "An AI power company plans about 1,000 jobs in Reynosa",
  "Vertiv, which builds power equipment for AI data centers, announced a $150 million expansion in Reynosa in July with about 1,000 jobs planned, even as other manufacturers pulled back. Electronics led new leasing in Reynosa and Matamoros over the past year.",
  "Sources: RGV Business Journal (Jul 5 and Jun 22, 2026); Mexico News Daily.", "Inspired",
  ["Vertiv", "Reynosa", "AI data centers", "manufacturing", "jobs", "Mexico"], "#Vertiv #Reynosa #AI #Manufacturing #RioGrandeValley"),
 ("s60_matamoros_vs_reynosa", "2026-12-05T10:20:00", "Matamoros about 3% vacant. Reynosa at a 10-year high",
  "In the first quarter, Matamoros industrial vacancy, across from Brownsville, was around 3%. Upriver in Reynosa, it reached about 10.4%, a 10-year high by DATOZ's count.",
  "Source: DATOZ via RGV Business Journal (Jun 22, 2026).", "Rising Tide",
  ["Matamoros", "Reynosa", "industrial vacancy", "Brownsville", "Rio Grande Valley", "Mexico"], "#Matamoros #Reynosa #Brownsville #RioGrandeValley #Mexico"),
 ("s61_investment_freezing", "2026-12-05T14:20:00", "A Texas congressman says border investment is 'freezing'",
  "Rep. Henry Cuellar says the U.S. decision not to renew the USMCA for the long term is freezing multi-million-dollar cross-border investments at South Texas ports of entry. Officials said there were no immediate changes to tariffs or customs procedures.",
  "Sources: Rio Grande Guardian; RGV Business Journal (Jul 1, 2026).", "Unanswered Questions",
  ["Henry Cuellar", "USMCA", "border investment", "ports of entry", "South Texas", "Texas"], "#USMCA #Cuellar #BorderTrade #RioGrandeValley #Texas"),
 ("s62_lenders_one_year", "2026-12-05T18:20:00", "Lend to Valley truckers? The trade deal is on a 1-year clock",
  "Trucking, warehousing and customs brokerage now live on the USMCA's yearly review cycle. Valley business bankruptcies doubled in 2025, from 62 to 127, and Valley trucking companies have been filing for Chapter 11. Ask how a borrower holds up if tariffs change at the next review.",
  "Sources: RGV Business Journal (Jul 1, Mar 7 and Nov 23, 2026).", "Industrial Cinematic",
  ["trucking", "lending", "USMCA", "bankruptcy", "Rio Grande Valley", "Texas"], "#Trucking #Lending #USMCA #RioGrandeValley #Texas"),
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
json.dump(out, open("publish/ep8_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out), "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable if "sys" in dir() else "python3", "pipeline/headline_check.py", "--payload", "publish/ep8_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep8_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep8_shorts.json deleted; fix the titles/captions or add hook:<name> headline-ok rows"); raise SystemExit(1)
