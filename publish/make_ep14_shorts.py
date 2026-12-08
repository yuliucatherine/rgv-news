"""Writes Metricool payloads for the 12 Episode 14 Shorts (s129-s140, Madeira, Brownsville). Captions from claims.md (Ep14, Nov 30).
Usage: python3 publish/make_ep14_shorts.py <ep14_youtube_url> <slots.json> [r2_day]
slots.json: {"s129_madeira_1300": "2026-12-08T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-11-30"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Aerials and 3D flyover over USGS imagery (Madeira boundaries not shown)."
S = [
 ("s129_madeira_1300", "A 1,300-acre community is being built between Brownsville and Harlingen: Madeira",
  "Madeira is a master-planned community of about 1,300 acres between Brownsville and Harlingen, just east of I-69E. It's planned for about 3,000 home lots, apartments and 240 acres of commercial and mixed-use land. A ceremonial groundbreaking was held in February 2022, and the city marked its opening in April 2025.",
  "Sources: City of Brownsville; MyRGV (Feb 28, 2022 and Feb 28, 2025).", "Dreamer",
  ["Madeira", "Brownsville", "master-planned community", "new homes", "Cameron County", "Texas"], "#Brownsville #Madeira #NewHomes #RioGrandeValley #Texas"),
 ("s130_3000_lots", "Madeira is planned for about 3,000 home lots. Where it stands",
  "Builders are selling homes in Madeira's first phase, on the south end of the site. Most of the plan, including 240 acres of commercial and mixed-use land, is still years out; the developer has said commercial building waits for enough homes and the full site could take about 10 years.",
  "Sources: City of Brownsville; MyRGV / Brownsville Herald (Feb 28, 2025); Villa Homes.", "Inspired",
  ["Madeira", "Brownsville", "new homes", "master-planned community", "real estate", "Texas"], "#Brownsville #Madeira #RealEstate #RioGrandeValley #Texas"),
 ("s131_arena_three_times", "Cameron County voters said no to an arena three times. How close it got",
  "Cameron County asked voters three times to let it use part of its hotel and car-rental venue tax for an arena at Madeira. The answer was no by 75 votes in November 2021, by 209 votes in May 2022, and about 61% to 39% in May 2025. A county study put the cost at $125 million to $150 million.",
  "Sources: MyRGV (Nov 3, 2021; May 7, 2022; Apr 17 and May 5, 2025).", "Unanswered Questions",
  ["Cameron County", "arena", "election", "Brownsville", "Madeira", "Texas"], "#CameronCounty #Arena #Brownsville #Election #Texas"),
 ("s132_tirz_explained", "Who pays for Madeira's roads and pipes? A tax zone. How it works",
  "In December 2020, Brownsville created a tax increment reinvestment zone (TIRZ) covering Madeira; Cameron County joined in 2021 with 60% of its operating tax on new value. In a TIRZ, growth in property tax revenue inside the zone helps pay for its roads, water and sewer. Virtual Builders Exchange reported the city's share at about $90 million in infrastructure, repaid from half of future tax revenue.",
  "Sources: Cameron County; Virtual Builders Exchange; Texas Tax Code Ch. 311.", "Deliberate Thought",
  ["TIRZ", "tax increment", "Brownsville", "Madeira", "infrastructure", "Texas"], "#TIRZ #Brownsville #Madeira #RealEstate #Texas"),
 ("s133_lots_prices", "Madeira lots: 8,000 to 16,000 sq ft, homes advertised from the $350s",
  "Villa Homes advertises Madeira lots from 8,000 to 16,000 square feet with homes from the $350s. Listed plans in its Acacia Place section start around $435,000, and a few Acacia Place lots were listed in August for about $87,000 to $92,000.",
  "Sources: Villa Homes; Trulia / Zillow listings; eXp Realty listings (Aug 2026).", "Rising Tide",
  ["Madeira", "Brownsville", "new homes", "home prices", "lots", "Texas"], "#Brownsville #NewHomes #Madeira #RealEstate #Texas"),
 ("s134_209_votes", "In May 2022, the Cameron County arena vote came down to 209 votes",
  "The May 2022 vote on a Cameron County arena at Madeira ended 9,019 against and 8,810 for, a 209-vote margin. It was the second of three votes; voters also said no in November 2021 and May 2025.",
  "Sources: MyRGV (May 7, 2022; Nov 3, 2021; May 5, 2025).", "Unanswered Questions",
  ["Cameron County", "arena", "election", "Brownsville", "voters", "Texas"], "#CameronCounty #Election #Arena #Brownsville #Texas"),
 ("s135_estrella", "Brownsville created another 1,000-acre reinvestment zone in July: Estrella",
  "In July, the Brownsville City Commission created Estrella Reinvestment Zone No. 6, about 1,021 acres north of the toll road with an anticipated taxable value above $2 billion, according to city meeting records. It joins Madeira's TIRZ No. 4.",
  "Sources: Brownsville City Commission (Jul 7, 2026) via Govly; Citizen Portal; KRGV.", "Inspired",
  ["Estrella", "Brownsville", "TIRZ", "master-planned community", "Cameron County", "Texas"], "#Brownsville #Estrella #TIRZ #RealEstate #Texas"),
 ("s136_commercial_later", "Madeira: homes first, commercial later, the developer says",
  "Madeira's developer has said commercial building will wait until enough homes are in place, and that a site this size could take about 10 years to build out. Plans include about 240 acres of commercial and mixed-use land.",
  "Source: MyRGV / Brownsville Herald (Feb 28, 2025).", "Dreamer",
  ["Madeira", "Brownsville", "commercial real estate", "retail", "development", "Texas"], "#Brownsville #CommercialRealEstate #Madeira #RioGrandeValley #Texas"),
 ("s137_tirz_taxes", "Buying in a master-planned community? What a TIRZ does and doesn't do",
  "A tax increment reinvestment zone doesn't levy a separate tax; it dedicates part of the taxes already paid on new value inside the zone to its roads and utilities. Buyers should still ask which taxes and fees apply to a specific lot and compare builders, lot sizes and price per square foot.",
  "Sources: Texas Tax Code Ch. 311; Cameron County.", "Deliberate Thought",
  ["TIRZ", "property tax", "homebuyers", "Brownsville", "Madeira", "Texas"], "#PropertyTax #TIRZ #Homebuyers #Brownsville #Texas"),
 ("s138_build_phases", "Building in Brownsville? How Madeira releases land, phase by phase",
  "Madeira is selling lots to builders phase by phase: phase one is on the south end of the site, phase two is planned to extend south toward the medical academy, and phase three to the east. The developer says the commercial pieces come after the homes.",
  "Sources: MyRGV / Brownsville Herald (Feb 28, 2025); City of Brownsville; Villa Homes.", "Rising Tide",
  ["builders", "Brownsville", "Madeira", "lots", "construction", "Texas"], "#Builders #Brownsville #Madeira #Construction #Texas"),
 ("s139_lending_timeline", "Lending on a master-planned project? Why the 10-year timeline matters",
  "Madeira's infrastructure payback depends on growth inside its tax zone, and the developer's own build-out timeline runs about 10 years. Lenders can underwrite each phase on its own sales rather than the full master plan.",
  "Sources: Cameron County; Virtual Builders Exchange; MyRGV / Brownsville Herald (Feb 28, 2025).", "Industrial Cinematic",
  ["lending", "Brownsville", "Madeira", "master-planned community", "construction loans", "Texas"], "#Lending #Brownsville #Madeira #RealEstate #Texas"),
 ("s140_who_pays", "Madeira: what's built, what's planned, and who pays",
  "Built and selling: Madeira's first phase. Planned: about 3,000 lots, apartments and 240 acres of commercial land over roughly 10 years. Who pays for roads and pipes: a tax increment reinvestment zone the city created in 2020 and Cameron County joined in 2021. The arena: voters said no three times.",
  "Sources: City of Brownsville; MyRGV; Cameron County; Virtual Builders Exchange.", "Inspired",
  ["Madeira", "Brownsville", "TIRZ", "master-planned community", "Cameron County", "Texas"], "#Brownsville #Madeira #TIRZ #RioGrandeValley #Texas"),
]
out = []
for n, title, body, src, track, tags, hashtags in S:
    if n not in SLOTS: continue
    when = SLOTS[n]
    assert len(title) <= 100, title
    text = f"{trust_line.TRUST_SHORT}\n\n{body}\n\nWatch the full breakdown on YouTube: {LINK}\n\n{src} {VIS} {MUS.format(track)} {TAIL}\n\n{hashtags}"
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
json.dump(out, open("publish/ep14_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep14_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep14_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep14_shorts.json deleted"); raise SystemExit(1)
