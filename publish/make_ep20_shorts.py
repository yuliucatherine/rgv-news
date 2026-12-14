"""Writes Metricool payloads for the 5 Episode 20 Shorts (s179-s183, Valley water + citrus; first chunked episode). Captions from claims.md (Ep20, Dec 11).
Usage: python3 publish/make_ep20_shorts.py <ep20_youtube_url> <slots.json> [r2_day]
slots.json: {"s179_reservoirs_up": "2026-12-14T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-11"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Close-up maps over USGS imagery with Census street and canal names (pins mark where named canals cross streets, not project sites)."
VIS_BY = {"s183_what_it_means": "Photo: citrus packing house, Mission (Feb 2026), USDA, public domain."}   # Dec 14: s183 shows no maps
S = [
 ("s179_reservoirs_up", "Falcon Reservoir is 24% full. A year ago it was under 16%",
  "On Dec. 11, Falcon Reservoir was 24.2% full and Amistad 54.4%, up from 15.6% and 35.4% a year earlier, per the Texas Water Development Board. In August, Brownsville eased from drought Stage 2 to Stage 1 after nearly three years; under Stage 1, saving water is voluntary and outdoor watering is asked to stay at twice a week.",
  "Source: Texas Water Development Board (Dec 11, 2026); RGV Business Journal (Aug 9, 2026).", "Rising Tide",
  ["Falcon Reservoir", "Amistad", "drought", "Brownsville", "Rio Grande Valley", "Texas"], "#Water #Drought #FalconReservoir #RioGrandeValley #Texas"),
 ("s180_canals_leak", "Valley canals lose a quarter to half of the water they pump. $164M is lined up to fix it",
  "One Valley irrigation district manager says canals lose between 25% and 50% of pumped water before it reaches customers. A $164 million package (NADBank $76M, state $70M, nearly $18M federal) is lined up for 12 irrigation projects; NADBank's general manager estimates about 44,000 acre-feet saved a year.",
  "Source: RGV Business Journal (Nov 6, 2026).", "Inspired",
  ["irrigation", "canals", "water", "NADBank", "Rio Grande Valley", "Texas"], "#Irrigation #Water #Farming #RioGrandeValley #Texas"),
 ("s181_still_planning", "One Valley irrigation district has $30M to fix its canals. It hasn't started building yet",
  "Hidalgo County Irrigation District No. 6's $30 million package includes a $17 million low-interest NADBank loan. In November its general manager said the district was still in the planning phase and that construction takes about two and a half years; NADBank expects to start paying out the money next year.",
  "Source: RGV Business Journal (Nov 6, 2026).", "Deliberate Thought",
  ["irrigation district", "Hidalgo County", "canals", "NADBank", "water", "Texas"], "#Irrigation #HidalgoCounty #Water #RioGrandeValley #Texas"),
 ("s182_citrus_slow", "The Valley's citrus harvest started far behind last year. Why",
  "By late October, about 80,000 cartons of fresh Valley citrus had shipped, versus about 220,000 a year earlier, after a hot, dry summer slowed fruit sizing. USDA's first forecast still puts Texas grapefruit at 2.4 million boxes (2.1M last season) and oranges at 1.2 million (1.09M). Next USDA forecast: Jan. 12.",
  "Sources: USDA NASS (Oct 9, 2026) via Citrus Industry; Texas A&M AgriLife; FreshPlaza (2026).", "Dreamer",
  ["citrus", "grapefruit", "oranges", "harvest", "Rio Grande Valley", "Texas"], "#Citrus #Grapefruit #Farming #RioGrandeValley #Texas"),
 ("s183_what_it_means", "Fuller reservoirs don't mean the Valley's water problem is solved. What it means for you",
  "In Brownsville, the ask is still voluntary: water outdoors no more than twice a week. Farm allotments depend on your irrigation district. And for builders and lenders: the canal projects could free up water for more residents, but that's an estimate, and the money hasn't been paid out yet.",
  "Sources: RGV Business Journal (Aug 9 and Nov 6, 2026); Texas Water Development Board.", "Industrial Cinematic",
  ["water", "Brownsville", "irrigation", "real estate", "Rio Grande Valley", "Texas"], "#Water #RealEstate #Farming #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s179_reservoirs_up": "Are you still saving water at home this year? Tell us below.",
 "s180_canals_leak": "Farmers: how much water reaches your field? Tell us below.",
 "s181_still_planning": "What should irrigation districts fix first? Tell us below.",
 "s182_citrus_slow": "Grow or buy Valley citrus? How's the fruit this year? Tell us below.",
 "s183_what_it_means": "Live, farm or build in the Valley? What's your biggest water worry? Tell us below."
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
json.dump(out, open("publish/ep20_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep20_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep20_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep20_shorts.json deleted"); raise SystemExit(1)
