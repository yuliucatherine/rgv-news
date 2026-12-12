"""Writes Metricool payloads for the 12 Episode 13 Shorts (s117-s128, Valley trucking). Captions from claims.md (Ep13, Nov 30).
Usage: python3 publish/make_ep13_shorts.py <ep13_youtube_url> <slots.json> [r2_day]
slots.json: {"s117_two_carriers_ch11": "2026-12-07T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-11-30"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Aerials and 3D flyover over USGS imagery (company locations not shown)."
S = [
 ("s117_two_carriers_ch11", "2 Valley trucking companies filed for Chapter 11 in recent months. What the filings show",
  "Two Rio Grande Valley trucking companies filed for Chapter 11 bankruptcy protection in recent months: Hidalgo-based Xoco Transport and McAllen's American Petroleum Carriers. Three more carriers filed in Laredo, and FreightWaves counted at least 16 trucking and transportation bankruptcies nationwide from late August to Sept. 21.",
  "Sources: RGV Business Journal (Nov 23, 2026); Trucking Dive (Sep 2026); FreightWaves (Sep 2026).", "Industrial Cinematic",
  ["trucking", "bankruptcy", "Chapter 11", "Rio Grande Valley", "McAllen", "Texas"], "#Trucking #Bankruptcy #RioGrandeValley #McAllen #Texas"),
 ("s118_revenue_drop", "One Valley carrier's revenue fell from $15.4M to $11.3M in a year. It's in Chapter 11",
  "Hidalgo-based Xoco Transport filed for Chapter 11 on Sept. 16. Its petition lists about $2.2 million in assets and $3.3 million in liabilities, with revenue down from about $15.4 million in 2024 to $11.3 million in 2025. The company told Trucking Dive it is still operating.",
  "Sources: Trucking Dive (Sep 2026); RGV Business Journal (Mar 7, 2026).", "Unanswered Questions",
  ["trucking", "Chapter 11", "Hidalgo", "freight", "Rio Grande Valley", "Texas"], "#Trucking #Chapter11 #Hidalgo #RioGrandeValley #Texas"),
 ("s119_ch11_not_shutdown", "Chapter 11 isn't a shutdown. What it means when a Valley trucking company files",
  "Chapter 11 is a reorganization: a carrier can keep operating while it restructures, and the bankruptcy code also lets it reject leases. Xoco Transport told Trucking Dive it is still operating. In Laredo, two of three recent trucking filings were Chapter 7 liquidations.",
  "Sources: Trucking Dive (Sep 2026); RGV Business Journal (Nov 23, 2026); 11 U.S.C. section 365.", "Deliberate Thought",
  ["Chapter 11", "Chapter 7", "trucking", "bankruptcy", "Rio Grande Valley", "Texas"], "#Chapter11 #Trucking #Bankruptcy #RioGrandeValley #Texas"),
 ("s120_diesel_record", "Texas diesel hit a record near $6 a gallon. The governor declared a statewide disaster",
  "Texas diesel hit a record near $6 a gallon in late September. On Sept. 28, Gov. Abbott declared a statewide disaster that lets truckers use dyed diesel on Texas roads for 30 days; the fuel tax still applies. By the week of Nov. 30, the national average had fallen to about $5.47, according to the EIA.",
  "Sources: Fox 4; Texas Tribune (Sep 28, 2026); KERA (Sep 29, 2026); EIA (Nov 30, 2026).", "Crusade - Heavy Industry",
  ["diesel prices", "Texas", "trucking", "fuel", "Rio Grande Valley", "freight"], "#Diesel #Trucking #Texas #Freight #RioGrandeValley"),
 ("s121_english_rule", "Truck drivers and English proficiency rules: how they work near the border",
  "Federal inspectors can place truck drivers out of service if they can't meet English proficiency standards. A border-zone exception first let drivers there continue with a citation; federal guidance in April 2026 narrowed it. A proposed rule from August is not final yet.",
  "Sources: Truck News (Feb 2026); Overdrive (2026); FMCSA proposed rule (Aug 10, 2026).", "Deliberate Thought",
  ["truck drivers", "English proficiency", "FMCSA", "border", "Rio Grande Valley", "Texas"], "#Trucking #FMCSA #Border #RioGrandeValley #Texas"),
 ("s122_cdl_english_only", "Since June 1, Texas gives CDL knowledge tests only in English",
  "Since June 1, 2026, Texas DPS gives commercial driver's license and learner permit knowledge tests only in English; the Spanish option was removed and interpreters aren't allowed. DPS says the change aligns with federal English proficiency requirements.",
  "Sources: Texas DPS; Texas Tribune; KBTX (Jun 1, 2026).", "Inspired",
  ["CDL", "Texas DPS", "truck drivers", "English", "Rio Grande Valley", "Texas"], "#CDL #Trucking #TexasDPS #RioGrandeValley #Texas"),
 ("s123_visas_cabotage", "Mexican truck drivers' visas revoked for domestic hauls. The rule",
  "B-1 visas let Mexican drivers haul international loads, not domestic ones inside the U.S. (cabotage). Border officers have revoked visas of drivers found doing domestic hauls; reported counts range from hundreds to thousands. In June, an Uber Freight executive said drivers had left the market amid a capacity shortage tied to visa and English rules.",
  "Sources: Transport Topics; Overdrive; FreightWaves (2026); RGV Business Journal (Jun 12, 2026).", "Unanswered Questions",
  ["cabotage", "B-1 visa", "truck drivers", "Mexico", "border", "Texas"], "#Trucking #Border #Mexico #RioGrandeValley #Texas"),
 ("s124_bankruptcies_doubled", "Valley business bankruptcies more than doubled in 2025: 62 to 127",
  "Business bankruptcies in the Rio Grande Valley rose from 62 in 2024 to 127 in 2025, according to the RGV Business Journal. That's all business filings, not just trucking; two Valley trucking companies have filed for Chapter 11 in recent months.",
  "Sources: RGV Business Journal (Mar 7 and Nov 23, 2026); Trucking Dive (Sep 2026).", "Rising Tide",
  ["bankruptcy", "small business", "Rio Grande Valley", "McAllen", "economy", "Texas"], "#Bankruptcy #SmallBusiness #RioGrandeValley #Economy #Texas"),
 ("s125_fewer_trucks", "Fewer trucks on Valley roads: who gains and who's at risk",
  "Fewer trucks can help rates for the carriers still running, but a carrier with falling revenue and heavy equipment debt has less room for error. Meanwhile, the Pharr International Bridge doubled to eight lanes this fall, and a 20-acre truck park is expected in early 2027.",
  "Sources: RGV Business Journal (Oct 8 and Nov 23, 2026); Rio Grande Guardian; Texas Border Business.", "Industrial Cinematic",
  ["trucking", "freight rates", "Pharr bridge", "Rio Grande Valley", "logistics", "Texas"], "#Trucking #Freight #Pharr #RioGrandeValley #Texas"),
 ("s126_yard_lease", "Own a truck yard or warehouse? What a tenant's Chapter 11 can mean for your lease",
  "A trucking tenant in Chapter 11 can keep operating, but the bankruptcy code (11 U.S.C. section 365) also lets it reject unexpired leases as part of reorganizing. Two Valley carriers filed for Chapter 11 in recent months, so tenant fleet size and debt matter more.",
  "Sources: U.S. Bankruptcy Code, 11 U.S.C. section 365; RGV Business Journal (Nov 23, 2026).", "Deliberate Thought",
  ["truck yard", "warehouse", "commercial real estate", "Chapter 11", "landlord", "Texas"], "#CommercialRealEstate #Trucking #Landlord #RioGrandeValley #Texas"),
 ("s127_lending_check", "Lending to Valley trucking companies? What to check: diesel, drivers, debt",
  "The Valley trucking filings so far point to the same mix: falling revenue and heavy equipment debt, with record diesel and new driver rules adding pressure. Lenders can look at diesel exposure, driver turnover and how much of the fleet is financed.",
  "Sources: RGV Business Journal (Nov 23, 2026); Trucking Dive (Sep 2026).", "Rising Tide",
  ["trucking", "lending", "equipment finance", "Rio Grande Valley", "banks", "Texas"], "#Lending #Trucking #EquipmentFinance #RioGrandeValley #Texas"),
 ("s128_squeezed_growing", "Valley trucking: what's squeezing carriers and what's still growing",
  "Squeezing carriers: record diesel, English proficiency enforcement, visa revocations for domestic hauls, and heavy fleet debt. Still growing: the Pharr International Bridge, now eight lanes, and a truck park expected in early 2027.",
  "Sources: RGV Business Journal (Nov 23 and Oct 8, 2026); Overdrive (2026); Rio Grande Guardian.", "Inspired",
  ["trucking", "freight", "Pharr", "Rio Grande Valley", "border trade", "Texas"], "#Trucking #Freight #Pharr #RioGrandeValley #Texas"),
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
QUESTIONS = {   # owner Dec 8: caption question before the YouTube link (added Dec 11 for the queued Ep13 Shorts)
 "s118_revenue_drop": "Drive, ship or lend in trucking? What are you seeing out there? Tell us below.",
 "s120_diesel_record": "Truckers: how are fuel prices hitting you this month? Tell us below.",
 "s121_english_rule": "Drivers: has the English rule changed anything on your routes? Tell us below.",
 "s123_visas_cabotage": "Drive or dispatch in the Valley? Has this rule changed your loads? Tell us below.",
 "s125_fewer_trucks": "Seeing fewer trucks on your roads lately? Tell us below.",
 "s126_yard_lease": "Leasing a truck yard? What terms are you seeing? Tell us below.",
 "s127_lending_check": "Lenders: what's the first thing you check on a carrier now? Tell us below.",
 "s128_squeezed_growing": "Is Valley freight getting squeezed or growing where you work? Tell us below.",
}
out = post_rules.apply(out, globals().get("QUESTIONS"))   # owner Dec 8: hook first, TikTok AI toggle off, IG/TikTok slots, questions
json.dump(out, open("publish/ep13_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep13_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep13_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep13_shorts.json deleted"); raise SystemExit(1)
