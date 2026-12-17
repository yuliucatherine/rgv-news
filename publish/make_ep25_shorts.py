"""Writes Metricool payloads for the 5 Episode 25 Shorts (s206-s211, CITY HALL WATCH #1; chunked). Captions from claims.md (Ep25, Dec 16).
Usage: python3 publish/make_ep25_shorts.py <ep25_youtube_url> <slots.json> [r2_day]
slots.json: {"s206_harlingen_commerce": "2026-12-19T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-16"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
MAPS = "Close-up maps over USGS imagery with Census street names (pins mark intersections, not buildings)."
PHOTO = "Photo: Old Cameron County Courthouse, Brownsville, 25or6to4, CC BY-SA 3.0, via Wikimedia Commons."
VIS = {"s206_harlingen_commerce": MAPS, "s207_brownsville_drainage": MAPS, "s208_driscoll_grant": PHOTO,
       "s209_new_mayors": MAPS, "s210_airport_heights": MAPS, "s211_what_it_means": MAPS + " " + PHOTO}
S = [
 ("s206_harlingen_commerce", "Harlingen approved a $25M plan to widen Commerce Street. Some business owners are worried",
  "Harlingen commissioners approved funding for a nearly $25 million project to widen about three miles of Commerce Street, paid mostly with federal and state money; the city's share is about 2%, roughly half a million dollars. Phase one, from East Buchanan Street to 77, adds a center turn lane, bike lanes, lighting and a drainage line to the Arroyo Colorado. The city hopes to start it in October 2027 for 18 to 24 months. A barbershop owner told KRGV he worries about walk-in traffic; the city engineer said the city will try to minimize disruption.",
  "Source: KRGV (Dec 5, 2026).", "Deliberate Thought",
  ["Harlingen", "Commerce Street", "road construction", "city commission", "Cameron County", "Texas"], "#Harlingen #CityHall #RioGrandeValley #Texas"),
 ("s207_brownsville_drainage", "Brownsville is replacing its $6.25 resaca fee with a drainage fee. Businesses could pay more",
  "Brownsville plans to replace the $6.25 monthly resaca charge on utility bills with a citywide drainage fee. Under the proposal, about 90% of homes stay at $6.25 a month, the smallest pay $3, and businesses pay $6.25 for every 3,600 square feet of roofs and pavement, raising an estimated $6.2 million to $6.6 million a year. Commissioners approved creating the drainage utility in early November; in the latest report we found (Nov. 3), the rates still needed a final vote and no start date was set.",
  "Sources: RGV Business Journal (Oct 7 and Nov 3, 2026); Rio Grande Guardian (Sept 23, 2026).", "Inspired",
  ["Brownsville", "drainage fee", "utility bill", "city commission", "flooding", "Texas"], "#Brownsville #CityHall #Drainage #RioGrandeValley #Texas"),
 ("s208_driscoll_grant", "Two Brownsville hospitals pulled back on children's care. Cameron County gives Driscoll $600K",
  "Over the past year, two Brownsville hospital systems pulled back on inpatient care for children. Cameron County approved a $600,000 grant from federal American Rescue Plan money for Driscoll Children's Hospital, and an anonymous donor matched it, for $1.2 million to expand Driscoll's Brownsville services; the money must go to inpatient pediatric care. Commissioner David Garza, who also sits on Driscoll's board, told KRGV he hopes the expansion moves forward in 12 to 18 months. We haven't seen an opening date.",
  "Sources: RGV Business Journal (Dec 2, 2026); KRGV (Dec 6, 2026).", "Dreamer",
  ["Brownsville", "Driscoll Children's Hospital", "pediatric care", "Cameron County", "health care", "Texas"], "#Brownsville #Health #CameronCounty #RioGrandeValley #Texas"),
 ("s209_new_mayors", "Mission voted out its mayor in the Dec. 12 runoff, unofficial results show",
  "In the Dec. 12 runoff, Rick Salinas beat Mission Mayor Norie Gonzalez Garza, 4,315 votes (57.2%) to 3,229, unofficial results show. In Los Fresnos, Amber Arriaga unseated Mayor Alejandro Flores, 550 to 450, and in Weslaco, Johnny Salinas Jr. won the at-large commission seat over Israel Gonzalez Jr., 942 to 703. Results are unofficial until canvassed.",
  "Sources: KRGV (Dec 12, 2026); Texas Border Business (Dec 12, 2026).", "Crusade - Heavy Industry",
  ["Mission", "Los Fresnos", "Weslaco", "runoff election", "mayor", "Texas"], "#Mission #LosFresnos #Weslaco #CityHall #Texas"),
 ("s210_airport_heights", "Brownsville put its airport building-height rules on hold until at least February",
  "On Dec. 8, Brownsville commissioners tabled updates to the overlay district around Brownsville South Padre Island International Airport, covering building heights, compatible land uses and aviation hazards, so residents can learn more first. Airport staff said that outside the runway protection zone you could still build up to about 100 feet; the city says the rules wouldn't change zoning, add a property tax or automatically take land. Outreach runs through Feb. 2, a forum is planned for January, and no vote comes before February.",
  "Source: Texas Border Business (Dec 9, 2026).", "Unanswered Questions",
  ["Brownsville", "airport", "zoning", "building heights", "city commission", "Texas"], "#Brownsville #CityHall #RealEstate #RioGrandeValley #Texas"),
 ("s211_what_it_means", "Harlingen streets, Brownsville fees, new mayors: what Valley city hall decisions mean for you",
  "Residents: in Brownsville, watch your utility bill for the drainage fee once rates are set; in Harlingen, plan for construction on Commerce Street once work begins. Families in Cameron County: children's hospital care in Brownsville is changing, so ask your child's doctor where they would be admitted. Business owners and investors: a drainage fee based on paved area, height rules near the airport and new leaders in Mission and Los Fresnos can change what you can build and what it costs.",
  "Sources: KRGV; RGV Business Journal; Texas Border Business (Oct-Dec 2026).", "Industrial Cinematic",
  ["city hall", "Brownsville", "Harlingen", "Mission", "real estate", "Texas"], "#CityHall #RealEstate #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s206_harlingen_commerce": "Do you shop or work on Commerce Street? Would the construction keep you away? Tell us below.",
 "s207_brownsville_drainage": "Is a fee based on paved area a fair way to pay for drainage? Tell us below.",
 "s208_driscoll_grant": "Parents: where does your child get hospital care? Tell us below.",
 "s209_new_mayors": "What should the new mayors fix first? Tell us below.",
 "s210_airport_heights": "Live or build near the Brownsville airport? What do you think of the rules? Tell us below.",
 "s211_what_it_means": "Which local decision affects you most? Tell us below."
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
json.dump(out, open("publish/ep25_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep25_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep25_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep25_shorts.json deleted"); raise SystemExit(1)
