"""Writes Metricool payloads for the 12 Episode 10 Shorts (s81-s92). Captions come from claims.md (Ep10, Nov 30).
Usage: python3 publish/make_ep10_shorts.py <ep10_youtube_url> <slots.json>
slots.json: {"s81_not_launch_site": "2026-12-04T18:20:00", ...} (Central). s82 and s84 mention the Dec 9 hearing and
must post before Dec 9, 6:00 PM. Media on R2 under shorts/2026-11-30 and covers/2026-11-30."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = "2026-11-30"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Aerials and 3D flyover over USGS imagery (predates construction; site area approximate)."
S = [
 ("s81_not_launch_site", "SpaceX's $24B data center is near the Port of Brownsville, not the launch site",
  "SpaceX's $24 billion computing complex and gas-fired power plant sit on about 444 acres between Boca Chica Boulevard and the Port of Brownsville, inside Starbase city limits. Brownsville removed the land from its city limits in late August, and Starbase annexed it in September.",
  "Sources: Texas Tribune (Aug 31 and Nov 10, 2026); MyRGV (Nov 11, 2026).", "Inspired",
  ["SpaceX", "Starbase", "data center", "Port of Brownsville", "Brownsville", "Texas"], "#SpaceX #Starbase #DataCenter #Brownsville #Texas"),
 ("s82_dec9_hearing", "Starbase holds a Dec. 9 hearing on a tax break for SpaceX's data center",
  "The city of Starbase will consider a property tax abatement and a related economic development agreement for SpaceX's data center at a public hearing on Dec 9. The notice doesn't give the size or length of the break. Newsweek reports two of the three commissioners are SpaceX executives.",
  "Sources: Starbase public notice via MyRGV; Newsweek; VoltGrid News (Nov 2026).", "Deliberate Thought",
  ["Starbase", "SpaceX", "tax abatement", "data center", "Cameron County", "Texas"], "#Starbase #SpaceX #TaxBreak #CameronCounty #Texas"),
 ("s83_own_power", "SpaceX's Starbase data center: 750 MW of turbines permitted, 4.3 GW of fuel cells filed",
  "SpaceX's gas turbine plant for its Starbase data center, designed to run off the state grid, received its Texas air permit on Nov 16: a first phase of 35 temporary turbines, roughly 750 megawatts, with eight permanent turbines to replace them later. A second application, filed Nov 13 and reported by Bloomberg on Nov 30, covers about 4.3 gigawatts of Bloom Energy fuel cells; it is still pending. Neither the plant nor the computing halls is running yet.",
  "Sources: MyRGV (Nov 18, 2026); TCEQ via Politico / VoltGrid News; Bloomberg (Nov 30, 2026).", "Industrial Cinematic",
  ["SpaceX", "power plant", "natural gas", "data center", "Starbase", "Texas"], "#SpaceX #PowerPlant #DataCenter #Starbase #Texas"),
 ("s84_county_declined", "Cameron County declined a hearing on SpaceX's tax break. Starbase holds one Dec. 9",
  "SpaceX asked Cameron County for a 10-year, 100% property tax abatement. On Nov 17, commissioners voted 3-2 not to move it to a public hearing, which ends the county application at this stage but doesn't stop the project. The city of Starbase, a separate taxing unit, holds its own hearing on Dec 9.",
  "Sources: MyRGV (Nov 17, 2026); Starbase public notice; Newsweek (Nov 2026).", "Unanswered Questions",
  ["Cameron County", "SpaceX", "tax abatement", "Starbase", "data center", "Texas"], "#CameronCounty #SpaceX #Starbase #TaxBreak #Texas"),
 ("s85_water_220m", "SpaceX's up to $220M for Brownsville water doesn't buy it any water",
  "In exchange for Brownsville removing about 444 acres from its city limits, SpaceX agreed to fund up to $220 million for water projects: $40 million into escrow, then six quarterly payments of $30 million. SpaceX's representative told the commission the payments don't buy the company any water.",
  "Sources: Texas Tribune (Aug 31, 2026); KRGV; Water Tech Online.", "Rising Tide",
  ["Brownsville", "water", "SpaceX", "wastewater", "Rio Grande Valley", "Texas"], "#Brownsville #Water #SpaceX #RioGrandeValley #Texas"),
 ("s86_jobs_numbers", "SpaceX data center: ~5,500 at peak construction, 500+ permanent jobs (company)",
  "SpaceX's tax application estimates a peak of about 5,500 construction workers. SpaceX says the project has already supported more than 3,000 construction jobs and expects more than 500 permanent positions once it's running. No construction schedule has been published.",
  "Sources: tax application via MyRGV / Yahoo; KRGV; Fox 4 (Nov 2026).", "Inspired",
  ["SpaceX", "jobs", "construction", "data center", "Brownsville", "Texas"], "#SpaceX #Jobs #Construction #Brownsville #Texas"),
 ("s87_brownsville_444", "Brownsville gave up 444 acres near its port. Here's what it got",
  "In late August, Brownsville's city commission removed about 444 acres near the port from its city limits and extraterritorial jurisdiction; Starbase annexed the tract in September. SpaceX agreed to fund up to $220 million for Brownsville water and wastewater projects.",
  "Sources: Texas Tribune (Aug 31, 2026); KRGV; Water Tech Online.", "Deliberate Thought",
  ["Brownsville", "annexation", "SpaceX", "Starbase", "Port of Brownsville", "Texas"], "#Brownsville #Starbase #SpaceX #RealEstate #Texas"),
 ("s88_permit_hold", "Texas put data center permits on hold, then resumed. SpaceX's came Nov. 16",
  "Texas held data center air permits during a grid review this fall, then resumed permitting. SpaceX's gas turbine plant for its Starbase data center received its air permit on Nov 16; a larger fuel-cell application is pending. Governor-elect Gina Hinojosa, who takes office in January, has pledged a moratorium on new data center approvals.",
  "Sources: MyRGV (Nov 18, 2026); KSAT; ABC13; U.S. News (Nov 2026).", "Crusade - Heavy Industry",
  ["Texas", "data centers", "air permit", "TCEQ", "SpaceX", "Starbase"], "#Texas #DataCenters #SpaceX #Starbase #Permits"),
 ("s89_13_8b_taxable", "$13.8B in taxable value: who decides how much gets taxed?",
  "SpaceX's application puts the data center and power plant at about $13.8 billion in taxable value. Each taxing unit decides on its own abatement: Cameron County declined to schedule a hearing on Nov 17, and a Starbase abatement would cover only Starbase's city taxes.",
  "Sources: tax application via MyRGV; MyRGV (Nov 17, 2026); Texas Tax Code Ch. 312.", "Unanswered Questions",
  ["property tax", "tax abatement", "Cameron County", "Starbase", "SpaceX", "Texas"], "#PropertyTax #CameronCounty #Starbase #SpaceX #Texas"),
 ("s90_governor_pause", "Texas's governor-elect pledged a pause on new data center approvals",
  "Governor-elect Gina Hinojosa, who takes office in January, has pledged a moratorium on new data center approvals until the Legislature passes new protections. One report says it wouldn't apply to projects already under construction, and energy analysts question how much a governor can do alone.",
  "Sources: ABC13; KSAT / Texas Tribune; U.S. News (Nov 4, 2026).", "Deliberate Thought",
  ["Texas", "data centers", "Gina Hinojosa", "governor", "SpaceX", "Starbase"], "#Texas #DataCenters #Hinojosa #Starbase #RioGrandeValley"),
 ("s91_boca_chica_timeline", "Building or renting near Boca Chica Blvd? SpaceX data center dates to watch",
  "Dates to watch: the Starbase hearing on Dec 9, the state's decision on the fuel-cell air permit, any state action on data centers after the new governor takes office in January, and the first sign the power plant or computing halls are running. The tax application estimates ~5,500 peak construction workers; no construction schedule has been published.",
  "Sources: tax application via MyRGV; Starbase public notice; ABC13 (Nov 2026).", "Rising Tide",
  ["Boca Chica Boulevard", "Brownsville", "rentals", "SpaceX", "construction", "Texas"], "#Brownsville #RealEstate #SpaceX #Starbase #Texas"),
 ("s92_done_undecided", "SpaceX's Starbase data center: what's done and what's still undecided",
  "Done: the land deal with Brownsville, up to $220 million in water funding and the air permit for gas turbines. Not yet: a fuel-cell air permit (filed Nov 13, reported by Bloomberg), the city tax break (hearing Dec 9), the state's next move on data centers, and the start of operations.",
  "Sources: Texas Tribune; MyRGV; KRGV; Newsweek (Nov 2026).", "Industrial Cinematic",
  ["SpaceX", "Starbase", "data center", "Brownsville", "Cameron County", "Texas"], "#SpaceX #Starbase #DataCenter #CameronCounty #Texas"),
]
out = []
for n, title, body, src, track, tags, hashtags in S:
    if n not in SLOTS: continue
    when = SLOTS[n]
    if n in ("s82_dec9_hearing", "s84_county_declined", "s91_boca_chica_timeline", "s92_done_undecided"):
        assert when < "2026-12-09T18:00:00", f"{n} mentions the Dec 9 hearing: must post before it"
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
json.dump(out, open("publish/ep10_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep10_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep10_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep10_shorts.json deleted"); raise SystemExit(1)
