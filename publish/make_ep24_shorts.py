"""Writes Metricool payloads for the 5 Episode 24 Shorts (s201-s205, Valley paychecks vs. costs; chunked). Captions from claims.md (Ep24, Dec 15).
Usage: python3 publish/make_ep24_shorts.py <ep24_youtube_url> <slots.json> [r2_day]
slots.json: {"s201_cameron_wages": "2026-12-18T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-15"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
MAPS = "Close-up maps over USGS imagery with Census street names (pins mark intersections)."
VIS = {"s201_cameron_wages": MAPS + " County map from Census boundaries.", "s202_hidalgo_wages": MAPS, "s203_fuel_prices": MAPS,
       "s204_home_sales": MAPS, "s205_what_it_means": MAPS}
S = [
 ("s201_cameron_wages", "Cameron County paychecks rose 10.9% in a year, fastest among big Texas counties",
  "Cameron County's average weekly wage rose 10.9%, from $877 to $973, between the second quarters of 2025 and 2026: the biggest gain among Texas's large counties and fifth among the nation's, federal data show. It still trails the U.S. average of $1,500 by about $527 a week, and an average can rise when lower-paying jobs disappear, not only from raises.",
  "Source: U.S. Bureau of Labor Statistics, County Employment and Wages, Q2 2026 (Dec 2026); RGV Business Journal (Dec 9, 2026).", "Rising Tide",
  ["Cameron County", "wages", "jobs", "Brownsville", "Harlingen", "Texas"], "#Wages #CameronCounty #Jobs #RioGrandeValley #Texas"),
 ("s202_hidalgo_wages", "Hidalgo County's average weekly wage is $873, the lowest among big Texas counties",
  "Hidalgo County's average weekly wage was $873 in the second quarter of 2026, up 3.7% in a year and the lowest among Texas's large counties; Texas averaged $1,487, up 4.7%. Hidalgo had about 297,100 jobs in June, up 0.7%, and Cameron County about 154,900.",
  "Source: U.S. Bureau of Labor Statistics, County Employment and Wages, Q2 2026 (Dec 2026).", "Inspired",
  ["Hidalgo County", "wages", "jobs", "McAllen", "Mercedes", "Texas"], "#Wages #HidalgoCounty #Jobs #RioGrandeValley #Texas"),
 ("s203_fuel_prices", "Texas gas is about $3.04. Diesel is near $5 and up sharply from a year ago",
  "Texas regular gas averaged about $3.04 a gallon on Dec. 4, 46 cents below the national average, and diesel about $4.99, AAA said. Nationally, a LendingTree analysis of AAA data found diesel up about 48% from a year earlier and gas up about 17%.",
  "Sources: AAA Texas (Dec 4, 2026); LendingTree (Dec 8, 2026).", "Crusade - Heavy Industry",
  ["gas prices", "diesel", "fuel", "Texas", "Rio Grande Valley", "trucking"], "#GasPrices #Diesel #RioGrandeValley #Texas"),
 ("s204_home_sales", "Valley home sales fell 7.5% in October. For the year, they're still up about 4%",
  "Valley home sales fell 7.5% in October from a year earlier, to 589 across the McAllen and Brownsville-Harlingen metros; the McAllen metro sold 344, down from 370. Through October, sales were still about 4% ahead of 2025, with roughly 6,000 homes sold, Texas A&M Real Estate Center data show.",
  "Source: Texas A&M Real Estate Center via RGV Business Journal (Nov 23, 2026).", "Dreamer",
  ["home sales", "real estate", "McAllen", "Brownsville", "housing", "Texas"], "#RealEstate #HomeSales #RioGrandeValley #Texas"),
 ("s205_what_it_means", "Valley paychecks, fuel and home sales: what it means for workers, buyers and investors",
  "Workers: compare your pay with the county averages ($973 in Cameron, $873 in Hidalgo); a rising average doesn't mean every paycheck rose. Buyers: fewer October sales can mean room to negotiate, so get preapproved and compare at least two lenders. Investors and business owners: wages lift spending power, diesel raises costs; the next county wage data is due around March.",
  "Sources: BLS (Dec 2026); AAA (Dec 4, 2026); Texas A&M Real Estate Center.", "Unanswered Questions",
  ["wages", "real estate", "diesel", "investing", "Rio Grande Valley", "Texas"], "#Wages #RealEstate #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s201_cameron_wages": "Did your pay go up this year? Tell us below.",
 "s202_hidalgo_wages": "Is pay keeping up with costs where you live? Tell us below.",
 "s203_fuel_prices": "How much do you spend on fuel each week? Tell us below.",
 "s204_home_sales": "Buying or selling this winter? Tell us below.",
 "s205_what_it_means": "What's squeezing your budget most? Tell us below."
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
json.dump(out, open("publish/ep24_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep24_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep24_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep24_shorts.json deleted"); raise SystemExit(1)
