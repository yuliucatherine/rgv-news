"""Writes Metricool payloads for the 6 Episode 27 Shorts (s217-s222, Weslaco, Willacy and the Bay; chunked). Captions from claims.md (Ep27, Dec 18).
Usage: python3 publish/make_ep27_shorts.py <ep27_youtube_url> <slots.json> [r2_day]
slots.json: {"s217_weslaco_sewer": "2026-12-21T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-18"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
MAPS = "Close-up maps over USGS imagery with Census street names (pins mark intersections, not buildings)."
PH = "Photo: Port Isabel Lighthouse (not the {} site), Billy D. Wagner, CC BY-SA 4.0, via Wikimedia Commons."
VIS = {"s217_weslaco_sewer": MAPS, "s218_mid_valley_airport": MAPS, "s219_willacy_data_center": MAPS,
       "s220_reef_balls": PH.format("reef"), "s221_spi_gateway": PH.format("project"), "s222_what_it_means": MAPS}
S = [
 ("s217_weslaco_sewer", "Weslaco is getting $33M for its sewer plant. $10M of it never has to be repaid",
  "Weslaco is getting $33 million from the Texas Water Development Board's Clean Water State Revolving Fund to expand its south wastewater plant from 2.5 million to 4.5 million gallons a day: $23 million in financing plus $10 million in principal forgiveness the city doesn't repay. The city estimates lower interest could save another $7.5 million. Construction is expected from 2028 to 2030, after a yearlong study; neither report mentions a sewer rate change.",
  "Sources: Texas Border Business (Dec 11, 2026); KRGV (Dec 18, 2026).", "Rising Tide",
  ["Weslaco", "wastewater", "Texas Water Development Board", "infrastructure", "Rio Grande Valley", "Texas"], "#Weslaco #Water #Infrastructure #RioGrandeValley #Texas"),
 ("s218_mid_valley_airport", "A state study estimates Weslaco's Mid Valley Airport supports about 100 jobs",
  "The 2026 Texas Aviation Economic Impact Study, from TxDOT and the Texas A&M Transportation Institute, estimates Weslaco's Mid Valley Airport supports about 100 jobs, $5.6 million in payroll and $17 million a year in economic activity. The study counts airport operations, aviation businesses, construction spending and visitors. The airport has a 6,002-foot runway with maintenance, fuel and customs clearance.",
  "Source: Texas Border Business (Dec 11, 2026), citing the 2026 Texas Aviation Economic Impact Study.", "Inspired",
  ["Weslaco", "Mid Valley Airport", "aviation", "jobs", "Rio Grande Valley", "Texas"], "#Weslaco #Airport #Jobs #RioGrandeValley #Texas"),
 ("s219_willacy_data_center", "A data center near Lyford got a 15-year tax break. Its owner is preparing to apply for another",
  "Willacy County approved a 15-year tax abatement for Soluna's first facility near Lyford, Kati One, which the company says is a fully running Bitcoin mining site. Across the road, work continues on a second site focused on AI; Soluna has said it is working on an application for a second abatement and expects about 40 permanent jobs. Commissioners set a Dec. 15 public workshop, and a commissioner says the county's only role is whether to consider a tax break.",
  "Source: KRGV (Dec 15, 2026).", "Unanswered Questions",
  ["Willacy County", "Lyford", "Soluna", "data center", "tax abatement", "Texas"], "#Willacy #Lyford #DataCenter #RioGrandeValley #Texas"),
 ("s220_reef_balls", "A helicopter is lowering 740 concrete reef balls into the bay near Port Isabel",
  "A helicopter is placing 740 concrete reef balls around three bird islands in the Bahia Grande near Port Isabel to slow erosion. The Coastal Bend Bays and Estuaries Program says crews place about 70 to 80 a day, aiming to finish before birds nest in February; flying them in avoids tearing up the bay bottom and seagrass. The National Fish and Wildlife Foundation is funding the work, with support from the U.S. Fish and Wildlife Service; no total cost was given.",
  "Source: KRGV (Dec 15, 2026).", "Dreamer",
  ["Port Isabel", "Bahia Grande", "reef balls", "erosion", "birds", "Texas"], "#PortIsabel #BahiaGrande #Birds #RioGrandeValley #Texas"),
 ("s221_spi_gateway", "South Padre Island started a $1.2M project to redo the medians at its entrance",
  "South Padre Island has started a $1.2 million project to make the medians at the island's entrance greener and safer. Public Works says it adds native plants, lighting and more walkable medians, paid for by property taxes from designated areas of the island. The work is expected to take about three months.",
  "Source: KRGV (Dec 15, 2026).", "I Can Feel it Coming",
  ["South Padre Island", "Public Works", "medians", "tourism", "Rio Grande Valley", "Texas"], "#SouthPadreIsland #SPI #RioGrandeValley #Texas"),
 ("s222_what_it_means", "Weslaco's sewer plan, a Willacy tax break question, SPI's entrance: what it means for you",
  "Weslaco: the sewer plant work is years away; the city plans a yearlong study first, to decide on upgrades and where it can cut costs. Willacy County: a second Soluna tax break would have to come before commissioners. Heading to the island: expect median work at the entrance for about three months. On our watch list: Weslaco's study, Soluna's abatement request and whether the reef balls are in before nesting season.",
  "Sources: Texas Border Business; KRGV (Dec 2026).", "Deliberate Thought",
  ["Weslaco", "Willacy County", "South Padre Island", "Rio Grande Valley", "local government", "Texas"], "#Weslaco #Willacy #SPI #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s217_weslaco_sewer": "Who should pay for upgrades like this: ratepayers, the state or both? Tell us below.",
 "s218_mid_valley_airport": "Have you flown in or out of Mid Valley Airport? Tell us below.",
 "s219_willacy_data_center": "What would you ask commissioners? Tell us below.",
 "s220_reef_balls": "Have you seen the birds on the Bahia Grande islands? Tell us below.",
 "s221_spi_gateway": "What would you change at the island's entrance? Tell us below.",
 "s222_what_it_means": "Which of these should we follow next? Tell us below."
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
json.dump(out, open("publish/ep27_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep27_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep27_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep27_shorts.json deleted"); raise SystemExit(1)
