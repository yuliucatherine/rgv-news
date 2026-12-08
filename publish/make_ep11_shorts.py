"""Writes Metricool payloads for the 12 Episode 11 Shorts (s93-s104, Saronic Port Alpha). Captions from claims.md (Nov 30).
Usage: python3 publish/make_ep11_shorts.py <ep11_youtube_url> <slots.json>   (slots: {"s93_...": "2026-12-05T18:20:00", ...})
Media on R2 under shorts/2026-11-30 and covers/2026-11-30."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = "2026-11-30"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Aerials and 3D flyover over USGS imagery (Saronic's leased parcel not marked)."
S = [
 ("s93_port_alpha_started", "Saronic's Port Alpha shipyard in Brownsville: what has actually started",
  "Saronic held a ceremonial groundbreaking for Port Alpha at the Port of Brownsville on Sept 30, 2026. A JE Dunn-Alberici joint venture is building the first phases, and the company expects operations to begin as soon as 2028.",
  "Sources: JE Dunn / Alberici (Oct 6, 2026); Port of Brownsville; BTX Today.", "Industrial Cinematic",
  ["Saronic", "Port Alpha", "shipyard", "Port of Brownsville", "Brownsville", "Texas"], "#Saronic #PortAlpha #Brownsville #Shipbuilding #Texas"),
 ("s94_10000_jobs_breakdown", "Up to 10,000 shipyard jobs over a decade: how the number breaks down",
  "Saronic estimates up to 10,000 direct jobs at Port Alpha over about a decade, in welding, machining, fabrication, robotics, software and naval architecture. It's a company estimate and a ceiling, not a count. In September, its job board listed 15 Brownsville openings, mostly engineering.",
  "Sources: Defense News (Jul 17, 2026); RGV Business Journal (Sep 22, 2026); BTX Today.", "Inspired",
  ["Saronic", "jobs", "shipyard", "Brownsville", "Port Alpha", "Texas"], "#Saronic #Jobs #Brownsville #PortAlpha #Texas"),
 ("s95_15_openings", "Saronic listed 15 Brownsville openings in September. Most were engineers",
  "In September, Saronic's job board listed 15 openings in Brownsville, mostly engineering roles; Brownsville's mayor has said initial hiring could begin with about 250 positions. The Greater Brownsville EDC has committed $10 million to workforce training aimed at these jobs.",
  "Sources: RGV Business Journal (Sep 22, 2026); BTX Today; City of Brownsville (Jul 2026).", "Rising Tide",
  ["Saronic", "hiring", "engineers", "Brownsville", "workforce", "Texas"], "#Saronic #Hiring #Brownsville #Jobs #Texas"),
 ("s96_835_acres", "Port Alpha: 835 acres at the Port of Brownsville, room for nearly 4,400",
  "Saronic's Port Alpha starts on 835 acres at the Port of Brownsville, with room to expand to nearly 4,400 acres; the land is leased from the port. The governor's office put the capital investment at about $3.25 billion.",
  "Sources: USNI News (Jul 16, 2026); Office of the Governor; Baker Botts.", "Deliberate Thought",
  ["Port of Brownsville", "Saronic", "Port Alpha", "industrial land", "Brownsville", "Texas"], "#PortOfBrownsville #Saronic #RealEstate #Brownsville #Texas"),
 ("s97_80m_grant", "An $80M state grant for Brownsville's shipyard is performance-based",
  "The state awarded Saronic an $80 million Texas Enterprise Fund grant, which is performance-based. The Texas Tribune reported that the incentives depend on filling 35% of the yard's jobs with local residents, and that the tax break shrinks if the company misses its local hiring targets.",
  "Sources: Office of the Governor (Jul 16, 2026); Defense News citing Texas Tribune.", "Unanswered Questions",
  ["Texas Enterprise Fund", "Saronic", "incentives", "Brownsville", "shipyard", "Texas"], "#Saronic #Incentives #Brownsville #Texas #Shipbuilding"),
 ("s98_35_percent_local", "35% local hires or the tax break shrinks, Texas Tribune reports",
  "The Texas Tribune reported that Saronic's incentive agreement depends on filling 35% of Port Alpha's jobs with local residents, and that the tax break shrinks if it misses its local hiring targets. Cameron County approved a 95% abatement in June, valued at about $211 million.",
  "Sources: Defense News (Jul 17, 2026) citing Texas Tribune; ValleyCentral; Texas Tribune / KSAT (Jun 2026).", "Deliberate Thought",
  ["local hiring", "Saronic", "tax abatement", "Cameron County", "Brownsville", "Texas"], "#Saronic #LocalJobs #CameronCounty #Brownsville #Texas"),
 ("s99_95_percent_abatement", "Cameron County's 95% tax abatement for Saronic starts in 2029",
  "In June, after delaying the vote more than once, Cameron County approved a 95% property tax abatement for Saronic's shipyard, valued at about $211 million, in phases starting in 2029.",
  "Sources: ValleyCentral; Texas Tribune / KSAT (Jun 2026); RGV Business Journal (Mar 29 and Jun 2, 2026).", "Crusade - Heavy Industry",
  ["Cameron County", "tax abatement", "Saronic", "shipyard", "Brownsville", "Texas"], "#CameronCounty #TaxAbatement #Saronic #Brownsville #Texas"),
 ("s100_10m_training", "$10M for job training in Brownsville, aimed at one shipyard",
  "The Greater Brownsville Economic Development Corporation has committed $10 million to workforce training aimed at Saronic's Port Alpha jobs. Saronic estimates up to 10,000 direct jobs over about a decade; hiring has started small.",
  "Sources: City of Brownsville (Jul 2026); RGV Business Journal (Sep 22, 2026); Defense News.", "Inspired",
  ["workforce training", "Brownsville", "Saronic", "jobs", "shipyard", "Texas"], "#Brownsville #JobTraining #Saronic #Workforce #Texas"),
 ("s101_ops_2028", "Brownsville's new shipyard targets operations as soon as 2028",
  "Saronic held a ceremonial groundbreaking on Sept 30, 2026, a JE Dunn-Alberici joint venture is building the first phases, and the company has said it expects operations to begin as soon as 2028.",
  "Sources: JE Dunn / Alberici (Oct 6, 2026); BTX Today; Port of Brownsville.", "Industrial Cinematic",
  ["Saronic", "Port Alpha", "timeline", "Brownsville", "shipyard", "Texas"], "#Saronic #PortAlpha #Brownsville #Texas #Shipbuilding"),
 ("s102_850_ft_ships", "Ships up to 850 feet, built in Brownsville: the Port Alpha plan",
  "Saronic's Port Alpha is designed to build vessels up to 850 feet long. It starts on 835 acres at the Port of Brownsville, announced on July 16, 2026, with operations targeted for as soon as 2028.",
  "Sources: Office of the Governor; USNI News (Jul 16, 2026); JE Dunn / Alberici.", "Rising Tide",
  ["Saronic", "shipbuilding", "Port Alpha", "Port of Brownsville", "Brownsville", "Texas"], "#Shipbuilding #Saronic #PortAlpha #Brownsville #Texas"),
 ("s103_renting_near_port", "Renting near the Port of Brownsville? What shipyard hiring looks like so far",
  "Saronic's hiring has started small: 15 Brownsville openings in September, mostly engineering. Operations are targeted for as soon as 2028 and the jobs estimate runs over a decade, so housing demand will track actual hiring. The city says it's preparing for more demand for housing and roads.",
  "Sources: RGV Business Journal (Sep 22, 2026); KRGV (Sep 30, 2026); BTX Today.", "Unanswered Questions",
  ["rentals", "Brownsville", "Saronic", "housing", "Port of Brownsville", "Texas"], "#Brownsville #RealEstate #Rentals #Saronic #Texas"),
 ("s104_done_ahead", "Saronic's Port Alpha shipyard: what's done and what's still ahead",
  "Done: the site at the Port of Brownsville, the state and county incentives, and the Sept 30 groundbreaking. Ahead: the hiring ramp, the local hiring targets and the start of operations, as soon as 2028.",
  "Sources: USNI News; Office of the Governor; JE Dunn / Alberici; RGV Business Journal (2026).", "Crusade - Heavy Industry",
  ["Saronic", "Port Alpha", "Brownsville", "shipyard", "Cameron County", "Texas"], "#Saronic #PortAlpha #Brownsville #CameronCounty #Texas"),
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
json.dump(out, open("publish/ep11_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep11_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep11_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep11_shorts.json deleted"); raise SystemExit(1)
