"""Writes Metricool payloads for the extra Shorts (s69-s80, 12:20 and 16:20 slots). Captions come from each episode's
claims.md. Usage: python3 publish/make_extra_shorts.py <ep7_youtube_url> <ep8_youtube_url> <ep9_youtube_url> [--only ep7,ep8]"""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINKS = {"ep7": sys.argv[1], "ep8": sys.argv[2], "ep9": sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else ""}
ONLY = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else ["ep7", "ep8", "ep9"]
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = "2026-11-29"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
S = [
 ("ep7","s69_lng_7500_to_700","2026-12-02T12:20:00","Rio Grande LNG: about 7,500 to build it, about 700 to run it",
  "Rio Grande LNG was approved for a peak of about 7,500 construction workers, but NextDecade expects about 700 permanent jobs once the plant runs. Rentals and services built around construction crews should plan for the drop.",
  "Sources: FERC (Apr 2026); NextDecade; Defense News and USNI News (Jul 2026).","Industrial Cinematic",["Rio Grande LNG","jobs","Brownsville","construction","Rio Grande Valley","Texas"],"#RioGrandeLNG #Brownsville #Jobs #RioGrandeValley #Texas"),
 ("ep7","s70_screwworm_ranches","2026-12-02T16:20:00","Screwworm reached Hidalgo and Cameron County cattle in November",
  "Federal and state officials confirmed New World screwworm in cattle in Hidalgo County on Nov 18 and in Cameron County about a week later. Both counties are now in a state infested zone, along with Kenedy and Willacy, where animals can't be moved out without state authorization. About a dozen cases have been confirmed across the Valley, most of them in Starr County. For ranch land and its lenders, that's a new line on the risk list.",
  "Sources: USDA and Texas Animal Health Commission via KRGV (Nov 18 and 24, 2026); MyRGV (Nov 25, 2026); RGV Business Journal (Nov 24 and 26, 2026).","Unanswered Questions",["screwworm","cattle","ranch land","Hidalgo County","Cameron County","Texas"],"#Screwworm #Ranching #HidalgoCounty #CameronCounty #RioGrandeValley"),
 ("ep7","s71_sales_tax_up","2026-12-03T12:20:00","Valley sales tax up about 6% while jobs slipped",
  "Valley cities collected about 6.2% more sales tax over the year through October (Comptroller data, which lags actual sales by about two months), even as Rio Grande Valley employment fell at an annualized 0.6% in the third quarter.",
  "Sources: Texas Comptroller via RGV Business Journal (Nov 25, 2026); Federal Reserve Bank of Dallas (Q3 2026).","Rising Tide",["sales tax","jobs","McAllen","Brownsville","Rio Grande Valley","Texas"],"#SalesTax #Jobs #McAllen #RioGrandeValley #Texas"),
 ("ep8","s73_pharr_fast_lanes","2026-12-03T16:20:00","Pharr bridge: fast lanes since March, truck park expected in 2027",
  "Pre-cleared cargo has had its own lanes at the Pharr International Bridge since March 2, and a 20-acre truck park with about 300 spaces is expected to open in early 2027. The bridge's second structure doubled it to eight lanes this fall.",
  "Sources: Rio Grande Guardian (Luis Bazan interview, 2026); Texas Border Business; RGV Business Journal (Oct 8, 2026).","Inspired",["Pharr International Bridge","trucks","trade","FAST lanes","Rio Grande Valley","Texas"],"#Pharr #Trade #Trucking #RioGrandeValley #Texas"),
 ("ep8","s74_reynosa_2500_jobs","2026-12-04T12:20:00","Reynosa lost about 2,500 maquila jobs. One AI power company still plans to expand",
  "Reynosa lost about 2,500 maquila jobs early this year as U.S. demand for e-commerce goods and auto parts slowed, even as more than 550,000 sq ft was leased in Reynosa and Matamoros in the year to mid-2026. Vertiv, which builds power equipment for AI data centers, announced a $150 million Reynosa expansion in July with about 1,000 jobs planned.",
  "Sources: RGV Business Journal (Mar 4, Jun 22 and Jul 5, 2026); Mexico News Daily.","Unanswered Questions",["Reynosa","maquilas","Vertiv","jobs","manufacturing","Mexico"],"#Reynosa #Maquilas #Vertiv #Manufacturing #RioGrandeValley"),
 ("ep7","s72_41b_how_far","2026-12-04T16:20:00","$41B in four Cameron County projects: how far along is each?",
  "Cameron County counts more than $41 billion in four projects: Rio Grande LNG (under construction; first LNG expected Q2 2027), Texas LNG (final investment decision still pending), SpaceX's Starbase operations and Saronic's Port Alpha shipyard (ceremonial groundbreaking Sept. 30, 2026; abatement phases from 2029).",
  "Sources: RGV Business Journal (Oct 3, 2026); NextDecade (Oct 2026); Texas Tribune / KSAT (Jun 2026); Naval News (Oct 2026).","Crusade - Heavy Industry",["Cameron County","Rio Grande LNG","Texas LNG","Saronic","Starbase","Texas"],"#CameronCounty #LNG #Saronic #Starbase #Texas"),
 ("ep8","s75_pharr_384_acres","2026-12-05T12:20:00","Pharr wants 384 more acres in its tax zone. Final vote due by end of December",
  "Pharr is moving to add 384 acres near its international bridge to its tax increment reinvestment zone. The city commission approved it on first reading Nov. 2, and the second reading is back on its agenda; final adoption is slated by the end of December. Elsewhere in the Valley, Bettcher is investing $3 million in Mission with about 50 new jobs, and the Port of Harlingen has launched a $12.5 million infrastructure push.",
  "Sources: RGV Business Journal (Nov 23, Apr 30 and Jun 28, 2026); Pharr City Commission (Nov 2, 2026).","Rising Tide",["Pharr","TIRZ","industrial land","international bridge","Rio Grande Valley","Texas"],"#Pharr #RealEstate #IndustrialLand #RioGrandeValley #Texas"),
 ("ep8","s76_ten_year_or_one","2026-12-05T16:20:00","Trade deal: 10 years with reviews, or a 1-year clock?",
  "On July 1, the U.S. declined to renew the USMCA for the long term, so the deal now gets a review every year. Mexico's economy secretary has described it as a ten-year deal with an annual review. For anyone signing a long lease or loan on the border, that gap is the risk.",
  "Sources: Rio Times (Oct 2026); RGV Business Journal (Jul 1, 2026); White & Case.","Deliberate Thought",["USMCA","trade deal","Mexico","border","Rio Grande Valley","Texas"],"#USMCA #Trade #Mexico #RioGrandeValley #Texas"),
 ("ep9","s77_trains_4_5_paid","2026-12-06T12:20:00","Rio Grande LNG: two more trains already paid for",
  "Rio Grande LNG's Trains 4 and 5 reached final investment decisions on Sep 9 and Oct 16, 2025, about $6.7 billion each, with completion expected in 2030 and 2031. That keeps construction crews at the site for years after the first train is expected to start producing in 2027.",
  "Sources: NextDecade (SEC filing); Rigzone (Oct 17, 2025).","Industrial Cinematic",["Rio Grande LNG","NextDecade","LNG","Brownsville","construction","Texas"],"#RioGrandeLNG #LNG #Brownsville #Construction #Texas"),
 ("ep9","s78_point_isabel_isd","2026-12-06T16:20:00","The Point Isabel school district said no to tax breaks for both LNG projects",
  "Point Isabel ISD turned down a school tax deal for Rio Grande LNG in 2016 and rejected a $160 million tax break for Texas LNG in March 2026. Cameron County approved its own abatements for both projects.",
  "Sources: Inside Climate News (Mar 3, 2026); KRGV; Texas Public Radio.","Deliberate Thought",["Point Isabel ISD","LNG","tax abatement","Port Isabel","Cameron County","Texas"],"#PortIsabel #LNG #TaxBreaks #CameronCounty #Texas"),
 ("ep9","s79_coastal_opposition","2026-12-07T12:20:00","Port Isabel and South Padre Island have opposed LNG since 2015",
  "Port Isabel, South Padre Island and the Laguna Madre Water District have passed resolutions against the LNG projects since 2015, and Texas LNG says prolonged litigation has stretched its timeline.",
  "Sources: Pulitzer Center / Texas Standard; MyRGV (Nov 20, 2026).","Unanswered Questions",["Port Isabel","South Padre Island","LNG","Laguna Madre","Cameron County","Texas"],"#PortIsabel #SouthPadreIsland #LNG #RioGrandeValley #Texas"),
 ("ep9","s80_refinery_same_owners","2026-12-07T16:20:00","Brownsville's announced refinery: same owners, new name",
  "America First Refining shares ownership with Element Fuels, which spent years trying to build a refinery at the Port of Brownsville. It took over the project in December 2025, and as of October the company said Morgan Stanley was still raising its money.",
  "Sources: Inside Climate News (Mar 12, 2026); Reuters via Energy Connects (Oct 2026); BIC Magazine (Nov 2026).","Crusade - Heavy Industry",["America First Refining","Element Fuels","refinery","Port of Brownsville","Brownsville","Texas"],"#Refinery #Brownsville #PortOfBrownsville #Oil #Texas"),
]
S = [s for s in S if s[0] in ONLY]
out = []
for ep, n, when, title, body, src, track, tags, hashtags in S:
    assert len(title) <= 100, title
    text = f"{trust_line.TRUST_SHORT}\n\n{body}\n\nWatch the full breakdown on YouTube: {LINKS[ep]}\n\n{src} {MUS.format(track)} {TAIL}\n\n{hashtags}"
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
json.dump(out, open("publish/extra_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out), "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable if "sys" in dir() else "python3", "pipeline/headline_check.py", "--payload", "publish/extra_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/extra_shorts.json"); print("HEADLINE CHECK FAILED: publish/extra_shorts.json deleted; fix the titles/captions or add hook:<name> headline-ok rows"); raise SystemExit(1)
