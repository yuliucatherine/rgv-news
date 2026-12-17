# RGV News: daily production runbook

Followed by the automated daily session. One episode per day: a long-form video (3–6 min,
16:9) for YouTube + Facebook, and one Short/Reel (30–60 s, 9:16) cut from its strongest segment.

## Audience and angle
**Residents AND investors (owner, Dec 8, 2026).** Most viewers live in the Valley (TikTok is our biggest audience);
builders, buyers, lenders and investors are the second audience. Every episode and Short should land for both:
lead with what it means for people who live here (rent, jobs, commute, taxes, water, schools), then what it means
if you build, buy or lend. Earlier wording, kept for the investor half:
Housing developers, builders and real-estate investors watching the Rio Grande Valley.
Each episode covers **developments in Texas that can affect the RGV**: the exciting side
(projects, employers, infrastructure, funding, population growth) **and** the concerning
side (water, insurance, permitting, tariffs and trade, interest rates, flood risk, policy).
Default shape: 2 opportunities + 1 risk to watch. Every segment ends with "why it matters"
for someone who builds, buys, or lends.

## Editorial rules (non-negotiable)
1. **Every number and claim must come from a source found today**, and every source goes in
   the description. If two sources disagree, say so or leave the number out.
2. Prefer primary sources (city/county releases, TxDOT, TWDB, NADBank, EDA, Census, company
   announcements) and established local outlets (KRGV, ValleyCentral, The Monitor/MyRGV,
   Texas Border Business, Texas Tribune, Rio Grande Guardian).
3. **Say what is proposed vs. approved vs. under construction.** Never present a proposal
   as done.
4. Don't repeat a story already covered in the last 14 days (check `episodes/`) unless
   there is genuinely new information; then say "update:".
5. No AI-generated pictures of real places, people, or buildings. Visuals are text, numbers,
   and charts only.
6. Not financial advice: the outro and description say so. No "buy now" language.
7. Stay neutral on politics: report what officials did and said, with attribution.
8. If fewer than 2 solid, sourced stories can be found, make a shorter episode rather than pad.

## Steps
1. `bash setup.sh` (installs packages, downloads the free voice model).
2. Research: search for news from the last ~7 days (RGV cities: McAllen, Edinburg, Mission,
   Pharr, Harlingen, Brownsville, Weslaco, San Benito, Rio Grande City, plus statewide Texas
   items that affect the RGV). Open questions → leave them out.
3. Write `episodes/YYYY-MM-DD/episode.json`, following the schema of the most recent episode
   (scene types: title, section, stat, split, bullets, outro; `tone` up/down; `short` block
   with hook, scene_indexes, cta; `description`, `tags`, `youtube_title`, `thumb_text`).
   Narration: plain spoken English, numbers written as words, ~150 words per minute.
4. Narration (ElevenLabs connector, voice **James**, voice_id `QhpsGjDKZmM9qRYdMhBD`,
   model `eleven_v4`, `generations_count` 1): create one flow named "RGV News YYYY-MM-DD
   narration", generate one clip per scene plus `short.hook` and `short.cta`, poll until all
   are completed (a "concurrency limit" note just means it retries automatically; never
   re-submit), then download each `content_url` with curl to
   `episodes/YYYY-MM-DD/audio/scene_NN.mp3`, `short_hook.mp3`, `short_cta.mp3`.
   Budget: ~1 credit per character, about 3,000 credits per episode. If ElevenLabs is
   unavailable, skip this step: the renderer falls back to the free local voice.
5. Render: `python3 pipeline/render.py episodes/YYYY-MM-DD --voice-dir models`.
6. **Quality check before publishing**: extract a frame from every scene and look at it
   (text not cut off, nothing overlapping); confirm durations; re-read the narration against
   the sources. Fix and re-render if anything is off.
7. Put the chapter timestamps from `long_meta.json` into the description.
8. Upload the media and schedule posts (see "Publishing" below).
9. Commit the episode folder (without the .mp4 files) to `main` so future runs can see what
   was covered.

## Publishing
Metricool brand: **RGV News** (blogId 8063182, timezone America/Chicago).
Networks: YouTube (channel "RGV Today") and the Facebook Page "RGV News".
**Only ever post to blogId 8063182.** Before scheduling, call getBrandSettings and confirm the
brand label is "RGV News" and the YouTube channel ID is UCAPGqmPbbEfxRUI_TkzxD6g. If either
doesn't match, stop and tell the owner instead of posting. Other channels the owner runs
(e.g. Tiny Corrections) are handled elsewhere and are off-limits here.

Hosting: copy `long.mp4`, `short.mp4`, `thumb.jpg` into `<date>/` on the `media` branch
(orphan branch; use a git worktree), commit and push. Public URLs are
`https://raw.githubusercontent.com/yuliucatherine/rgv-news/media/<date>/<file>`; Metricool
copies the file to its own storage when the post is created. Keep only the last 14 days of
media on that branch (delete older date folders) so it stays small.

Posts per episode:
| Post | YouTube | Facebook |
|---|---|---|
| Long video | type `video`, category NEWS_POLITICS, madeForKids false, title, tags | type `POST`, title |
| Short / Reel | type `short` | type `REEL` |

- Long video publishes at the best evening slot (Metricool `getBestTimeToPostByNetwork`,
  default 6:00 PM Central); the Short publishes the next morning (default 8:00 AM).
- AI disclosure (owner decision Dec 6, 2026): `isAiGeneratedContent` is TRUE on every YouTube
  video and Short (the narration is an AI voice), matching Instagram `isAiGenerated`. The description also says the
  narration is AI-generated. **TikTok (owner, Dec 8):** the `isAigc` toggle is OFF; instead the caption carries a clear
  AI disclosure in its first two paragraphs (TikTok accepts a caption disclosure in place of its toggle). Never post a
  TikTok without that caption line. pipeline/post_rules.py enforces both.
  Facebook has no flag in Metricool; the description line covers it.
- **Review window:** videos are made in the morning and scheduled for the evening; the owner
  gets a summary with the title, the sources, and a link to the post in Metricool so it can be
  edited or deleted before it goes live.

## Style guide (owner's notes)
- **Narration is always ElevenLabs "James"** (voice_id `QhpsGjDKZmM9qRYdMhBD`). The free local
  voice is only for internal drafts and demos, never for anything published.
- **Burned-in captions** on every long video and Short: short phrases (3–5 words), bold, high
  contrast, kept clear of on-screen credits.
- **Kinetic emphasis words** for key lines: big words that fade/pop in one at a time on the left
  third of the frame, timed to the narration. Example: narration "For builders and investors, the
  question is simple: where will the water be?" → on screen, word by word: WHERE · WILL · THE ·
  WATER · BE? Use 2–4 of these moments per episode, on the most important questions and numbers.
- Every real photo/video carries an on-screen credit; maps and 3D carry a data-source line;
  anything illustrative is labeled "illustrative".
- Episode format: 8–12 minutes on one development (or closely related ones), plus 2–3 Shorts
  cut from it. Budget ≈ 50,000 ElevenLabs credits for 3–4 episodes.
- **Vertical safe zone (Shorts/Reels):** all text must fit inside x 60–940 and y 220–1340 on a
  1080×1920 frame (clear of the right-side buttons and the bottom title/caption overlay). Text
  auto-shrinks to fit (see `fit()` in pipeline/short_flight15.py). Before posting, render sample
  frames with the red danger zones drawn on and check nothing overlaps them.

## Credibility and copyright rules (added Nov 16, 2026)
- Every long episode includes an **"On the record" montage** right after the cold open: 4–6 real headlines
  from the outlets/officials the episode cites (outlet, exact headline, date), built with
  `pipeline/headlines.py` from `episodes/<ep>/headlines.json`. Copy headlines exactly from the saved
  source page (`og:title`); never paraphrase inside quote marks.
- **Never use TV/news broadcast clips or outlet logos.** Stations use Content ID; one clip can mean a
  claim or a copyright strike. Quote headlines as text with credit; link sources in the description.
- Generative-AI video only for clearly generic illustrative b-roll, labeled "Illustrative", and never
  to depict a real place, person or event. Mark YouTube's altered/synthetic flag when realistic.
- Episodes render at 60 fps (`"fps": 60` in the timeline); 3D shots held longer than rendered must be
  smoothed with `pipeline/smooth.py` (the assembler warns when a clip would look choppy).
- Music: quiet ducked bed via the timeline `"music"` key (`pipeline/music_bed.py`); CC BY tracks only,
  credited in the description. Library (`assets/music/`, Kevin MacLeod, incompetech.com, CC BY 4.0;
  catalog: incompetech.com/music/royalty-free/pieces.json):
  - Deliberate Thought, Unanswered Questions: calm explainer
  - Industrial Cinematic, Crusade - Heavy Industry: construction, ports, industry
  - Rising Tide: energetic middle sections · I Can Feel it Coming: risks and tension
  - Inspired: opportunities and closings · Dreamer: soft piano for reflective beats
  Vary the tracks between episodes; list every track used in the description's MUSIC line.
- Thumbnail: `pipeline/thumbnail.py` + `episodes/<ep>/thumbnail.json` (own footage, one sourced number,
  short headline, brand chip).

## Platforms and hosting (updated Nov 17, 2026)
- Brand 8063182 now has YouTube (UCAPGqmPbbEfxRUI_TkzxD6g), Facebook (1468277193033622), Instagram (@rgv.news)
  and TikTok (RGV News). Long episodes: YouTube + Facebook. Shorts/teasers: YouTube Shorts, Instagram Reels,
  TikTok, Facebook Reels.
- GitHub releases and Git LFS are blocked from cloud sessions; the media branch takes files under 100 MB.
  For long episodes, encode a 2-pass HEVC copy under ~97 MB (`libx265 -preset medium -b:v 1100k`, `-tag:v hvc1`,
  AAC 128k) and check SSIM against the master (target >= 0.99 on most samples). Episode 1: Metricool post
  431544038, scheduled Nov 17, 2026 08:55 Central, thumbnail via `videoThumbnailUrl`.

## Video hosting: Cloudflare R2 (set up Nov 17, 2026)
- Bucket `rgv-news-media` (account 9b8e14eb...), public base `https://pub-d5fcbef93b824664bb534c8643fb48b4.r2.dev`.
- Upload with `python3 pipeline/r2_upload.py <file> <key>`; it prints the public URL to give Metricool.
  The Cloudflare API token is a network secret on the rgv-news environment (host api.cloudflare.com,
  R2 Edit only, expires Nov 2027). Never put it in the repo.
- Upload full-quality masters (no HEVC squeeze needed). Keys: `episodes/<date>/<slug>.mp4`, `shorts/<date>/<slug>.mp4`.
- Metricool copies media into its own storage when a post is scheduled, so old files can be deleted
  after the post publishes to stay far below the 10 GB free tier.

## Always moving (owner rule, Nov 17, 2026)
- Never hold a static frame with only voice-over. Something must move on screen at all times.
- Change the main visual at least every 4-8 seconds in Shorts (8-12 s in long episodes); a single card,
  chart or quote may hold the screen for 6 s at most in a Short, then cut, zoom or animate.
- Charts build (bars grow, lines draw, numbers count); cards get a push-in plus elements animating in;
  quotes reveal line by line with a cutaway to footage or a map; maps pan/zoom while labels pop.
- QC step: scan each Short/episode for any 5 s window with near-zero frame difference and fix it before review.

## Length and pacing (owner rule, Nov 18, 2026)
- Long-form episodes: 6-7 minutes total (about 5,000-5,500 narration characters, roughly 28-32 paragraphs).
- No dead air: narration pads about [0.15, 0.3] s, `"trim_narration": true` in the timeline, section cards 1.5 s,
  title card 2.5 s, end card 3 s, headline montage about 6 s. The music bed carries transitions; the voice should
  never stop while an animation plays on its own.

## Shorts always point to the full video (owner rule, Nov 18, 2026)
- Every Short ends with an on-screen "Watch the full video on YouTube" line (default in shorts_from_episode.py).
- Every Short caption includes "Watch the full breakdown on YouTube: <direct link to the episode>".
  Episode 1: https://www.youtube.com/watch?v=Fp4NCLi_k-I
  Episode 3: https://www.youtube.com/watch?v=EHK9LqRBihU
  Episode 4: https://www.youtube.com/watch?v=6wr0QbbNtj0 (Metricool post 436790086)
  Episode 5: DELETED by the owner (Nov 2026, misinformation); never link it. Data-center Shorts say "search RGV News" instead.
  Episode 6: https://www.youtube.com/watch?v=VAxBJ711ChE (Metricool post 441130808)
  Episode 7: https://www.youtube.com/watch?v=6_M4iVhp2XQ (Metricool post uuid -595226052810029786, live Nov 29)
  (Find a published post's links with getScheduledPosts over its date: providers[].detailedStatus holds the URL.)
- Instagram and TikTok captions don't make links clickable: keep the YouTube channel link in both profile bios.
- Schedule Metricool posts that pull from R2 one at a time: parallel downloads from the r2.dev URL can time out
  (Nov 18, 2026). A failed create makes no post, so retrying it alone is safe.

## Scripts feel a little urgent (owner rule, Nov 19, 2026; applies from Episode 4)
The goal is "watch this now, it affects your next decision", not panic. Urgency must come from real,
sourced dates, deadlines and stakes. Never invent a deadline, inflate a number or use clickbait words
("shocking", "you won't believe").
- **First 10 seconds:** say what is happening right now and why it matters to the viewer's money, with a real
  date or number. Present tense: "Right now...", "This year...", "Before the end of 2027...".
- **The question:** make it about the viewer's decision ("before you buy, build or lend here..."), not an
  abstract trend.
- **Put the clock on screen:** name the next dated milestone (a vote, a filing, a start date, a lease-up)
  and how far away it is ("that's months away, not years").
- **End every section with a forward hook** into the next one ("But that's not the part that should
  worry builders.").
- **Close with an action and a time frame:** what to check or do now, and the next date to watch.
- Keep the calm, credible tone: urgent wording, measured claims. If the sources don't support urgency
  for a point, state it plainly.
- Titles and Short hooks follow the same rule: a real number plus a time element
  (e.g. "7,500 jobs now. About 700 after 2027.").

## Shorts cadence (owner rule, Nov 19, 2026)
- Space Shorts 4 hours apart (e.g. 10:20 AM, 2:20 PM, 6:20 PM, 10:20 PM Central), not one per day.
  Keep times on :20 to avoid the top-of-hour rush. Avoid the overnight slots (after 10:20 PM, before 10:20 AM).
- Schedule each Metricool post one at a time (R2 fetches can time out in parallel).

## Narration voice: Episodes 1-3 style (owner rule, Nov 21, 2026; replaces the Nov 19 "simplify" rule)
The owner preferred the original voice. Write like Episodes 1-3 (see episodes/2026-12-port-boom/script.md):
- Full, connected news sentences with context ("This spring, with global gas supplies squeezed, Rio Grande LNG
  asked federal regulators to speed things up, and in April they said yes..."). Do not chop lines into fragments.
- Keep the specific terms, names and numbers, define a term once in passing, and keep the caveats.
- Measured asides that add judgment are welcome ("That's not a knock on the project.", "Potential is the key word.").
- Keep the light urgency from real dates and stakes (rule above), but in this voice.

## Titles (vidIQ research, Nov 19, 2026)
- The long, specific format scores best in vidIQ (92-98): "<Hook with a number>: <Question>? What Builders and
  Investors Need to Know". Shorter punchy versions scored lower (76-91), so keep the long format.
- Put a searched phrase in the first few words. Local phrases get <750 searches/mo ("Port of Brownsville",
  "Rio Grande LNG", "Rio Grande Valley real estate"); bigger ones: "starbase texas" ~12.7k, "spacex starbase" ~9.5k,
  "south padre island" ~10k, "texas real estate" ~42k (low competition), "investment property" ~28k,
  "rio grande" ~4.3k, "water crisis" ~35k, "liquefied natural gas" ~7.5k. Keep local names in the description.
- Score 2-3 candidates with vidiq_score_title before publishing (5 credits each; plan has 150/month).

## Shorts covers (Nov 19, 2026)
- Every Short gets a cover: `python3 pipeline/short_cover.py <short.json> demo/covers/<name>.jpg [frame_fraction]`
  (hook in big type + a frame from the Short, kept inside the 4:5 feed band). Upload to R2 `covers/` and pass it as
  `videoThumbnailUrl` when scheduling. Used by Instagram and Facebook Reels; TikTok ignores it on a personal account.
- Check every cover: charts and maps must show their FINAL numbers. If a frame catches a count-up mid-way, use the
  end of the chart's block instead.

## Camera in 3D shots: simple and timed to the voice (owner rule, Nov 21, 2026; replaces Nov 19 focus tours)
- The owner felt the focus tours (camera gliding bar to bar) moved too much and didn't match the narration.
  Go back to the Episodes 1-3 style: one slow, steady move per shot (start/end camera in the config), columns
  growing in story order. No "focus" key. The old focus-tour code stays in bars_shot.py but is not used.
- Never re-use overlapping ranges of the same 3D clip in back-to-back blocks: that makes a visible jump-cut
  (Episode 4 v1: n00 used 0-6.6 s and n01 restarted at 6.0 s while the columns were rising).

## Real images and clips first (owner rule, Nov 21, 2026)
- The owner wants more real photos and footage, fewer generated graphics. Target: at least a third of screen time is
  real imagery (photos with slow push/pan, real video, flyovers over real aerial imagery), with charts and 3D only
  where a number needs it.
- Sources reachable from the cloud session: Wikimedia Commons (use a generic User-Agent; throttle, it rate-limits),
  including Library of Congress / Carol M. Highsmith photos (public domain) and federal agency photos (public domain).
  Pexels, Pixabay, Flickr and archive.org are blocked from the container.
- Prefer photos of the actual place. Photos of another place used as generic b-roll carry the place in the credit
  (e.g. "Photo: Z3lvs, CC0 · Winchester, Calif."). Credit every photo on screen (author, license) and list it in the
  description; CC BY-SA photos are fine with credit.
- Never TV/news clips or outlet photos (copyright); never AI imagery of a real place.


## What works on Shorts (owner's TikTok numbers, Nov 21, 2026)
TikTok views by Short (about 15,600 total, 82 followers in the first week): channel 52 ft deep 5,934 · LNG jobs 7,500 to 700
2,730 · Starbase one road in 2,059 · SpaceX $220M for 445 acres, the catch? 1,509 · Falcon 100% to 8% 1,109 · Brownsville
homes half the Texas median 949 · farm water 2-for-1 422 · cities don't run dry first 271 · Starship catch 259 · shipyard 255.
YouTube Shorts were the reverse: Starship footage led (1,401 and 1,109), local topics trailed.
- Hooks: one hard number + a contrast, catch or question ("7,500 to 700", "the catch?", "one road in"). Avoid flat statements.
- Name a place in the hook (Brownsville, Starbase, Falcon Reservoir, Rio Hondo).
- TikTok rewards local infrastructure (ports, roads, jobs, water); YouTube rewards SpaceX/Starship. Lead each episode's Shorts
  set with one of each.
- TikTok account is personal (Metricool has no per-video TikTok data); ask the owner for a profile screenshot to check views.
- **TikTok: 2 a day, evenings only (owner approved Dec 5, 2026).** Only the 6:20 PM and 10:20 PM CT Shorts carry
  TikTok; every daytime Short (10:20, 12:20, 2:20, 4:20) goes to YouTube, Facebook and Instagram only. Evidence (last 10
  TikToks, Dec 3-5): evening posts 250-948 views, daytime 34-55 with zero likes. Put the most resident-relevant Short of the
  day (roads, traffic, bridges, local jobs, water, storms, SpaceX's local impact) in the evening slots; keep factory vacancy,
  tax zones and abatements off TikTok. Format test (Dec 5): full-screen vertical Shorts with a one-line hook (layout "full")
  on the TikTok evening slots; compare 24-hour views against the old layout before switching everything.
- **TikTok mix (decided Dec 1, 2026; owner had no preference, so the default below applies).** Investor-checklist Shorts
  (the "if you build / if you invest / if you lend / what to check" style, e.g. s91 Boca Chica timeline, s126 yard lease,
  s127 lending check, s137-s139) go to YouTube, Facebook and Instagram only: leave `tiktok` out of the social providers.
  News Shorts (a place + a number + what happened or what's next) go to all four. TikTok captions stay plain and local:
  lead with the place and the fact, no "investors/lenders" framing. Review around Dec 15 with a TikTok profile screenshot
  from the owner: if news Shorts hold up there, consider testing one checklist Short.
- **Openings decide it (Nov 21 analysis).** Top TikToks open on a line that stands alone with a place and a number ("This
  summer, the Brownsville Ship Channel was deepened from 42 to 52 feet"; "Everything at Starbase depends on one road").
  The weakest open mid-thought because they were cut from the middle of an episode ("So if cities are protected...",
  "So here's the surprising part.", "Then there's the defense industry."). Length (37-48 s) made no visible difference.
- From Episode 5 on, every Short gets its own hook line (one standalone sentence: place + number + twist), recorded by
  James as an extra clip (~100 credits) and placed first. Never start a Short on a transition word (So, Then, And, Now).
- Open on a real place in motion (flyover, aerial, map); the text card comes second.
- Make follow-ups on winners: Brownsville channel (which ships can come now), Starbase SH-4 fix, LNG jobs cliff.

## Visual style: no explainer-UI look (owner rule, Nov 25, 2026)
- The owner does not want the code-built "explainer UI" style (mock app cards, mascot, status chip, karaoke captions)
  seen in AI-tool videos. The Nov 24 test (`pipeline/ui_explainer/`) stays in the repo but is not used.
- The Blender 3D shots read as higher quality. New styles should build on that bar: real imagery, 3D terrain and
  cinematic light, not flat UI graphics.

## Fresh Blender angles every episode (owner request, Nov 24, 2026)
- The owner has seen the Brownsville-to-Starbase SH 4 flyover (demo/ep1/v_starbase_s.mp4) too many times. Don't reuse a
  flyover across episodes; render new angles instead. Library in shots/flyovers/ (outputs in demo/flyovers/):
  sh4_dusk_west (from the Gulf looking west at sunset), starbase_orbit (slow overhead arc), causeway_low (low pass along
  the Queen Isabella Causeway), pharr_bridge_top (orbit over the Pharr bridge), donna_dusk (golden hour toward Donna).
- geo_shot.py options for distinct looks: "sun" {elevation, azimuth, energy, color, angle}, "sky" (physical sky gradient:
  sun_elevation, sun_rotation, strength), "world_color", "imagery_tint", "camera.orbit" {center, radius_m, height,
  start_deg, end_deg, end_height}, "dof" {fstop}. Still one simple move per shot. Road routes: shots/ep6/routes_tiger.json.

## Flyover edges and hook repeats (Nov 27, 2026)
- geo_shot `"skirt": true` adds a huge flat plane in the map's edge colour, so the terrain edge never shows as a dark band.
  Fetch a terrain box wide enough for the camera's view (data/terrain_bridges_wide: Pharr + Donna, 4096 px USGS texture_hi.jpg).
  texture_hi.jpg via aerial_fetch.py: terrain meta width_m is in Web-Mercator metres; pass the GROUND width
  (width_m * cos(centre latitude)) and the Mercator-centre latitude, or the texture covers ~12% too much and misaligns (Dec 7, Ep16).
  Check by blending texture.jpg and texture_hi.jpg 50/50: crisp = aligned.
- Tracked labels now stay fully inside the frame and fade out as the pin nears the edge (overlay.py).
- A Short's hook visual must not repeat in the next block; swap the block inline (shorts_from_episode accepts dict blocks).
- Covers: pick the frame from the hook (frame_fraction ~0.07) so each cover shows a real place, and make every cover in a batch different.

## Posting autonomy and fixed schedule (owner rule, Nov 28, 2026; replaces "ask before posting" for Shorts)
- Shorts no longer need the owner's approval: QC them (contact sheet, covers all different, no back-to-back repeats,
  captions match the narration and sources) and schedule them directly. Brand 8063182 (RGV News) only.
- Goal: a Short in every slot, every day: 10:20 AM, 2:20 PM, 6:20 PM and 10:20 PM Central (4 a day). Keep at least
  48 hours of slots filled; check the calendar daily and fill gaps.
- Long episodes: every other day at 5:00 PM Central (Ep 7 Sun Nov 29, Ep 8 Tue Dec 1, Ep 9 Thu Dec 3, ...).
  Keep the time consistent. Episodes are still sent to the owner for review before they post.
- Supply: about 8 Shorts per episode (one hook line each), plus Episode 6 / back-catalog re-cuts with fresh hooks
  and fresh Blender angles when stock runs low.
- ElevenLabs credits (owner, Nov 30, 2026): about 200,000 available. An episode with ~12 hooks uses ~8,000-9,000, so
  credits are not the constraint: re-record a line rather than splice audio when a cut would sound unnatural, and
  re-record any line that a fact check changes. Still one take per line (generations_count 1), never a retry call.
  Old note (Nov 28): about 6,000-7,500 per episode. If a generation fails for lack of credits,
  stop new narration, tell the owner, and wait for the monthly reset; keep Shorts going from rendered stock meanwhile.

## Show the real site, say the real status (viewer correction, Nov 28, 2026)
A viewer correctly pointed out that our SpaceX data center coverage (Ep 5, Short s38) showed the Starbase launch and
production sites, while the 444-acre data center site is near the Port of Brownsville, and said SpaceX "wants to build"
it when construction was already underway.
- Before showing a place for a project, confirm where the project actually is. If the exact site isn't sourced, show the
  general area and label it as the area (no pin), never a nearby landmark that viewers will read as the site.
- Re-check status (proposed / approved / under construction) on the day of scripting, and say it plainly.
- When a viewer catches a real error: thank them, correct it in a pinned comment, and fix any not-yet-posted content.

## Accuracy gate (owner rule, Nov 28, 2026): nothing is rendered or posted until all four checks pass
1. **Claims sheet.** Every script gets `episodes/<ep>/claims.md`: one row per factual claim (number, date, place, status,
   quote, attribution) with the source and the date it was verified. A claim with no source, or with sources that
   disagree, is cut or stated as a range with both sources named. Re-verify status claims (proposed / approved /
   under construction / open) on the day of recording; things move.
2. **Say it so it can't be misheard.** The voiceover names exactly what is being claimed and where:
   - Status words are explicit: "is building", "has proposed", "approved but not funded", "under construction".
   - Places are specific when it matters: "near the Port of Brownsville, inside Starbase city limits", not "at Starbase".
   - Numbers say what they count and where they come from: "county estimates", "annualized", "by one count".
   - Anything easy to confuse is spelled out (two different tax deals, two different LNG terminals, metro vs. city).
3. **Picture matches the words.** For every block, check what is on screen while each claim is spoken:
   - A place, label, pin or map shown during a claim must be the place the claim is about. If the exact site isn't
     sourced, show the general area labeled as the area, or a neutral card, never a nearby landmark.
   - Labels baked into flyovers ("Starbase launch site", "LNG site") must not sit under narration about a different site.
   - Stat cards, kinetic text, headlines, thumbnails, Short hooks and covers must say the same thing as the narration.
4. **Captions and titles match too.** Post text, titles and hooks are checked against the claims sheet before scheduling.
Short re-cuts inherit their episode's claims sheet, plus a check that the hook line and the picture under it are accurate.

### Accuracy gate additions (audit, Nov 28, 2026)
- Capacity is not a forecast: say "could handle up to", never "are coming", for design capacity.
- "Planned" is wrong for anything already under construction; check status the day you record.
- Relative time words ("this week", "this fall", "just") must match the source date on the day the video posts, not the day it's written. RGV Business Journal URLs are /news/DD/MM/YYYY/.
- Maps: every marker sits where the thing actually is; label approximate sites "(approx.)"; never reuse a launch-site marker for a different SpaceX facility; check for overlapping labels.
- Short hooks get the same check as the episode: county, status and numbers must match the claims sheet, and the hook picture must be in the place the hook names.
- Full audit and the fixes made: audit/AUDIT_REPORT_2026-11-28.md.

### The accuracy gate is a hard step (Nov 29, 2026): nothing renders or schedules without a PASS
Order for every episode: research → `claims.md` → script → **gate** → record → build → **gate** → schedule.
- `python3 pipeline/accuracy_gate.py episodes/<ep> --post-date YYYY-MM-DD --shorts` must print PASS before
  recording, again before scheduling, and again within 3 days of each post (the daily check does the last one).
- What it enforces: a claims row with a source and a check date for every narration line and Short hook; fresh
  re-checks (3 days) for status, forecast and time words; a status row for every risky word ("planned", "approved",
  "just", "this month", "expected"...); no line that names one county or country over pictures that are all
  somewhere else; no data center talk over launch-site footage or labels. A flagged picture that a person judges
  correct gets a `visual-ok` row saying why.
- Retro-tested Nov 29: it catches the Ep5 / s38 SpaceX site error, the old s43 Hidalgo-for-Cameron hook, and the
  s59 Donna-for-Reynosa hook. It caught the Ep8 "across the river" line over a Weslaco aerial and the Ep7
  unemployment line that had gone stale (Brownsville rose to 6.1% in October; the line now says "In September").
- The gate can't judge everything: still read each line aloud against the picture before scheduling, and treat a
  number you can't re-confirm the same day as a number you cut or soften.

## Owner rule, Nov 29, 2026: fact-checked = approved
- Anything that passes the accuracy gate (claims sheet + fresh re-checks + picture checks + a frame-by-frame QC look)
  is approved to post. Episodes no longer wait for the owner's review: build, gate, QC, schedule in the fixed
  every-other-day 5:00 PM slot, then send the owner the file, the post id and a short summary of what was checked.
- If a fact can't be confirmed, cut or soften the line; if something changes after scheduling, fix the post
  (updateScheduledPost) or pull it to draft and tell the owner.
- Shorts payloads: publish/make_ep<N>_shorts.py <youtube_url> (captions written from claims.md). Episode 9 is
  Metricool post 446544202 (Dec 3, 5:00 PM).

## Using Metricool's unlimited posts (owner choice, Nov 29, 2026): carousels, Stories, 6 Shorts a day
- **Shorts: 6 a day** at 10:20 AM, 12:20 PM, 2:20 PM, 4:20 PM, 6:20 PM and 10:20 PM Central (12:20 and 4:20 added
  Dec 2). Supply: ~12 Shorts per episode (8 base hooks + 4 extra hooks, each with its own claims row), so one episode
  every other day fills the calendar. Extra hooks: `publish/make_extra_shorts.py` (s69-s80 pattern). Never put the
  same picture back to back across the day; mix episodes in the extra slots.
- **Carousel: 1 a day** (Instagram + Facebook, 12:00 PM or 8:00 PM), 4-6 fact slides from one episode:
  `python3 pipeline/carousel.py publish/carousels/<name>.json --post-date YYYY-MM-DD`. Every slide names its
  claims.md row; the build refuses stale or unsourced rows (same freshness rules as the gate). Post with
  providers facebook + instagram, instagramData type POST, slide URLs in order. Log ids in publish/carousels_scheduled.txt.
- **Story on episode days** at 5:10 PM (just after the episode): config kind "story", no slides, aerial background with
  the thumbnail inset; facebookData/instagramData type STORY, no text.
- Captions that contain status words (pending, under construction, still raising) get re-checked within 3 days of
  their post date, like narration. If a check fails, edit the post (updateScheduledPost) before it goes out.
- Schedule one Metricool call at a time and log each id right away (worker restarts drop parallel calls); check
  getScheduledPosts for an existing post before any retry.
- Shorts reuse episode lines days later (added Nov 29): the gate FAILS a reused line with "this month"/"this week"
  when the post date falls in a different month/week than the fact, and WARNS when a reused line repeats the hook.
  Fix by cutting the sentence out of the existing audio (ffmpeg at a silence gap; new narration id like n20s with
  its own claims row) rather than re-recording. Cut a repeat that adds nothing new; keep one that adds facts or a caveat.
- A Short's burned-in source line and its caption must name a source for every fact the Short shows or says, including
  facts from reused episode blocks (s69, s74 and s75 were missing one on Nov 29; fixed before posting).

## Stay neutral (owner rule, Nov 29, 2026)
- SpaceX/Musk stories draw both fans and critics; that's why they get views. We report, we don't take sides.
- No opinions about Musk or any public figure, and no "what if X left/collapsed" hypotheticals. Report what was
  decided, built, spent or voted, by whom, with sources, and what it means for land, rents and loans.
- Quote both sides only when they are on the record (e.g. a vote: who voted yes and no). Hooks and titles state facts,
  never loaded words ("disaster", "genius", "betrayal").
- A news story's publication date is not the date of the event (Nov 29: Ep9 said Texas LNG asked "on November
  twentieth" because MyRGV reported it then; the filing was Sep 28, with the Energy Department, not FERC). In claims.md,
  date the event itself and name the agency from the primary record (Federal Register, docket, filing).

## Headlines say no more than the source (owner rule, Nov 29, 2026: "don't do any misleading stuff like that ever again")
Short s41's hook and title said "SpaceX warns it could leave Cameron County"; SpaceX had said it could send *future
investment* elsewhere. Viewers read it as SpaceX leaving the Valley. Earlier: s38 "TAX BREAK: DENIED" (hearing not
scheduled; city hearing pending), s40 "FREEZES ... IN LIMBO?", s52 "STUCK" (source: funding "hit a snag").
- `python3 pipeline/headline_check.py --short <config>` / `--payload <json>` / `--all` checks on-screen hooks, YouTube/
  Facebook/TikTok titles and the first sentence of captions for strong words (leave, denied, frozen, cancelled, dead,
  lost, warns, crisis, record, lowest, approved, confirmed...). Each one needs a `hook:<short_name>` row with status
  `headline-ok` that quotes the source's own words and mentions every strong word used; otherwise rewrite.
- The payload scripts (publish/make_ep*_shorts.py, make_extra_shorts.py) run it automatically and delete their output
  if it fails, so a failing title can't be scheduled. Episode titles and carousel covers get the same check by hand.
- Use the source's verb: "could send future investment elsewhere", not "could leave"; "declined to schedule a hearing",
  not "denied"; "funding hit a snag", not "stuck". Name who and when ("the Valley lost ~700 jobs in Q3", not "700 jobs
  lost" next to "$41B in projects"). Don't pair two facts in a headline so they read as cause and effect unless the
  source says so. A question mark doesn't fix a misleading headline.
- Read hooks the way a stranger scrolling past would: if the top line alone could be repeated as a false claim
  ("SpaceX is leaving"), rewrite it.

## Daily episodes (owner, Nov 30, 2026: "work on more episodes and post more stuff")
- From Fri Dec 4: one episode every day at 5:00 PM Central (Ep9 Dec 3, Ep10 Dec 4, Ep11 Dec 5, Ep12 Dec 6 ...).
- Shorts: 7 a day (10:20, 12:20, 14:20, 16:20, 18:20, 20:20, 22:20). Each episode brings ~12 fresh hooks recorded for
  the Short (not cut from episode lines), so supply runs ahead of slots; keep the best, rotate episodes so the same
  topic doesn't post back to back.
- Per episode: a carousel (12:00 next day or 20:00 same day) and a Story at 17:10.
- Plan topics a week ahead in publish/episode_plan.md; no topic repeated within 14 days; neutral; same accuracy gate,
  headline check and frame-by-frame QC as before. Speed never overrides a failed check: hold the post instead.

## Disk and build chains (Nov 30, 2026)
- smooth.py needs ~4 GB of temporary PNGs per flyover (the _x2 and .mp4.frames folders; it deletes them on success).
  Two smooths at once ran the disk out on Nov 30. Run renders and builds in ONE sequential chain (demo/chain.sh pattern),
  launched with setsid nohup, and check `df -h /` first (keep 8 GB+ free).
- After an episode posts, delete its frame folders and episode*_build folder (the final mp4s stay); old frame folders are reproducible.
- After any disk-full or crash, check frame folders for empty/truncated PNGs before resuming (geo_shot skips files that exist):
  python3 -c "from PIL import Image;import glob,os;[os.remove(f) for f in glob.glob('<frames>/f*.png') if os.path.getsize(f)<50000]"
  and confirm each smoothed flyover is the expected length (12 s render x2 = 24 s). Ep12's first build failed on a 2.7 s flyover (frames 33-36 damaged).

## Don't reuse 3D animations across episodes (owner, Nov 30, 2026)
- Viewers noticed the Falcon Reservoir "water draining" flyover about six times (Ep1, Ep2 x3, Ep5, Shorts s4/s23/s43).
- Rule: each Blender flyover/animation belongs to ONE episode and that episode's own Shorts. A new episode gets its own new angle;
  if a render doesn't work out, use still aerials (photos may be reused with a different crop) rather than an old animation.
- Within an episode, use one animation at most 3 times (different segments).
- The accuracy gate enforces it: FAIL "animation reused from another episode", WARN "animation used N times in this episode".
- Ep8 (posting Dec 1) was fixed on Nov 30: the reused Pharr bridge orbit and Donna dusk flyovers were replaced with aerial photos.

## Lively mode: animated cards + light sound design (owner asked Dec 6, 2026: "make the videos a little more entertaining")
- Every new long-form timeline sets `"lively": true` (first used on Ep14, Madeira). `pipeline/lively.py`:
  card titles appear first, then each list item / stat line / timeline point slides up as the narrator reaches it
  (keyword-matched to the narration text, evenly spaced when no match); the card background drifts slowly; a quiet
  synthesized whoosh on each cut and a soft tick on each reveal (no third-party audio). Card text is unchanged, so
  the accuracy gate result is unchanged.
- Timing rules (fixed after Ep14 QC, Dec 6): a stat card's big number shows at 0.7 s (it doesn't wait for the
  narrator); the first item of any card shows by ~2.3 s; every item is on screen at least 1.5 s before the card ends
  (the first Ep14 render pushed the Estrella card's lines into its last 0.8 s, so they were never readable).
  QC every lively render with a 1-fps contact sheet over each card block and check the last frame of each card shows
  every item.
- This is how cards meet the "Always moving" rule above. It is not the rejected explainer-UI look: same card design,
  no mock UI, no karaoke captions.
- Next step (not built yet): cut away from long card blocks (>12 s) to the episode's own aerials/flyover after the
  last reveal, so no single card holds the screen past ~10 s. It has to go into the timeline (make_timeline.py) so
  the gate's picture-vs-words check sees it.
- Samples: demo/lively_test/ep14_before_sample.mp4 vs ep14_lively_sample.mp4. The static Ep14 render is kept at
  demo/ep14/episode14_static_v1.mp4.

## Variety (owner asked Dec 6, 2026: a viewer said they'd seen "an LNG video too many times")
- What happened: each episode's Shorts were dropped into the next free slots as a batch, so Dec 6 had four LNG Shorts in
  a row plus two refinery Shorts (all six from Ep9), and two more LNG Shorts were set for the next morning. LNG had
  also been in Ep7, Ep9 and 4 earlier Shorts. Several Ep9 Shorts reused the same ship-channel flyover.
- Fixed Dec 6: 5 Shorts (11 posts) parked as drafts or moved (publish/variety_moves_dec6.txt); open slots refilled from other
  episodes by the Shorts tasks.
- Every scheduling step now runs `python3 publish/variety.py <getScheduledPosts dump> --add <slots.json>` and
  schedules only on VARIETY_OK. Rules: no same topic in two consecutive Short slots; max 2 per topic per day; 3+
  topics on a day with 4+ Shorts; fatigued topics (LNG) max 1 a day and 2 per 7 days. Topic keywords live in
  variety.py (TOPICS); add a topic there when a new episode starts.
- Interleave: a day's Shorts come from several episodes, never one episode's batch. Same flyover/photo not within
  2 days.
- Episode topics: check the last 14 days before picking the next topic. Brownsville port/LNG has been covered
  heavily; favor Hidalgo, Starr and Willacy counties and non-port subjects (schools, health, agriculture, small
  business, housing, roads, water) unless there's real news (e.g., Rio Grande LNG's first cargo would be news).

## Trust: AI label plus visible sourcing (owner decision Dec 7, 2026)
Viewers told the owner the AI label makes them assume the content is unreliable. Two standing rules:
1. **Opening line.** Every episode description starts (right after the title line, which is stripped for the post text)
   with `trust_line.TRUST_LONG`. Short captions (owner, Dec 8): the hook/title line FIRST, then `trust_line.TRUST_SHORT`
   as the second paragraph, so the feed shows the hook and the disclosure together (pipeline/post_rules.py).
   The make_epN_shorts.py builders add it, and `headline_check.py --payload` FAILS a new Short caption without it in the first two paragraphs.
   Episode description templates carry it under `{title}` (see episodes/2026-12-mcallen-health/description_template.md).
   Keep the wording accurate: our numbers come from public records AND news reports.
2. **On-screen source tags.** Every new long-form timeline sets `"source_tags": true` (alongside `"lively": true`).
   The block's `credit` ("Source: ...") then shows as a SOURCE pill at the top of each stat/list/timeline card, on
   screen from the card's first frame, instead of the small corner line. Blocks that mix a card with photos keep the
   corner line. Shorts keep their own source line under the captions (unchanged). First used on Ep15.


## Engagement (owner, Dec 8, 2026: "make those changes")
Numbers behind it (Nov 15-Dec 8): TikTok median ~300-600 views with breakouts of 10K-27K (bankruptcies, "SpaceX warns it
could leave", a $4B AI campus with no tax breaks, a ship channel deeper than Houston's); Instagram Reels median ~110 views,
~50% skip in 3 s, 2 comments across 80 Reels; YouTube long-form 6-200 views; the only real-footage Short was our best on YouTube.
1. **Both audiences.** See "Audience and angle". Abstract data Shorts (vacancy %, acreage) and checklists underperform:
   at most one builder/lender checklist Short per episode, and frame data as what it means for people here.
2. **First 2 seconds.** Hook narration and hook text lead with the tension or stakes (a named player, a change, a number
   that matters to residents), not with setup. The on-screen hook is visible from frame one.
3. **End on a question** residents or investors can answer from their own experience (neutral, never a leading or political
   question, never asks people to share personal health, money or immigration details). Two forms:
   - on screen: short config `"question"` (<= ~36 characters), drawn over the top of the video band for the last 5 s;
   - caption: `QUESTIONS = {name: text}` in the builder, inserted before the YouTube link by post_rules.
4. **Instagram only at 12:20, 18:20 and 22:20** (post_rules drops it from other slots). Facebook and YouTube keep all six.
5. **Comments.** Replies must come from the channel within the first hour where possible.
   - YouTube: Claude can reply through vidIQ once the owner connects the RGV News channel to vidIQ with owner access.
     vidIQ requires the owner to approve the exact reply text for each reply: Claude drafts, owner approves, Claude posts.
   - TikTok, Instagram, Facebook: no reply tool. Claude can read TikTok/Instagram comments through vidIQ (paid credits)
     and drafts replies for the owner to paste.
   - Reply rules: factual, short, sourced (point to the description), neutral, thank corrections and fix real errors fast;
     don't argue, don't engage insults, never share or ask for personal information.
6. **Spanish:** not on this channel. A separate Spanish-language channel is a possible later project (owner, Dec 8).

## Visual refresh (owner, Dec 9, 2026: "update the pictures and blender animations and clips again")
The owner found three things stale: straight-down satellite stills, look-alike golden-hour flyovers, and identical navy
cards. From Ep16 on:
1. **Pictures: ground level first.** At most 1-2 top-down USGS stills per episode. Search Wikimedia Commons through its
   API (generator=search, prop=imageinfo|extmetadata; pause 4 s between calls, back off on 429) and keep only CC0, public
   domain, CC BY or CC BY-SA JPEGs, landscape, >= 1600 px. Download the **1920px thumbnail** (Commons refuses bulk
   originals). Save to assets/photos/<ep>/ground/ with credits.json ("<place> · Photo: <author>, <license>"), show
   that credit on screen, and label a photo only with what its file description supports (never call an existing
   building a planned project; say "Pictured: existing ...").
2. **Blender: two shots per episode in two different styles, none used in the previous 3 episodes.** Menu
   (log the style in episode_plan.md):
   - *Road map*: `imagery_duotone` navy map + glowing roads that draw themselves (Census TIGER roads via geopandas,
     e.g. data/tiger_48215), slow high orbit, labels from 45%. Never draw an unconfirmed route (SH 68 etc.).
   - *Morning orbit*: low orbit with cool morning light and light depth of field over a small high-detail terrain
     (terrain_fetch zoom 15 + aligned aerial_fetch texture_hi; check the 50/50 blend).
   - *Golden-hour flyover* (the old default): at most every third episode.
   - New styles welcome (night palette, split-screen then/now, animated boundaries from official GIS).
   OpenStreetMap's Overpass API doesn't respond from the container: no 3D buildings from OSM.
3. **Cards: on pictures, not flat navy.** Card specs take `"bg"` (photo path, or {"video": path, "t": s} for a
   Blender still), `"bg_mode"` ("side": text left, picture right; "full": darkened everywhere), `"bg_focus"` and
   `"footer"` (the photo credit). Use `"type": "bars"` for any before/after or A-vs-B numbers (bars grow and count up
   as the narrator reaches each row). Aim for no more than 3 plain navy cards per episode. Short hooks use a ground
   photo or a Blender clip, not a satellite still.
First used on Ep16 (episodes/2026-12-edinburg-growth/make_timeline.py; v1 kept as make_timeline_v1.py).

## Close-up maps and no heavy reuse (owner, Dec 10, 2026: "use closer, more zoomed in maps instead of like always the high flyover. try to be more creative and don't reuse anything too much")
Enforced by `pipeline/visual_check.py` (runs inside the accuracy gate; hard FAIL from Ep17 on, report-only for older episodes).
1. **At least 2 close, street-level maps per episode** (view about 1 km across or less: roofs, cars, street names).
   - `python3 pipeline/closeup_zoom.py <config.json>`: a drop-in zoom over real USGS aerials (~0.6 m/px, nested so it
     stays sharp) from ~5 km to ~650 m, with real street names (Census TIGER/Line) and a pin. Vary `grade` (day/dusk/mono),
     `drift_deg`, start/end widths and the pin between shots. Example: shots/test/closeup_edinburg.json.
     TIGER roads exist for Hidalgo (data/tiger_48215); fetch the county's tl_2024_<fips>_roads for others (Cameron 48061).
   - Or a low Blender orbit: radius <= ~600 m, low height, texture_hi from aerial_fetch.py for a ~1.5 km box.
   - Pin text says only what sources support ("Pictured: area around ..."); never pin an unconfirmed project site.
2. **At most 1 wide/high flyover per episode**, and never as a Short's first shot. Short hooks open close, on a
   ground photo, or on a card, never on a top-down still or a high flyover.
3. **Reuse limits:** no picture or clip from another episode (photos too, not just animations); the same picture or
   clip at most 2 times in an episode (Blender stills count against their clip); at most 2 top-down satellite stills.
4. **Log every new map/3D clip in publish/visual_ledger.json** with framing (close/mid/wide) and style; vary the style
   from the previous 2 episodes (close-up zoom, low orbit, road map, night palette, split-screen then/now, animated
   official boundaries, ground photos with slow push-ins).

## TikTok-native test (owner, Dec 10, 2026: "custom videos for the different platforms"; TikTok momentum slowed)
Diagnosis (Nov 20-Dec 10, 70 TikToks): the median held at ~535 views; what vanished were breakouts (6 videos >5K before
Dec 2, 1 after). Breakouts were new, local, contested, concrete (trucking bankruptcies 27K; SpaceX tax "to be clear" 24.6K;
Fluidstack 13K; port deepening 10.5K). Abstract macro (Reynosa vacancy, USMCA) did 57-534.
The test (2 weeks, Dec 11-24): TikTok's two evening slots get TikTok-only cuts; regular Shorts keep FB / IG / YouTube.
- Format: full-screen (`"layout": "full"`), 25-35 s, its OWN script (3 lines recorded as tNN in the episode's
  narration.json, with claims rows): line 1 = the tension in one breath; line 2 = the two sourced facts; line 3 = the
  catch + a question + "follow for what happens next". Big hook text for 3.5 s, series tag (`"series": "VALLEY WATCH #n"`,
  or "YOU ASKED" for replies to viewer comments, no handles shown), close-up maps or photos (never a high flyover),
  `"end_text": "Follow RGV News for the next one"`. Configs: episodes/<ep>/tiktok/*.json; media R2 tiktok/<day>/.
- Topic pick: new + local + contested + something people drive past. Skip slow macro on TikTok (keep it for YouTube).
- One "YOU ASKED" reply video a week from real viewer comments (first: desal vs Laguna Madre, Dec 11).
- Build captions with publish/make_tiktok_cuts.py (writes publish/tiktok_cuts.json = payloads + the slot register);
  pipeline/post_rules.py drops TikTok from any regular Short in a registered slot. Gate + headline check as usual.
- Scheduled (first batch): Dec 11 18:20 #1 Starbase $0 city tax; Dec 11 22:20 YOU ASKED desal; Dec 12 18:20 #2 Weslaco
  $33M; Dec 12 22:20 #3 county no / city yes; Dec 13 18:20 #4 Pharr $106M (ids in publish/tiktok_cuts_scheduled.txt).
- Measure on Dec 17 and Dec 24 (TKPO07 views, TKPO10 shares, TKPO09 comments, TKPO13 full-watch rate) against the
  ~535 median and the regular-Short TikToks; keep, change or drop the format.

## Chunked episodes: every section opens on its own hook (owner, Dec 10, 2026; starts with Ep20, Dec 14)
Owner asked to build the long videos as chunks so each one splits cleanly into a Short with its own opening hook.
- Write each Part as a SELF-CONTAINED chunk of ~30-50 s (2-4 narration lines). It must make sense to someone who
  saw nothing before it.
- The FIRST line of every chunk is a tension line that works both inside the episode and as a Short hook: place +
  number + the catch, one breath, no hype ("Phase two was expected to go out for bids this fall. We couldn't find a
  contract."). Not "you won't believe" clickbait; the long video must still flow.
- No back-references inside a chunk ("as we said", "that plant", "it"): re-name the place/thing and the key number
  in a short phrase.
- The LAST line of every chunk ends on a clean, complete thought (a Short can end there), ideally the open question.
- Mark chunks in narration.json with "chunk": "<short_name>" on each line; a Short config is then just its chunk's
  blocks (first block = the hook line, opening on a close-up or ground photo; never a wide shot or top-down still).
- Separate hNN hook recordings only where a chunk's opener isn't strong enough (target 0-2 per episode, plus the
  cold open). TikTok-native tNN lines stay separate (different format).
- Claims: the chunk's hook line is an episode line, so its claims rows double as the Short's. headline_check still
  runs on every Short title.
- Episode length stays ~4-5 min (6-8 chunks incl. cold open and watch list); the cold open is the episode's hook and
  the "what it means" + watch list chunks can be Shorts too.

## Education & health beat (owner, Dec 11, 2026)
Owner: "post more about UTRGV ... medical institutions ... schools in the RGV."
- At least 2 of every 7 episodes are education or health: UTRGV (enrollment, School of Medicine, research, campuses,
  tuition, the $160M biomedical center), school districts (enrollment, budgets and layoffs, closures, bonds, ratings,
  charters vs. ISDs, teacher pay), and medical institutions (UTRGV School of Medicine and residencies, DHR Health, Valley
  Baptist, the UH + DHR research center, Texas A&M Health in McAllen, the Harlingen VA clinic, nursing pipeline).
- Same story twice is still not allowed: each episode needs a new angle vs. Ep15 (health jobs) and Ep16 (UTRGV center).
- Shorts: when filling open slots, prefer queued education/health Shorts that pass the gate (e.g. Ep15 s146 UH+DHR,
  s150 nurses, s145 hospital license) and keep variety.py happy (health_jobs max 2/day).
- Sources: district board agendas/budgets (BoardBook), TEA data (enrollment, ratings), Texas Tribune Schools Explorer,
  UTRGV newsroom, UT System regents agendas, KRGV/RGV Business Journal/Rio Grande Guardian. Name the agency or district
  from the primary record; schools: never name or show students.

## City Hall Watch beat (owner, Dec 16, 2026)
Owner: find what RGV city commissions and county commissioners courts are discussing and deciding (example:
McAllen spending on a new city golf course), pick the meaningful items, and add them to RGV News one by one.
- Register: publish/civic_watch.md (rules, bodies to sweep, items with LEAD -> VERIFIED -> USED status).
- Sweep weekly (Mondays in the daily check) plus whenever a big vote is reported; add new items to the register.
- Output: a "CITY HALL WATCH #n" episode about every 7 days (4-5 items as self-contained chunks: body, date,
  dollar amount, vote and dissents, what happens next, who pays), plus single-item Shorts/TikTok cuts for
  contested local votes (fees, rates, tax breaks, rezonings).
- Money: say how it is paid for only as the record says. Never say taxes or fees will rise unless a source does;
  otherwise "the city hasn't said whether ...". Give both sides of any objection. AI meeting summaries are leads,
  never on-screen sources.

## Environmental economics beat (owner, Dec 17, 2026)
Owner: "incorporate some environmental economics into future videos. Not too many." Register and rules: publish/enviro_econ.md.
- About one chunk every 3-4 episodes where it fits; a full episode at most every 2 weeks (not before Ep28); at most 2 Shorts/TikToks a week.
- Money first (fees, premiums, losses, cost per acre-foot), who pays and who benefits, estimates attributed, both sides' numbers, no advocacy.
