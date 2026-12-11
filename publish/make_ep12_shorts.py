"""Writes Metricool payloads for the 12 Episode 12 Shorts (s105-s116, South Padre Island). Captions from claims.md (Ep12, Nov 30).
Usage: python3 publish/make_ep12_shorts.py <ep12_youtube_url> <slots.json> [r2_day]
slots.json: {"s105_spi_191m": "2026-12-06T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-11-30"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Aerials and 3D flyover over USGS imagery."
S = [
 ("s105_spi_191m", "South Padre Island room receipts: about $191M through September, up nearly 22%",
  "South Padre Island lodging receipts reached about $191 million from January through September 2026, up nearly 22% from a year earlier, according to Texas Comptroller data analyzed by the RGV Business Journal. Island visitors often chose short-term rentals over hotels, and stays under 30 days pay 17% in hotel taxes.",
  "Sources: RGV Business Journal (Nov 6 and Aug 17, 2026); City of South Padre Island.", "Dreamer",
  ["South Padre Island", "hotel occupancy tax", "short-term rentals", "tourism", "Cameron County", "Texas"], "#SouthPadreIsland #Tourism #ShortTermRentals #RioGrandeValley #Texas"),
 ("s106_str_rules", "SPI rental owners: 3 convictions in a year could suspend a rental license",
  "Under the ordinance South Padre Island approved in February, an owner convicted on three citations within a year could have the short-term rental license suspended, KRGV reported; the city council has the final say. Critics said it holds owners responsible for guests' behavior.",
  "Sources: KRGV; Port Isabel-South Padre Press (Feb 2026); Avalara MyLodgeTax (Feb 2026).", "Deliberate Thought",
  ["South Padre Island", "short-term rentals", "Airbnb", "Vrbo", "rental ordinance", "Texas"], "#SouthPadreIsland #ShortTermRentals #Airbnb #RealEstate #Texas"),
 ("s107_hot_17", "Short-term rentals on South Padre Island pay 17% in hotel taxes. The breakdown",
  "Stays of less than 30 days on South Padre Island pay hotel occupancy tax: 8.5% to the city plus a 2% city venue tax, a 0.5% county venue tax and 6% to the state, 17% in total. Through September, island lodging receipts were up nearly 22% from a year earlier.",
  "Sources: City of South Padre Island (Hotel Occupancy Tax); RGV Business Journal (Nov 6, 2026).", "Inspired",
  ["South Padre Island", "hotel occupancy tax", "short-term rentals", "Airbnb", "Cameron County", "Texas"], "#SouthPadreIsland #ShortTermRentals #HotelTax #RealEstate #Texas"),
 ("s108_new_mayor", "South Padre Island elected former mayor Barry Patel on Nov. 3. His stated priorities",
  "On Nov 3, South Padre Island voters elected Barry Patel, mayor from 2013 to 2016, with about two-thirds of the vote over incumbent Patrick McNulty, according to unofficial results. Patel has named city spending, oversight and island infrastructure as early priorities, and says he wants to balance tourism growth with the needs of year-round residents.",
  "Sources: MyRGV (Nov 5, 2026); Port Isabel-South Padre Press (Nov 5, 2026).", "Rising Tide",
  ["South Padre Island", "mayor", "Barry Patel", "election", "Cameron County", "Texas"], "#SouthPadreIsland #Election #CameronCounty #RioGrandeValley #Texas"),
 ("s109_causeway", "SPI's second causeway: ~$750M in TxDOT's draft plan; construction not expected before 2029",
  "TxDOT is studying a second causeway along future State Highway 104, landing on the island about a mile north of County Beach Access 5. TxDOT's draft ten-year plan lists it at about $750 million (earlier TxDOT estimates ran up to $1 billion); its timeline lists a public hearing on its updated environmental study for late 2026 or 2027, and MyRGV reported construction isn't expected to start before 2029.",
  "Sources: TxDOT fact sheet and exhibits (Nov 2025); Port Isabel-South Padre Press (Jul 9, 2026); MyRGV; KRGV.", "Industrial Cinematic",
  ["South Padre Island", "second causeway", "TxDOT", "SH 104", "Port Isabel", "Texas"], "#SouthPadreIsland #TxDOT #Causeway #Infrastructure #Texas"),
 ("s110_desal", "A $1B seawater desalination plant is planned on South Padre Island. Not permitted yet",
  "RGV Desal, a joint venture of US Desalination and IDE Technologies, has secured land on the north end of South Padre Island for a privately funded seawater plant of about $1 billion: 50 million gallons a day, expandable to 100. The company would own it and sell water to utilities; in summer 2026 reports it was still preparing its state permit applications.",
  "Sources: RGV Business Journal (Jun 24, 2026); MyRGV (Jun 25 and Aug 11, 2026); TWIA (2026); TxDOT.", "Unanswered Questions",
  ["desalination", "South Padre Island", "RGV Desal", "water", "Rio Grande Valley", "Texas"], "#Desalination #Water #SouthPadreIsland #RioGrandeValley #Texas"),
 ("s111_convention", "South Padre Island convention center expansion: still undecided, and the county owns the land",
  "Cameron County owns the land under the South Padre Island Convention Center. In June 2025, county commissioners turned down the city's expansion request over bird habitat; a revised design builds up instead of out, at up to about $98 million with every element. In April, the city council voted 4-2 to keep exploring options, including other land.",
  "Sources: MyRGV (Jun 20, 2025); KRGV; Port Isabel-South Padre Press (Apr 23, 2026).", "Unanswered Questions",
  ["South Padre Island", "convention center", "Cameron County", "tourism", "birding", "Texas"], "#SouthPadreIsland #ConventionCenter #CameronCounty #Tourism #Texas"),
 ("s112_78_acres", "About 78 acres on South Padre Island's north end were rezoned for resort use",
  "Cameron County rezoned about 78 acres north of Beach Access No. 6 from single-family to resort use. The owner, Michael Klement, who operates the island's Holiday Inn Express, is weighing a multistory hotel or connected townhomes; the RGV Business Journal reported no timeline or budget for either option.",
  "Sources: RGV Business Journal (Aug 11, 2026); Cameron County Commissioners Court.", "Inspired",
  ["South Padre Island", "rezoning", "hotel", "townhomes", "Cameron County", "Texas"], "#SouthPadreIsland #RealEstate #Development #CameronCounty #Texas"),
 ("s113_twia", "TWIA windstorm rates: flat for 2026, but dwelling coverage rose on renewals",
  "The Texas Windstorm Insurance Association kept its rates flat for 2026 policies, and its board directed a 0% rate filing for 2027. Residential policies renewing on or after Sep 1, 2026 get an automatic increase of about 3% in dwelling coverage, which can raise the premium.",
  "Source: Texas Windstorm Insurance Association (2026).", "Deliberate Thought",
  ["TWIA", "windstorm insurance", "South Padre Island", "coastal insurance", "lenders", "Texas"], "#TWIA #Insurance #SouthPadreIsland #RealEstate #Texas"),
 ("s114_valley_347m", "Valley lodging receipts: about $347M through September. South Padre Island: about $191M",
  "Rio Grande Valley lodging receipts reached about $347 million from January through September 2026, up from about $307 million a year earlier, according to Texas Comptroller data analyzed by the RGV Business Journal. South Padre Island accounted for about $191 million of that.",
  "Source: RGV Business Journal (Nov 6, 2026), Texas Comptroller data.", "Rising Tide",
  ["Rio Grande Valley", "hotel occupancy tax", "tourism", "South Padre Island", "McAllen", "Texas"], "#RioGrandeValley #Tourism #SouthPadreIsland #Hotels #Texas"),
 ("s115_build_spi", "Building on South Padre Island? Near-term work vs. projects still years away",
  "On South Padre Island, the near-term work is the visitor economy: rentals, hotels and repairs. The second causeway is in TxDOT's environmental study, and the RGV Desal plant was still preparing its state permits in summer reports; both are years from construction.",
  "Sources: TxDOT (Nov 2025); Port Isabel-South Padre Press (Jul 9, 2026); RGV Business Journal (Jun 24, 2026); MyRGV.", "Industrial Cinematic",
  ["South Padre Island", "construction", "builders", "second causeway", "desalination", "Texas"], "#SouthPadreIsland #Construction #Builders #RealEstate #Texas"),
 ("s116_growing_paper", "South Padre Island: what's growing and what's still undecided",
  "Growing: island lodging receipts, about $191 million through September, up nearly 22%. Tighter: short-term rental rules. New: voters elected former mayor Barry Patel on Nov 3. Still on paper: the second causeway, the RGV Desal plant and the convention center expansion.",
  "Sources: RGV Business Journal (Nov 6, 2026); KRGV; MyRGV; TxDOT; Port Isabel-South Padre Press.", "Dreamer",
  ["South Padre Island", "real estate", "tourism", "Cameron County", "Rio Grande Valley", "Texas"], "#SouthPadreIsland #RealEstate #RioGrandeValley #CameronCounty #Texas"),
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
QUESTIONS = {   # owner Dec 8: caption question before the YouTube link (added Dec 10 for the queued Ep12 Shorts)
 "s105_spi_191m": "Do you work on the island, or rent there? Are you seeing more visitors this year? Tell us below.",
 "s107_hot_17": "Rent out or book short-term stays on the island? Did the taxes surprise you? Tell us below.",
 "s108_new_mayor": "What should South Padre's new mayor fix first? Tell us below.",
 "s111_convention": "Should South Padre expand its convention center? Tell us below.",
 "s112_78_acres": "Hotel or townhomes: what would you rather see on the north end? Tell us below.",
 "s114_valley_347m": "Where do your out-of-town guests stay when they visit the Valley? Tell us below.",
 "s115_build_spi": "Building on the island? What's the hardest step? Tell us below.",
 "s116_growing_paper": "Is South Padre growing for year-round residents, or mostly for visitors? Tell us below.",
}
out = post_rules.apply(out, globals().get("QUESTIONS"))   # owner Dec 8: hook first, TikTok AI toggle off, IG/TikTok slots, questions
json.dump(out, open("publish/ep12_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep12_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep12_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep12_shorts.json deleted"); raise SystemExit(1)
