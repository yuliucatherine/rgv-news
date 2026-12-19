"""TikTok-native cuts (owner Dec 10, 2026: "try different videos for different platforms"; TikTok test, 2 weeks).
Full-screen, tension-first, ~25-35 s, numbered "VALLEY WATCH" series + "YOU ASKED" reply videos, posted to TikTok only
in the evening TikTok slots (18:20 / 22:20 CT). Regular Shorts keep FB / IG / YouTube; post_rules drops TikTok from any
regular Short scheduled into a slot listed here (publish/tiktok_cuts.json).

Usage: python3 publish/make_tiktok_cuts.py   -> writes publish/tiktok_cuts.json (payloads + slot register), runs headline check
Media on R2: tiktok/<DAY>/<name>.mp4 (upload with pipeline/r2_upload.py and verify the ETag first).
"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "pipeline"))
import trust_line

R2 = "https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev"; DAY = "2026-12-10"
TAIL = "Narration is AI-generated. Not financial advice."
YT = "Full breakdown on our YouTube channel: search RGV News."
MUS = 'Music: "{}" by Kevin MacLeod (incompetech.com), CC BY 4.0.'
CUTS = [
 ("tt1_zero_city_tax", "2026-12-11T18:20:00", "Starbase says it intends to take its city property tax to zero",
  "On Dec. 9, Starbase approved a tax abatement and an economic development agreement with SpaceX: 26 fixed payments to the city, more than $556 million through 2051. The city also passed a non-binding resolution saying it intends to eliminate its property tax in fiscal 2027. County and school taxes don't change.",
  "Would you make that trade? Tell us below.", "Source: KRGV (Dec 9, 2026).", "Deliberate Thought",
  "#Starbase #SpaceX #PropertyTax #RioGrandeValley #Texas"),
 ("tt5_desal_laguna", "2026-12-11T22:20:00", "You asked: will the South Padre desal plant hurt the Laguna Madre?",
  "Honest answer: nobody knows yet. RGV Desal's developers say the seawater intake and brine discharge would both be offshore (MyRGV, Jun 2026); other coverage says the outfall will be settled in environmental review. We haven't seen the state permit applications filed yet, and those permits will set the discharge limits.",
  "What should we look into next? Tell us below.", "Sources: MyRGV (Jun 25, 2026); KRGV; Border Report (Jun 2026).", "Unanswered Questions",
  "#SouthPadreIsland #LagunaMadre #Desalination #Water #Texas"),
 ("tt3_weslaco_sewer", "2026-12-12T18:20:00", "Weslaco's sewer plant is nearing its limits. The state just stepped in with $33M",
  "The Texas Water Development Board approved $33 million for Weslaco's wastewater plant: a 30-year loan of $23 million at 1.4% to 2.8% interest, plus $10 million the city won't have to repay. About 43,000 people live in Weslaco. No construction date yet.",
  "Seen Weslaco grow? Tell us below.", "Source: RGV Business Journal (Dec 4, 2026), Texas Water Development Board.", "Rising Tide",
  "#Weslaco #Water #Infrastructure #RioGrandeValley #Texas"),
 ("tt2_county_no_city_yes", "2026-12-12T22:20:00", "Cameron County said no to SpaceX's tax break. 22 days later, Starbase said yes",
  "In Texas, each taxing unit decides its own abatement. Cameron County commissioners declined SpaceX's county request on Nov. 17; the city of Starbase approved its own agreements on Dec. 9. Newsweek reported that two of the city's three commissioners work for SpaceX; the mayor calls the deal a generational investment with guaranteed payments.",
  "Who should decide tax breaks like this? Tell us below.", "Sources: KRGV (Dec 9, 2026); MyRGV (Nov 17, 2026); Newsweek (Nov 2026).", "I Can Feel it Coming",
  "#Starbase #CameronCounty #SpaceX #RioGrandeValley #Texas"),
 ("tt4_pharr_106m", "2026-12-13T18:20:00", "A Berkshire Hathaway company plans a $106M factory near the Pharr bridge",
  "Marmon Foodservice Technologies, which makes commercial kitchen equipment and already employs 200+ people in Reynosa, plans a $106 million manufacturing site just west of U.S. 281 near the Pharr-Reynosa bridge, the RGV Business Journal reports. No construction date yet: it's a plan, not a project.",
  "Should the Valley chase more factories? Tell us below.", "Source: RGV Business Journal (Dec 8, 2026).", "Crusade - Heavy Industry",
  "#Pharr #Manufacturing #Jobs #RioGrandeValley #Texas"),
 ("tt6_loop195_20yrs", "2026-12-13T22:20:00", "20 years of talk: Starr County's U.S. 83 bypass is being built, starting with a $62M first phase",
  "State Loop 195 is TxDOT's planned 17-mile, four-lane relief route from Rio Grande City to Roma, estimated at about $240 million. Phase 1, a $62 million stretch from FM 755 to FM 3167, was 38% complete as of July 1, 2026. Two more phases are planned to carry the loop to Roma.",
  "Live in Rio Grande City or Roma? Will it help your commute? Tell us below.",
  "Sources: TxDOT via Texas Border Business (Dec 2, 2025); KRGV (Jul 1, 2026). Photos: Rio Grande City, montezano, CC BY-SA 3.0; Roma, Alan Schmierer, CC0.", "Rising Tide",
  "#StarrCounty #Loop195 #RioGrandeCity #Roma #Texas"),
 ("tt7_canals_leak", "2026-12-14T18:20:00", "Valley irrigation canals lose up to half the water they pump, one manager says",
  "One Valley irrigation district manager says canals lose between 25% and 50% of the water they pump. A $164 million package is lined up for 12 canal projects; the development bank expects to start paying out next year, and construction takes about two and a half years. Falcon Reservoir is 24% full, up from 15.6% a year ago.",
  "Farm or garden in the Valley? How much water reaches you? Tell us below.",
  "Sources: RGV Business Journal (Nov 6, 2026); Texas Water Development Board (Dec 11, 2026).", "Inspired",
  "#Irrigation #Water #Farming #RioGrandeValley #Texas"),
 ("tt8_dorm_beds", "2026-12-14T22:20:00", "UTRGV had a record 36,466 students on day one. Its next dorm adds 550 beds",
  "UTRGV counted 36,466 students on the first day of fall 2026, its seventh first-day enrollment record in a row. Its next Edinburg residence and dining hall, about $135 million, is expected to finish in early 2027; reports said on-campus housing would go from 810 beds to 1,360.",
  "Students, parents, landlords: where do UTRGV students live? Tell us below.",
  "Sources: UTRGV (Aug 26, 2026); UT System regents (May 2024) via MyRGV and The Rider.", "Rising Tide",
  "#UTRGV #Edinburg #StudentHousing #RioGrandeValley #Texas"),
 ("tt9_schools_closing", "2026-12-15T18:20:00", "Valley schools have about 11,400 fewer students. Now campuses are closing",
  "Rio Grande Valley public schools lost about 11,400 students in the 2025-26 school year, Texas 2036 reports. La Joya ISD voted in January to close four campuses starting this school year, a plan the district said could save up to $27.2 million, and Harlingen CISD closed two elementaries.",
  "Did your kid's school close or change? Parents and teachers, tell us below.",
  "Sources: Texas 2036 (May 2026); KRGV (Jan and Apr 2026). Bus photo: Chicken4War, CC BY-SA 4.0 (not a Valley bus).", "Deliberate Thought",
  "#Schools #LaJoya #Harlingen #RioGrandeValley #Texas"),
 ("tt10_va_specialists", "2026-12-15T22:20:00", "UTRGV doctors are coming to the Harlingen VA. No start date yet",
  "Under an agreement reported Nov. 21, UT Health RGV gastroenterologists and orthopedists will begin seeing patients in VA facilities, including the surgery center in Harlingen. The VA's Valley system serves about 52,000 veterans. No start date was given.",
  "Veterans: how long do you wait for a specialist now? Tell us below.",
  "Source: KRGV (Nov 21, 2026).", "Dreamer",
  "#Veterans #Harlingen #UTRGV #RioGrandeValley #Texas"),
 ("tt11_private_school_pay", "2026-12-16T18:20:00", "Texas now pays about $10,400 per student toward private school. Dozens of Valley schools signed up",
  "Texas' new education savings accounts pay about $10,474 per accepted private-school student this school year, the program's first; dozens of Valley private schools were approved to take them. Valley public schools lost about 11,400 students in 2025-26, Texas 2036 reports.",
  "Parents: would you use it? Tell us below.",
  "Sources: Texas Comptroller; Community Impact (Jan and Mar 2026); Texas 2036 (May 2026). Classroom photo: Mercedes Steph, CC BY-SA 4.0 (not a Valley school).", "Unanswered Questions",
  "#Schools #SchoolChoice #RioGrandeValley #Texas"),
 ("tt12_air_permit", "2026-12-16T22:20:00", "A Brownsville group is challenging the air permit for SpaceX's data center power plant",
  "The South Texas Environmental Justice Network, represented by Earthjustice, filed a motion asking Texas regulators to overturn the permit the state issued Nov. 16 for 43 natural gas generators at SpaceX's Boca Chica site. Earthjustice says the permit allows up to 244 tons a year of nitrogen oxides, just under the 250-ton line it says would trigger a stricter review; the group argues SpaceX's emissions estimates are unrealistic.",
  "Should regulators take a second look? Tell us below.",
  "Source: RGV Business Journal (Dec 11, 2026), citing Earthjustice. Photo: Alexander Hatley, CC BY 2.0 (Starbase build site, 2021).", "Deliberate Thought",
  "#SpaceX #Starbase #Brownsville #RioGrandeValley #Texas"),
 ("tt13_mission_plant", "2026-12-17T18:20:00", "A $50M aluminum plant is coming to Mission with about 70 jobs. The tax break question is still open",
  "ZERLUMA, part of Mexico's Grupo Century, broke ground in July on a plant that will recycle scrap into aluminum billets, with about 70 permanent jobs projected plus up to 300 construction jobs. A state filing schedules construction from January to September 2027. In July, Mission's economic development chief said incentives would be discussed later; we haven't found a final tax break deal.",
  "Should Mission offer a tax break for 70 jobs? Tell us below.",
  "Sources: Mission EDC (Jul 2026); KRGV (Jul 2026); RGV Business Journal (Dec 6, 2026). Photo: Mig Esc, CC BY 3.0.", "Industrial Cinematic",
  "#Mission #Jobs #Manufacturing #RioGrandeValley #Texas"),
 ("tt14_harlingen_commerce", "2026-12-17T22:20:00", "Harlingen is widening Commerce Street for nearly $25M. Some businesses are worried",
  "Harlingen commissioners approved funding for a nearly $25 million plan to widen about three miles of Commerce Street, mostly with federal and state money; the city's share is about 2%. Phase one, from East Buchanan Street to 77, adds a center turn lane, bike lanes and lighting. The city hopes to start it in October 2027 for 18 to 24 months. A barbershop owner told KRGV he worries about losing walk-in customers.",
  "Do you shop on Commerce Street? Would the construction keep you away? Tell us below.",
  "Source: KRGV (Dec 5, 2026).", "Rising Tide",
  "#Harlingen #CityHall #RioGrandeValley #Texas"),
 ("tt15_mcallen_center", "2026-12-18T18:20:00", "A $15M medical training center in McAllen broke ground in April. No opening date yet",
  "The University of Houston and DHR Health broke ground on April 23 on a medical research and education center on East Dove Avenue in McAllen, backed by a $15 million state appropriation. Plans describe a four-story building with classrooms, simulation space and research labs. The partners say it will train doctors locally; we haven't found an opening date.",
  "Would more local training keep doctors in the Valley? Tell us below.",
  "Sources: University of Houston (Apr 23, 2026); DHR Health (Apr 27, 2026); KRGV.", "Inspired",
  "#McAllen #Doctors #Health #RioGrandeValley #Texas"),
 ("tt16_brownsville_drainage", "2026-12-18T22:20:00", "Brownsville is replacing its $6.25 resaca fee. Businesses could pay more",
  "Brownsville plans a citywide drainage fee to replace the $6.25 monthly resaca charge on utility bills. Under the proposal, about 90% of homes stay at $6.25, the smallest pay $3, and businesses pay $6.25 for every 3,600 square feet of roofs and pavement. In the latest report we found (Nov. 3), the rates still needed a final vote and no start date was set.",
  "Is a fee based on paved area fair? Tell us below.",
  "Sources: RGV Business Journal (Oct 7 and Nov 3, 2026).", "Deliberate Thought",
  "#Brownsville #CityHall #Drainage #RioGrandeValley #Texas"),
 ("tt17_cameron_wages", "2026-12-19T18:20:00", "Cameron County paychecks grew fastest among big Texas counties. Still $527 a week behind the U.S.",
  "Cameron County's average weekly wage rose 10.9% in a year, to $973 in the second quarter of 2026, the largest gain among Texas's large counties, federal labor data show. It still trails the U.S. average of $1,500 by about $527 a week, and an average can rise when lower-paying jobs disappear, not only from raises.",
  "Did your pay go up this year? Tell us below.",
  "Source: U.S. Bureau of Labor Statistics, County Employment and Wages, Q2 2026 (Dec 2026).", "Rising Tide",
  "#CameronCounty #Wages #Jobs #RioGrandeValley #Texas"),
 ("tt18_early_college", "2026-12-19T22:20:00", "227 Pharr high schoolers are up for college degrees and certificates this fall",
  "PSJA ISD says 227 of its high school students are candidates for associate degrees and certificates this fall, up from 174 a year earlier. State data the district cites show 18% of its 2025 graduates earned an associate degree, versus 3% statewide. The district says families saved more than $96 million in tuition since 2013 but hasn't published its math.",
  "Would your kid do early college? Tell us below.",
  "Source: Texas Border Business (Dec 7, 2026), PSJA ISD figures; 2025 TAPR.", "Deliberate Thought",
  "#Pharr #EarlyCollege #Schools #RioGrandeValley #Texas"),
 ("tt19_willacy_tax_break", "2026-12-20T18:20:00", "A data center near Lyford got a 15-year tax break. Its owner is preparing to apply for another",
  "Willacy County approved a 15-year tax abatement for Soluna's first facility near Lyford, Kati One, which the company says is a fully running Bitcoin mining site. Across the road, work continues on a second site focused on AI, and Soluna has said it is working on an application for a second abatement; it expects about 40 permanent jobs. A county commissioner says the county's only role is whether to consider a tax break.",
  "What would you ask commissioners? Tell us below.",
  "Source: KRGV (Dec 15, 2026).", "Unanswered Questions",
  "#Willacy #Lyford #DataCenter #RioGrandeValley #Texas"),
 ("tt20_free_clinic", "2026-12-20T22:20:00", "Free breast exams and birth control for uninsured Valley women. Next stop: Jan 13 in Donna",
  "UT Health RGV's Healthy Mujeres mobile clinic offers free screenings, including breast exams and birth control, for qualifying uninsured women. It sees about 15 patients a stop; the next is Jan. 13 at the Valverde Flea Market, 935 W. Business Hwy 83, in Donna. Appointments are encouraged (833-887-4863), and walk-ins are welcome.",
  "Know someone who needs this? Send it to them.",
  "Source: KRGV (Dec 12, 2026).", "Inspired",
  "#Donna #WomensHealth #FreeClinic #RioGrandeValley #Texas"),
 ("tt21_cardboard_homes", "2026-12-21T18:20:00", "You asked: new homes use the same wood and drywall. So what changed, and why 'cardboard homes'?",
  "A viewer asked why new houses get called cardboard homes when they still use wood framing, drywall and shingles. Most changes are hidden: since Sept. 1, 2016, Texas has required new one- and two-family homes to meet the 2015 edition of its energy rules (cities can adopt newer ones), and federal minimums for new central air conditioners in the South rose in 2015 and again in 2023. The cardboard jab usually means OSB wall panels (pressed wood strands) or rushed finishes, which vary by builder. Buying an older home? U.S. production and import of R-22 refrigerant ended in 2020, so ask what the AC runs on. Either way, get an inspection.",
  "What should we explain next? Tell us below.",
  "Sources: Texas Comptroller SECO (single-family energy code, effective Sept. 1, 2016); U.S. DOE central AC standards (2015, 2023); U.S. EPA HCFC-22 phaseout guide. Photo: L Maule, CC BY-SA 4.0, via Wikimedia Commons (New Zealand, not the Valley).", "Dreamer",
  "#YouAsked #Homes #RealEstate #RioGrandeValley #Texas"),
]
out = []
NO_MAPS = {"tt11_private_school_pay", "tt12_air_permit", "tt13_mission_plant", "tt21_cardboard_homes"}   # Dec 14: photo + cards only
NO_YT = {"tt21_cardboard_homes"}
for n, when, title, body, q, src, track, tags in CUTS:
    assert len(title) <= 100, title
    yt = "" if n in NO_YT else f"{YT}\n\n"   # Dec 19: YOU ASKED cuts with no episode behind them skip the YouTube line
    text = (f"{title}\n\n{trust_line.TRUST_SHORT}\n\n{body}\n\n{q}\n\n{yt}"
            f"{src}{'' if n in NO_MAPS else ' Close-up maps over USGS imagery with Census street names.'} {MUS.format(track)} {TAIL}\n\n{tags}")
    p = {"autoPublish": True, "descendants": [], "draft": False, "firstCommentText": "", "hasNotReadNotes": False,
         "media": [f"{R2}/tiktok/{DAY}/{n}.mp4"], "mediaAltText": [],
         "publicationDate": {"dateTime": when, "timezone": "America/Chicago"}, "shortener": False,
         "smartLinkData": {"ids": []}, "text": text, "providers": [{"network": "tiktok"}],
         "tiktokData": {"privacyOption": "PUBLIC_TO_EVERYONE", "title": title, "isAigc": False}}
    out.append({"name": n, "date": when, "social": p})
json.dump({"cuts": out}, open("publish/tiktok_cuts.json", "w"), indent=1, ensure_ascii=False)
print(len(out), "cuts", max(len(c["social"]["text"]) for c in out), "max chars")
r = subprocess.run([sys.executable, "pipeline/headline_check.py", "--payload", "publish/tiktok_cuts.json"])
sys.exit(r.returncode)
