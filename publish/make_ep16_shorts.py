"""Writes Metricool payloads for the 8 Episode 16 Shorts (s153-s160, Edinburg's growth). Captions from claims.md (Ep16, Dec 7).
Usage: python3 publish/make_ep16_shorts.py <ep16_youtube_url> <slots.json> [r2_day]
slots.json: {"s153_lots_1631": "2026-12-10T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-07"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Aerials and 3D flyover over USGS imagery (project sites and the SH 68 route not shown)."
S = [
 ("s153_lots_1631", "Edinburg recorded 867 new lots in 2025. By April, 1,631 more were proposed",
  "In 2025, Edinburg recorded 32 new subdivisions with 867 lots on 248 acres. By Mayor Omar Ochoa's State of the City address in April, the city had reviewed 45 new subdivision proposals this year, with 1,631 proposed lots: nearly twice last year's total.",
  "Sources: Valley Business Report; UTRGV Rider (State of the City coverage, Apr 2026).", "Rising Tide",
  ["Edinburg", "subdivisions", "new homes", "Hidalgo County", "real estate", "Texas"], "#Edinburg #NewHomes #RealEstate #RioGrandeValley #Texas"),
 ("s154_retail_2b", "Edinburg's retail sales topped $2B in 2025, a first for the city",
  "Edinburg's retail sales hit $2 billion in 2025, a first for the city. The city also reported more than $407 million in construction activity last year, and its population grew 2.6% from 2023 to 2024, to about 108,700.",
  "Source: RGV Business Journal (Apr 9, 2026), State of the City.", "Inspired",
  ["Edinburg", "retail", "economy", "construction", "Hidalgo County", "Texas"], "#Edinburg #Retail #Economy #RioGrandeValley #Texas"),
 ("s155_water_2030", "Edinburg's mayor committed to the city's own water supply by 2030. Where it stands",
  "Mayor Omar Ochoa has committed to an independent water supply for Edinburg by 2030. The city is studying desalination of brackish groundwater and water reclamation; we haven't seen a site or cost announced. Separately, it is spending about $33 million to expand its wastewater plant from 12.3 to 13.5 million gallons a day.",
  "Source: RGV Business Journal (Apr 9, 2026).", "Unanswered Questions",
  ["Edinburg", "water", "desalination", "Hidalgo County", "infrastructure", "Texas"], "#Edinburg #Water #Desalination #RioGrandeValley #Texas"),
 ("s156_sh68_2029", "State Highway 68: TxDOT's engineer lists a 2029 start for the northern section",
  "State Highway 68 is planned as a new expressway of about 22 miles from Edinburg to the Alamo-Donna area. TxDOT's 2023 materials showed Phase 1 construction starting in 2026; in November 2025, TxDOT's Pharr District engineer listed an anticipated 2029 start for its northern section.",
  "Sources: TxDOT SH 68 materials (Feb 2023); Rio Grande Guardian (Nov 26, 2025).", "Deliberate Thought",
  ["State Highway 68", "TxDOT", "Edinburg", "roads", "Hidalgo County", "Texas"], "#SH68 #TxDOT #Edinburg #RioGrandeValley #Texas"),
 ("s157_utrgv_160m", "Edinburg's mayor says UTRGV is investing $160M in a biomedical research center",
  "In his State of the City address on April 9, Edinburg Mayor Omar Ochoa announced that UTRGV is investing $160 million in a biomedical research center in Edinburg. KRGV reported he gave no timetable or street address.",
  "Source: KRGV (Apr 21, 2026).", "Dreamer",
  ["UTRGV", "Edinburg", "research", "medical school", "Hidalgo County", "Texas"], "#UTRGV #Edinburg #Research #RioGrandeValley #Texas"),
 ("s158_127_subdivisions", "Edinburg counts about 127 subdivisions in the works. What that number means",
  "Beyond the subdivisions recorded in 2025 and proposed this year, Edinburg counts about 127 more in the works. The RGV Business Journal described them as under construction; Valley Business Report called them planned. Either way, it's a pipeline, not finished homes.",
  "Sources: RGV Business Journal (Apr 9, 2026); Valley Business Report (Apr 2026).", "I Can Feel it Coming",
  ["Edinburg", "subdivisions", "housing", "new homes", "Hidalgo County", "Texas"], "#Edinburg #Housing #NewHomes #RioGrandeValley #Texas"),
 ("s159_build_checklist", "Building in Edinburg? 3 things to check before you buy the land",
  "Lots proposed by April were nearly twice 2025's total, so price against new competition. Check which water and sewer lines serve the land today. And watch the city's water plan: the mayor has committed to an independent supply by 2030, with no site or cost announced yet.",
  "Sources: Valley Business Report; RGV Business Journal (Apr 2026).", "Inspired",
  ["Edinburg", "builders", "land", "real estate", "Hidalgo County", "Texas"], "#Edinburg #Builders #RealEstate #RioGrandeValley #Texas"),
 ("s160_built_vs_planned", "Edinburg's growth: what's built, what's planned, what could slow it",
  "Recorded: 867 new lots in 2025 and $2 billion in retail sales. Proposed: 1,631 lots by April. Announced: a $160 million UTRGV research center, no timetable given. Planned: the city's own water supply by 2030, and State Highway 68, now anticipated to start in 2029.",
  "Sources: RGV Business Journal; Valley Business Report; KRGV; Rio Grande Guardian; TxDOT.", "Industrial Cinematic",
  ["Edinburg", "growth", "real estate", "UTRGV", "Hidalgo County", "Texas"], "#Edinburg #Growth #RealEstate #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s153_lots_1631": "Live in Edinburg, or building there? Are new homes going up near you? Tell us below.",
 "s154_retail_2b": "Where do you shop in Edinburg now that you didn't a few years ago? Tell us below.",
 "s155_water_2030": "Live, build or lend in Edinburg? Is water on your list of worries? Tell us below.",
 "s156_sh68_2029": "Would State Highway 68 change your commute, or where you'd buy? Tell us below.",
 "s157_utrgv_160m": "What should a $160 million research center bring to Edinburg? Tell us below.",
 "s158_127_subdivisions": "Are the new subdivisions near you filling up or sitting empty? Tell us what you see.",
 "s159_build_checklist": "Builders: what's the hardest step in getting a lot ready in Edinburg? Tell us below.",
 "s160_built_vs_planned": "What should we add to our Edinburg watch list? Tell us below."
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
json.dump(out, open("publish/ep16_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep16_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep16_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep16_shorts.json deleted"); raise SystemExit(1)
