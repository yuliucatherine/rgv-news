"""Writes Metricool payloads for the 6 Episode 19 Shorts (s173-s178, Starr County: Loop 195 and Union WSC water). Captions from claims.md (Ep19, Dec 10).
Usage: python3 publish/make_ep19_shorts.py <ep19_youtube_url> <slots.json> [r2_day]
slots.json: {"s173_loop195_62m": "2026-12-13T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-10"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Close-up maps over USGS imagery with Census street names (pins mark where roads meet U.S. 83; the Loop 195 alignment is not drawn)."
S = [
 ("s173_loop195_62m", "Starr County's U.S. 83 bypass: the first $62M phase is under construction",
  "State Loop 195 is TxDOT's planned 17-mile, four-lane relief route for U.S. 83 from Rio Grande City to Roma. Construction on Phase 1, from FM 755 to FM 3167, a $62 million investment, kicked off in December 2025; TxDOT said it was 38% complete as of July 1, 2026.",
  "Sources: TxDOT via Texas Border Business (Dec 2, 2025); KRGV (Jul 1, 2026).", "Rising Tide",
  ["Starr County", "Rio Grande City", "Loop 195", "TxDOT", "US 83", "Texas"], "#StarrCounty #RioGrandeCity #TxDOT #RioGrandeValley #Texas"),
 ("s174_240m_20yrs", "Loop 195: 17 miles, about $240M, 20 years of talks. Where it stands",
  "TxDOT estimates the full 17.24-mile Loop 195, from FM 755 in Rio Grande City to U.S. 83 at Loma Blanca Road in Roma, at about $240 million. Phase 1 is under construction; Phase 2 was expected to go out for bids in late 2026; Phase 3 is tentatively set for bids in February 2028. TxDOT's Pharr District engineer said talks began about 20 years ago.",
  "Sources: TxDOT via Texas Border Business (Dec 2, 2025); KRGV (Jul 1, 2026).", "Inspired",
  ["Loop 195", "Starr County", "Roma", "Rio Grande City", "TxDOT", "Texas"], "#Loop195 #StarrCounty #Roma #RioGrandeValley #Texas"),
 ("s175_phase2_bids", "Loop 195's second phase was expected to go out for bids in late 2026. What we found",
  "Phase 2 of Loop 195 would run from FM 3167 to FM 649 near El Sauz. TxDOT expected to put it out for construction bids in late 2026 (KRGV in July reported September 2026). As of Dec. 10, we haven't found a contract award. Phase 3 is tentatively set for bids in February 2028.",
  "Sources: TxDOT via Texas Border Business (Dec 2, 2025); KRGV (Jul 1, 2026).", "Deliberate Thought",
  ["Loop 195", "TxDOT", "Starr County", "construction bids", "roads", "Texas"], "#Loop195 #TxDOT #StarrCounty #RioGrandeValley #Texas"),
 ("s176_edinburg_study", "TxDOT is studying a highway from Rio Grande City to Edinburg. It's a study, not a road",
  "TxDOT held public meetings in December 2025 on a feasibility study to extend State Loop 195 from Rio Grande City to Edinburg, plus a connector. It's a study, not a funded route, and we haven't found any findings published since.",
  "Source: KRGV (Dec 15, 2025), TxDOT feasibility study.", "Unanswered Questions",
  ["Loop 195", "Edinburg", "Rio Grande City", "TxDOT", "highway study", "Texas"], "#Loop195 #Edinburg #RioGrandeCity #RioGrandeValley #Texas"),
 ("s177_union_intake", "A Starr County water utility is getting a new river intake. What USDA announced",
  "USDA Rural Development announced a $781,000 emergency grant for Union Water Supply Corporation to build a modernized river intake and pumping system that can handle changing Rio Grande levels. USDA also lists an $8.5 million loan and a $20.4 million grant to expand the utility's treatment plant and build new water lines. We haven't found a construction schedule.",
  "Sources: USDA Rural Development (Oct 29, 2026); Bureau of Reclamation (2023 application).", "Dreamer",
  ["Starr County", "water", "Rio Grande", "USDA", "water utility", "Texas"], "#StarrCounty #Water #RioGrande #RioGrandeValley #Texas"),
 ("s178_build_checklist", "Building near Loop 195? 3 things to check before you buy",
  "Check TxDOT's schematic for where the new road's access points will be. Remember that only Phase 1 is under construction: Phase 2 is waiting on a contract and Phase 3 is penciled in for bids in 2028. And treat the Edinburg extension as a study, not a road.",
  "Sources: TxDOT via Texas Border Business (Dec 2, 2025); KRGV (Jul 1, 2026; Dec 15, 2025).", "Industrial Cinematic",
  ["Loop 195", "Starr County", "land", "real estate", "builders", "Texas"], "#Loop195 #StarrCounty #RealEstate #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s173_loop195_62m": "Drive U.S. 83 between Rio Grande City and Roma? Will a bypass help? Tell us below.",
 "s174_240m_20yrs": "Live in Starr County? What should Loop 195 change for you? Tell us below.",
 "s175_phase2_bids": "What should TxDOT finish first in the Upper Valley? Tell us below.",
 "s176_edinburg_study": "Would you use a highway from Rio Grande City to Edinburg? Tell us below.",
 "s177_union_intake": "On a rural water system? Have you had low pressure or outages? Tell us below.",
 "s178_build_checklist": "Builders: what would you check first near a new highway? Tell us below."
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
json.dump(out, open("publish/ep19_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep19_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep19_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep19_shorts.json deleted"); raise SystemExit(1)
