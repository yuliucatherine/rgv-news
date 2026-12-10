"""Writes Metricool payloads for the 6 Episode 18 Shorts (s161-s166, Hidalgo County building news). Captions from claims.md (Ep18, Dec 9).
Usage: python3 publish/make_ep18_shorts.py <ep18_youtube_url> <slots.json> [r2_day]
slots.json: {"s161_mission_plant": "2026-12-12T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-09"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Close-up maps over USGS imagery with Census street names (pins mark intersections, not project sites)."
S = [
 ("s161_mission_plant", "A $50M aluminum plant in Mission filed its first construction plans. The timeline",
  "ZERLUMA, a Mexico-based aluminum recycling and manufacturing company, broke ground in July on a planned $50 million investment in Mission. In December, a $9.7 million first project was registered with the state at a nearly 98,000-square-foot industrial shell building in the Expressway Business Park; the filing schedules construction from Jan. 10 to Sept. 1, 2027.",
  "Sources: RGV Business Journal (Dec 6, 2026), state filing; KRGV (Jul 2026).", "Industrial Cinematic",
  ["Mission", "manufacturing", "aluminum", "jobs", "Hidalgo County", "Texas"], "#Mission #Manufacturing #Jobs #RioGrandeValley #Texas"),
 ("s162_pharr_106m", "A Berkshire Hathaway company plans a $106M plant near the Pharr bridge. What's confirmed",
  "Marmon Foodservice Technologies, a Berkshire Hathaway company that makes commercial kitchen equipment, plans a $106 million manufacturing site near the Pharr-Reynosa International Bridge, just west of U.S. 281, the RGV Business Journal reports. It already has a McAllen warehouse and 200+ employees in Reynosa. We haven't found a construction start or opening date: it's a plan.",
  "Source: RGV Business Journal (Dec 8, 2026).", "Crusade - Heavy Industry",
  ["Pharr", "manufacturing", "Marmon", "Berkshire Hathaway", "Hidalgo County", "Texas"], "#Pharr #Manufacturing #Jobs #RioGrandeValley #Texas"),
 ("s163_weslaco_33m", "Weslaco's sewer plant is nearing its limits. The state approved $33M",
  "The Texas Water Development Board approved $33 million to expand Weslaco's wastewater treatment plant: a 30-year Clean Water revolving fund loan of $23 million at 1.4% to 2.8% interest, plus $10 million the city won't have to repay because it qualifies as a disadvantaged community. Weslaco has about 43,000 residents. No construction timeline yet.",
  "Source: RGV Business Journal (Dec 4, 2026), Texas Water Development Board.", "Rising Tide",
  ["Weslaco", "wastewater", "water infrastructure", "TWDB", "Hidalgo County", "Texas"], "#Weslaco #Water #Infrastructure #RioGrandeValley #Texas"),
 ("s164_edinburg_oz", "17 parts of Edinburg were named federal opportunity zones. Who gets the tax break",
  "The U.S. Treasury and the IRS designated all 17 census tracts submitted by Edinburg's economic development corporation as Qualified Opportunity Zones, effective Jan. 1, 2027 through Dec. 31, 2036. Investors who put capital gains into a qualified fund can delay the tax on those gains; the biggest break requires holding the investment at least 10 years.",
  "Sources: RGV Business Journal (Dec 2, 2026); IRS Opportunity Zones FAQ.", "Dreamer",
  ["Edinburg", "opportunity zones", "investing", "taxes", "Hidalgo County", "Texas"], "#Edinburg #OpportunityZones #Investing #RioGrandeValley #Texas"),
 ("s165_sorted", "Approved, filed or just planned? Four Hidalgo County projects, sorted",
  "Approved: a $33 million state loan for Weslaco's wastewater plant, and 17 opportunity zones in Edinburg. Filed: a $9.7 million first project for a $50 million aluminum plant in Mission. Planned: a $106 million manufacturing plant near the Pharr bridge.",
  "Sources: RGV Business Journal (Dec 2-8, 2026); KRGV.", "Inspired",
  ["Hidalgo County", "Mission", "Pharr", "Weslaco", "Edinburg", "Texas"], "#HidalgoCounty #Mission #Pharr #Weslaco #Edinburg"),
 ("s166_mission_jobs", "Mission's new aluminum plant: about 70 permanent jobs projected",
  "At the July groundbreaking, local reports put ZERLUMA's planned $50 million Mission plant at about 70 permanent jobs, plus 250 to 300 construction jobs over two to three years. The state filing schedules construction of its first project from Jan. 10 to Sept. 1, 2027.",
  "Sources: KRGV (Jul 2026); RGV Business Journal (Dec 6, 2026).", "Deliberate Thought",
  ["Mission", "jobs", "manufacturing", "hiring", "Hidalgo County", "Texas"], "#Mission #Jobs #Hiring #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s161_mission_plant": "Live in Mission? Would you work at a plant like this? Tell us below.",
 "s162_pharr_106m": "What should go near the Pharr bridge: plants, homes or something else? Tell us below.",
 "s163_weslaco_33m": "Live or build in Weslaco? How has the city changed for you? Tell us below.",
 "s164_edinburg_oz": "Investors: would you hold a Valley project for 10 years? Tell us below.",
 "s165_sorted": "Which of these four projects matters most to you? Tell us below.",
 "s166_mission_jobs": "Seeing more hiring near you lately? Tell us below."
}   # owner Dec 8: caption question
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
json.dump(out, open("publish/ep18_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep18_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep18_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep18_shorts.json deleted"); raise SystemExit(1)
