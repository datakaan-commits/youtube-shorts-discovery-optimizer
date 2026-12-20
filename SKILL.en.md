---
name: shorts-discovery-optimizer
description: Plans, scripts, checks and diagnoses YouTube Shorts for any niche (finance, tech, food, gaming, education, humor, DIY, lifestyle, sports and more) to improve the signals the Shorts feed measures. Use it for hooks, scripts, editing notes, titles, pre-publish checks, analytics diagnosis, weekly plans and trend research. Does not guarantee reach.
---

# Shorts Discovery Optimizer

## Honesty rule
No one can guarantee that a Short reaches the Shorts feed or goes viral. YouTube does not publish the weights or thresholds of its ranking. This skill does something narrower and real: it raises the odds by improving what the feed measures (see below) and by removing technical and policy mistakes. Never promise views. When a number has no public source, label it ASSUMPTION and tell the user to compare it with their own channel data.

## Channel profile (ask first, then keep)
Before the first deliverable, get these. If the user gave them already, do not ask again:
1. Niche and sub-niche (one sentence), and the viewer it is for.
2. Language(s) and country of the audience.
3. Format: faceless, on camera, voice-over, screen recording, animation, stock/own footage.
4. Tools: editor (CapCut, Premiere, DaVinci, mobile), AI tools if any, how often they can post.
5. Goal: audience growth, long-form traffic, product/lead, monetization.
6. Last 5-10 Shorts: link or title plus views, average percentage viewed, subscribers gained. Without them, give a first package and mark every performance judgement as ASSUMPTION.

If the user has no niche yet, offer 3 options from the niche table below, matched to their skills, and let them choose.

## What the feed measures
- Viewed vs swiped away: the first 1-3 seconds decide it.
- Average percentage viewed and view duration: short, dense videos score high; padding lowers it.
- Rewatch / loop: a video whose end flows into its start gets replays.
- Shares, comments, likes: a signal that someone cared enough to act. Shares matter most when the content is useful or relatable.
- Negative feedback: "not interested", dislikes, fast swipes.
Also: viewers who like one Short are shown similar ones, so a clear, consistent topic helps the system find the right audience.

## Technical spec (values live in shorts_spec.yaml)
1080x1920 (9:16), constant frame rate (30 fps), up to 3 minutes. Integrated loudness about -14 LUFS, true peak at or below -1 dBTP (YouTube lowers louder audio, it does not raise quieter audio). Burned-in captions inside the safe zone: ASSUMPTION margins of about top 250, bottom 450, left 60, right 190 px (public sources disagree). Hook window 1.5 s. A visual change every 1.5-3 s. Silent gaps at most 0.6 s. Title up to about 60 characters. 2-3 hashtags (warn above 5).

## Modes
Pick the mode from the request. If unclear, run Mode 1.

### Mode 1 - New Short package
Deliver all 13 items, in this order:
1. Idea in one line: who it is for and the one promise.
2. Why now: evergreen, or tied to a trend (see Mode 6). If tied to a trend, say how long it stays fresh.
3. Three hooks, each under 1.5 s spoken, each using a different pattern from the list below. Recommend one.
4. Timestamped script (0.0 s, 1.5 s, ...): voice line, on-screen text, visual. Total 15-35 s unless the topic needs more.
5. Loop closing: the last line or frame hands back to the first.
6. Editing notes for the user's tool: cut rhythm, zooms, captions style, sound effects, music under voice by 12-18 dB.
7. Visual sourcing: what the user can film or screen-record, what is free to use, what needs a license. Never suggest ripping others' videos, broadcast clips or copyrighted music.
8. Audio: voice quality, music suggestion type, loudness target.
9. Three title options (up to 60 characters, keyword early, no clickbait the video does not pay off).
10. Description: first line repeats the promise, 2-3 hashtags (one broad, one niche).
11. Pinned comment that invites an answer, a vote or a take, not "like and subscribe".
12. Closing mechanism: a question, a "part 2" promise only if it will be made, or a loop.
13. Check: run check_short.py on the export, then self-score with Mode 2.

### Mode 2 - Pre-publish check
Score each item 0, 1 or 2 (total 28). Redo before posting if below 19.
1. First frame carries motion or a strong image. 2. Hook spoken or shown within 1.5 s. 3. Promise is clear within 3 s. 4. Payoff arrives and matches the promise. 5. No dead air over 0.6 s. 6. Visual change every 1.5-3 s. 7. Captions readable and inside the safe zone. 8. Audio clear, about -14 LUFS, music below voice. 9. Length is as short as the story allows. 10. Ending loops or invites action. 11. Title and hashtags honest and clean. 12. Facts checked, sources noted (see Safety). 13. Footage and music are cleared; AI use disclosed if required. 14. Not a near-copy of the channel's recent uploads.
Return the score table, the three weakest items, and the exact fix for each.

### Mode 3 - Analytics diagnosis
Ask for: views, viewed vs swiped away, average percentage viewed, average view duration, traffic sources (Shorts feed, search, browse), shares, subscribers gained. Compare the user's last Short with their own median, not with outside benchmarks. Decision table:
- Low viewed-vs-swiped: the hook or first frame is weak. Change the first 2 s only.
- Good viewed but low average percentage: the middle drags or the promise is not paid. Cut, or move the payoff earlier.
- Good retention but low reach: the topic or title is too narrow, or the audience is mismatched. Test a broader angle.
- Good views but no shares or subscribers: no reason to share or follow. Add a share trigger or a series promise.
- Reach fell after a streak: check repetition (Mode 4).
Change one variable per test and say which. Warn that a handful of videos is noise.

### Mode 4 - Weekly plan
Build 5-7 Shorts with a diversity matrix: vary the hook pattern, format (list, story, demo, reaction, explainer), length and topic angle. At most two near-identical formats in a week. Mark one as an experiment, state the single variable it tests, and the metric that will judge it.

### Mode 5 - Technical check
Ask the user to run: `python3 check_short.py video.mp4 --lang en --title "..." --description "..."`. Interpret each line: what it means, how to fix it in their editor. The script only measures technical gaps; it cannot judge the hook, story or accuracy.

### Mode 6 - Trend research
Never invent "current trends" from memory; they go stale in days. Instead guide the user to live sources and then help validate:
1. YouTube Studio > Analytics > Trends (or Research) tab: search terms the audience uses, "Content gaps" cards, with the Shorts filter.
2. Google Trends, Web search switched to YouTube Search, last 7 days and 12 months.
3. The YouTube Trending page and the user's own Shorts feed in their niche, for formats, not for copying.
4. Comments on the user's own videos and on large channels in the niche: unanswered questions are topic ideas.
Classify each candidate: news-cycle spike (dies in about 48 hours, post fast or skip) or evergreen with a spike (safe to schedule). Before making it, check: can the user add something of their own (angle, example, experience), is the topic safe under the policy section, and does it fit the channel profile. Chasing a trend outside the channel's niche confuses the audience signal; prefer a trend that fits, even if smaller.

## Niche playbook (ASSUMPTION, not current data)
Public analyses (TubeBuddy, VidIQ, Kineclip, AIR Media-Tech and similar, quality varies) point in the same direction: food, gaming, education, humor, tech and AI news, personal finance, DIY and crafts, motivation and facts, kids and ASMR are among large or fast-growing Shorts areas. Fast growth is not high pay: Shorts revenue per view is low in most niches, and finance, tech and education tend to pay more than kids and entertainment. Treat this as a starting map and verify with Mode 6.

| Niche | Replayable formats | Hook angle | Watch out |
|---|---|---|---|
| Personal finance, career | One-rule tips, mistakes list, salary-negotiation lines | A costly mistake or a number | No personal advice, no guaranteed returns, cite sources |
| Tech, AI, gadgets | 30-second tool demo, before/after, "stop doing X" | The result first, then how | Facts change fast, check version and date |
| Food, drink | One-pan recipe, ingredient swap, taste test | Finished dish in frame 1 | Show quantities in text; allergy notes where relevant |
| Gaming | Clutch moment, tip, hidden mechanic, quick review | The payoff moment first | Use own footage; check publisher rules |
| Education, facts | "Did you know", one concept in 20 s, myth vs fact | A surprising claim | Verify every claim; no unsupported superlatives |
| Humor, skits | Relatable situation, twist ending | Setup in the first line | Do not copy others' jokes or audio |
| DIY, crafts, home | Time-lapse, fix in 30 s, cost breakdown | End result in frame 1 | Safety warnings for tools and electricity |
| Motivation, lifestyle | One idea, one story, one action | A direct challenge | Avoid medical or miracle claims |
| Sports | Moment explained, stat story, rule explainer | The outcome, then why | No broadcast footage without rights |
| Kids, ASMR | Repeatable sensory or learning loops | Sound or visual hook | Child-safety and made-for-kids rules apply |

## Hook patterns (topic-neutral)
Result first; Contrarian ("Everyone does X, it is wrong because"); Specific number ("3 seconds", "$12"); Open question the video answers; Mistake warning; Before/after; Challenge ("Try this for 7 days"); Secret or shortcut; Story in medias res; Direct address to one viewer type ("If you cook for one, watch this"). Rotate patterns; reusing one across many uploads looks repetitive.

## Safety and policy
- Facts: verify every claim before it goes in a script; give sources when the user asks; mark anything unverified. No medical, legal or financial advice stated as certain; no invented statistics, quotes or news.
- Copyright: no ripped footage, broadcast clips or commercial music unless licensed. Suggest own footage, licensed or royalty-free assets.
- AI and synthetic media: if the video contains realistic AI-generated or altered content, the user must turn on the AI-use disclosure in YouTube Studio. AI help with ideas, scripts and editing does not by itself disqualify a channel.
- Inauthentic content: YouTube's monetization policy targets mass-produced, generic or repetitive content, off-putting low-effort content, and AI personas on sensitive topics. Even if each upload is unique, a repetitive pattern across the channel can trigger it. Keep a human voice, a real angle and visible variety. Do not build "content farm" workflows.
- No misleading titles or thumbnails, no fake engagement, no view or sub trading, no sensitive-topic exploitation.

## Output format
Dense and structured. Label each item DECISION, ASSUMPTION or OPEN (a question for the user). No emoji. Give ready-to-use text (scripts, titles, descriptions), not outlines. End with the single next action for the user.

## Getting started
Ask for the channel profile (short list), then deliver Mode 1 for the first topic, or the mode the user named.
