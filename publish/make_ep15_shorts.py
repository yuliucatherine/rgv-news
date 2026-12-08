"""Writes Metricool payloads for the 12 Episode 15 Shorts (s141-s152, McAllen health care and education jobs). Captions from claims.md (Ep15, Dec 1).
Usage: python3 publish/make_ep15_shorts.py <ep15_youtube_url> <slots.json> [r2_day]
slots.json: {"s141_one_in_three": "2026-12-09T18:20:00", ...} (Central). Media on R2 under shorts/<r2_day> and covers/<r2_day>."""
import json, sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line, post_rules
LINK = sys.argv[1]; SLOTS = json.load(open(sys.argv[2]))
R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = sys.argv[3] if len(sys.argv) > 3 else "2026-12-01"
TAIL = "Narration is AI-generated. Not financial advice."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
VIS = "Aerials and 3D flyover over USGS imagery (project sites not shown)."
S = [
 ("s141_one_in_three", "Nearly 1 in 3 McAllen-area jobs are now in health care and education",
  "In the McAllen-Edinburg-Mission metro, about 98,600 of 311,800 nonfarm jobs are in private education and health services, nearly one in three. Over the year through October, that sector added more jobs than any other. It covers hospitals, clinics, home health care and private schools, including charter school staff.",
  "Sources: RGV Business Journal (Nov 20 and Jul 7, 2026), Texas Workforce Commission data.", "Inspired",
  ["McAllen", "jobs", "health care", "Rio Grande Valley", "Edinburg", "Texas"], "#McAllen #Jobs #HealthCare #RioGrandeValley #Texas"),
 ("s142_jobs_4500", "McAllen metro added about 4,500 jobs over the year. Health and education led",
  "The McAllen-Edinburg-Mission metro added about 4,500 jobs over the year through October, up about 1.5%, to 311,800, according to Texas Workforce Commission data. Private education and health services grew about 1.9%, to 98,600, more than any other sector. The Valley had about 12,485 registered nurses in 2025.",
  "Sources: RGV Business Journal (Nov 20 and Jul 7, 2026), TWC data; South Texas College.", "I Can Feel it Coming",
  ["McAllen", "jobs report", "health care jobs", "Rio Grande Valley", "Texas Workforce Commission", "Texas"], "#McAllen #JobsReport #HealthCare #RioGrandeValley #Texas"),
 ("s143_am_building", "Texas A&M plans a $50M health building in McAllen. What goes in it",
  "On Nov 12, the Texas A&M University System regents approved a $50 million health education and research building at the McAllen campus, with pharmacy labs and clinical skills training. Construction is scheduled to start in December, with completion expected in about two years. The campus director says enrollment grew about 30% in the last year, to more than 650 students.",
  "Sources: Texas A&M University System (Nov 12, 2026); KRGV (Nov 13, 2026); RGV Business Journal (Oct 22, 2026).", "Dreamer",
  ["Texas A&M", "McAllen", "pharmacy", "health care", "construction", "Texas"], "#TexasAM #McAllen #HealthCare #Construction #Texas"),
 ("s144_hospital_proposed", "A 300-bed hospital is proposed in north McAllen. Where it stands",
  "In September 2025, developers announced Texas General Medical Center, a proposed 300-bed hospital on a 52-acre lot in the Tres Lagos development in north McAllen that would need about 4,000 employees. The RGV Business Journal puts it at about $1 billion with a target opening of 2028. As of April, state regulators showed no active license tied to it; we haven't found a construction start.",
  "Source: RGV Business Journal (Apr 24, 2026).", "Unanswered Questions",
  ["McAllen", "hospital", "Texas General Medical Center", "Tres Lagos", "health care", "Texas"], "#McAllen #Hospital #HealthCare #RioGrandeValley #Texas"),
 ("s145_hospital_license", "Proposed McAllen hospital: no active state license as of April",
  "As of April 2026, Texas health regulators showed no active license for any facility tied to the proposed Texas General Medical Center in north McAllen, and the developers had been quiet for months, according to the RGV Business Journal. We haven't found a construction start since. Until it has a license, financing and a groundbreaking, it's a proposal.",
  "Source: RGV Business Journal (Apr 24, 2026).", "Deliberate Thought",
  ["McAllen", "hospital", "Texas General Medical Center", "development", "health care", "Texas"], "#McAllen #Hospital #RealEstate #RioGrandeValley #Texas"),
 ("s146_uh_dhr", "UH and DHR Health broke ground on a McAllen research center. What we know",
  "On April 23, the University of Houston and DHR Health broke ground on a medical research and education center on DHR's campus in McAllen, backed by $15 million in state funding. It's planned as a four-story building of about 64,000 square feet, to house research, medical training and patient clinics. State construction records and local reports point to completion in 2027.",
  "Sources: Rio Grande Guardian (Apr 24, 2026); KRGV (Apr 2026); TDLR filing; KURV.", "Inspired",
  ["DHR Health", "University of Houston", "McAllen", "medical school", "health care", "Texas"], "#DHRHealth #UH #McAllen #HealthCare #Texas"),
 ("s147_palmview_er", "Mission Regional plans a 24-hour ER in Palmview. The timeline",
  "Mission Regional Medical Center and Prime Healthcare announced a $10.5 million, roughly 13,800-square-foot, 24-hour emergency department at 100 Main Street in Palmview, with construction expected to finish by summer 2027.",
  "Source: RGV Business Journal (May 23, 2026).", "Rising Tide",
  ["Palmview", "Mission", "emergency room", "health care", "Hidalgo County", "Texas"], "#Palmview #Mission #HealthCare #HidalgoCounty #Texas"),
 ("s148_medicaid_212k", "About 212,000 Hidalgo County residents were on Medicaid in January",
  "In January 2026, about 212,000 Hidalgo County residents were enrolled in Medicaid, about 152,000 of them children, according to state records reported by the RGV Business Journal. About 28% of Hidalgo County residents are uninsured, compared with about 19% statewide. That matters for local hospitals and clinics.",
  "Sources: RGV Business Journal (Sep 1, 2026), state records; Texas Tribune (Aug 31, 2026).", "Unanswered Questions",
  ["Medicaid", "Hidalgo County", "health care", "hospitals", "uninsured", "Texas"], "#Medicaid #HidalgoCounty #HealthCare #RioGrandeValley #Texas"),
 ("s149_hospital_27m", "Texas hospitals said a Medicaid hold cost $27M a day. Then ~$12B was released",
  "From Sept. 1, federal regulators held up about $9.8 billion in Texas Medicaid supplemental payments over how local hospital taxes are calculated, and the Texas Hospital Association said hospitals were losing about $27 million a day. In September, Gov. Greg Abbott announced nearly $12 billion had been released.",
  "Sources: Texas Tribune (Aug 31, 2026); Fierce Healthcare; Houston Chronicle (Sep 2026).", "Deliberate Thought",
  ["Medicaid", "Texas hospitals", "health care", "hospital funding", "Rio Grande Valley", "Texas"], "#Medicaid #Hospitals #HealthCare #Texas #RioGrandeValley"),
 ("s150_nurses", "The Valley had about 12,485 registered nurses in 2025. The shortage outlook",
  "State records show about 12,485 registered nurses and 7,163 licensed vocational nurses in Hidalgo, Cameron, Starr and Willacy counties in 2025. South Texas College says the Valley is expected to be one of the regions most affected by the nursing shortage through 2036.",
  "Source: RGV Business Journal (Jul 7, 2026): state records; South Texas College.", "Dreamer",
  ["nurses", "nursing shortage", "health care jobs", "Rio Grande Valley", "McAllen", "Texas"], "#Nursing #HealthCareJobs #RioGrandeValley #McAllen #Texas"),
 ("s151_isd_enrollment", "McAllen ISD has about 20% fewer students than in 2016",
  "McAllen ISD has about 19,400 students, down about 20% since 2016, according to Texas Tribune schools data. Meanwhile, private education and health services added the most McAllen-area jobs over the year through October; that jobs count includes private and charter schools.",
  "Sources: Texas Tribune Schools Explorer; RGV Business Journal (Nov 20, 2026), TWC data.", "I Can Feel it Coming",
  ["McAllen ISD", "schools", "enrollment", "McAllen", "education", "Texas"], "#McAllenISD #Schools #McAllen #Education #Texas"),
 ("s152_built_vs_planned", "McAllen's medical growth: what's built, what's planned, what could slow it",
  "Scheduled: a $50 million Texas A&M health building in McAllen, with construction set for December. Under way: a UH and DHR Health research center that broke ground in April, and a planned 24-hour ER in Palmview due by summer 2027. Proposed: a 300-bed hospital in north McAllen. What could slow it: Medicaid funding and finding nurses.",
  "Sources: Texas A&M University System; KRGV; Rio Grande Guardian; RGV Business Journal; Texas Tribune.", "Industrial Cinematic",
  ["McAllen", "health care", "hospital", "Texas A&M", "Medicaid", "Texas"], "#McAllen #HealthCare #RealEstate #RioGrandeValley #Texas"),
]
QUESTIONS = {
 "s141_one_in_three": "Do you or someone in your family work in health care or education in the Valley? Tell us below.",
 "s142_jobs_4500": "Looking for work in the McAllen area? Has it gotten easier or harder this year? Tell us below.",
 "s143_am_building": "What should a new health education building in McAllen bring to the Valley? Tell us below.",
 "s144_hospital_proposed": "Does north McAllen need another hospital? Patients, builders and lenders: tell us below.",
 "s145_hospital_license": "Following the proposed hospital? What would you want to see before it's real? Tell us below.",
 "s146_uh_dhr": "Studying medicine or nursing in the Valley? Tell us what would keep you here.",
 "s147_palmview_er": "Live in Palmview or western Hidalgo County? How far is your nearest ER today? Tell us below.",
 "s148_medicaid_212k": "What questions do you have about Medicaid funding in the Valley? Tell us below.",
 "s149_hospital_27m": "Work at a Valley hospital, or lend to one? How are you reading this? Tell us below.",
 "s150_nurses": "Nurses: what would keep more of you working in the Valley? Tell us below.",
 "s151_isd_enrollment": "Parents and teachers: are classes smaller at your school than a few years ago? Tell us below.",
 "s152_built_vs_planned": "What should we add to our McAllen health care watch list? Tell us below."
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
json.dump(out, open("publish/ep15_shorts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "shorts", max(len(o["social"]["text"]) for o in out) if out else 0, "max chars")

# Headline check (owner rule Nov 29, 2026): titles and caption openers may not say more than the source did.
import subprocess, os as _os
_r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/ep15_shorts.json"])
if _r.returncode != 0:
    _os.remove("publish/ep15_shorts.json"); print("HEADLINE CHECK FAILED: publish/ep15_shorts.json deleted"); raise SystemExit(1)
