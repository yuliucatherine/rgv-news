"""Writes Metricool payloads for the 5 Episode 22 Shorts (s190-s194, RGV school districts; chunked). Captions from claims.md (Ep22, Dec 13).
Usage: python3 publish/make_ep22_shorts.py <ep22_youtube_url> <slots.json> [r2_day]
slots.json: {"s190_valley_drop": "2026-12-16T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-13"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Close-up maps over USGS imagery with Census street names (pins mark intersections, not buildings)."
VIS_BY = {"s192_why_fewer": "", "s194_what_it_means": "County map from U.S. Census Bureau boundaries."}   # Dec 16: describe only what each Short shows
PHOTO = {"s190_valley_drop": "Photo: Chicken4War, CC BY-SA 4.0, via Wikimedia Commons (not a Valley bus).",
         "s192_why_fewer": "Photos: Texas State Library and Archives Commission, CC BY 2.0; Renanville, CC0; via Wikimedia Commons.",
         "s193_budget_gap": "Photo: Renanville, CC0, via Wikimedia Commons.",
         "s194_what_it_means": "Photo: Chicken4War, CC BY-SA 4.0, via Wikimedia Commons (not a Valley bus)."}
S = [
 ("s190_valley_drop", "Valley public schools lost about 11,400 students in one school year",
  "Rio Grande Valley public schools (Region One) lost about 11,400 students in 2025-26, a 2.6% drop that Texas 2036 counted among the steepest of the state's 20 education regions. Preliminary state data shared in November show about 135,000 fewer students statewide this fall, the largest one-year drop on record; the official count comes in February.",
  "Sources: Texas 2036 (May 2026); TEA preliminary data via TPR/KERA (Nov 19, 2026).", "Deliberate Thought",
  ["schools", "enrollment", "Rio Grande Valley", "TEA", "education", "Texas"], "#Schools #Education #RioGrandeValley #Texas"),
 ("s191_campuses_closing", "La Joya ISD closed four campuses this school year. Harlingen and Donna closed schools too",
  "La Joya ISD trustees voted unanimously in January to close Benavides, Leo and Pena elementary schools and Ann Richards Middle School starting this school year, a plan the district said could save up to $27.2 million. Harlingen CISD closed Crockett and Jefferson elementaries after last school year, and Donna ISD closed two elementaries the year before.",
  "Sources: KRGV (Jan and Apr 2026; 2025); The Monitor (Mar 17, 2026).", "Rising Tide",
  ["La Joya ISD", "Harlingen", "Donna", "school closures", "Hidalgo County", "Texas"], "#LaJoya #Harlingen #Donna #Schools #Texas"),
 ("s192_why_fewer", "Why are Valley classrooms emptying? What officials say",
  "Officials point to fewer births, families moving away and more families choosing private school or home school. In March, Brownsville ISD said it had lost about 1,700 students in a year and linked part of the drop to fear of immigration enforcement. Texas' new education savings accounts pay about $10,474 per accepted private-school student this year.",
  "Sources: TEA via TPR/KERA (Nov 2026); The Monitor (Mar 17, 2026); Texas Comptroller.", "Dreamer",
  ["schools", "enrollment", "Brownsville ISD", "private school", "education", "Texas"], "#Schools #Brownsville #Education #RioGrandeValley #Texas"),
 ("s193_budget_gap", "Brownsville ISD projected a $26.6M deficit as enrollment fell",
  "At a May budget workshop, Brownsville ISD projected a deficit of about $26.6 million for 2026-27; it adopted a budget of about $578 million in June. In Texas, school funding mostly follows students, so fewer students means less money. KRGV reported some teachers were moved to campuses with more students.",
  "Sources: Brownsville ISD board documents (May-Jun 2026); KRGV.", "Industrial Cinematic",
  ["Brownsville ISD", "school budget", "teachers", "Brownsville", "education", "Texas"], "#Brownsville #Schools #Budget #RioGrandeValley #Texas"),
 ("s194_what_it_means", "Fewer students, closed campuses: what the Valley's school shift means for you",
  "Parents: check whether your child's campus, bus route or attendance zone changed. Homebuyers and investors: a closed campus can redraw school zones and leave a building to be reused, so look up current boundaries. Teachers and taxpayers: budgets follow enrollment, so watch the official count in February and budget votes in the spring.",
  "Sources: Texas 2036; TEA; KRGV.", "Inspired",
  ["schools", "parents", "real estate", "school zones", "Rio Grande Valley", "Texas"], "#Schools #Parents #RealEstate #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s190_valley_drop": "Have you noticed fewer kids at your school? Tell us below.",
 "s191_campuses_closing": "Did your child's school close or merge? Tell us below.",
 "s192_why_fewer": "Why do you think Valley enrollment is falling? Tell us below.",
 "s193_budget_gap": "How should districts close a budget gap? Tell us below.",
 "s194_what_it_means": "Parents and teachers: what should your district do next? Tell us below."
}   # owner Dec 8: caption question
out = []
for n, title, body, src, track, tags, hashtags in S:
    if n not in SLOTS: continue
    when = SLOTS[n]
    assert len(title) <= 100, title
    PH = PHOTO[n] + " " if n in PHOTO else ""
    text = f"{trust_line.TRUST_SHORT}\n\n{body}\n\nWatch the full breakdown on YouTube: {LINK}\n\n{src} {PH}{(VIS_BY[n] + " ") if VIS_BY.get(n) else ("" if n in VIS_BY else VIS + " ")}{MUS.format(track)} {TAIL}\n\n{hashtags}"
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
json.dump(out, open("publish/ep22_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep22_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep22_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep22_shorts.json deleted"); raise SystemExit(1)
