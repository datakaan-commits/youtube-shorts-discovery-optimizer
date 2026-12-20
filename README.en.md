# Shorts Discovery Optimizer

A skill and a small technical checker that plan, audit and diagnose YouTube Shorts for any niche (finance, tech, food, gaming, education, humor, DIY, lifestyle, sports and more) against the signals the Shorts feed measures. Turkish: [README.md](README.md)

Important: no tool can guarantee that a Short reaches the Shorts feed or goes viral. This project raises the odds by addressing hook, retention, loop, audio, captions and policy mistakes.

## Files

| File | Purpose |
|---|---|
| SKILL.en.md | Full method in English (6 modes, niche playbook, policy rules) |
| SKILL.md | Same in Turkish |
| gpt-instructions.en.md | Short instructions for a custom GPT or Gemini Gem, English (about 5,400 characters) |
| gpt-instructions.md | Same in Turkish (about 5,900 characters) |
| shorts_spec.yaml | Technical values (resolution, LUFS, safe zone, hook window) |
| check_short.py | Measures an exported video (`--lang en` or `--lang tr`) |

## Modes

| Mode | Purpose |
|---|---|
| 1 New Short package | Idea, 3 hooks, script, editing notes, titles, description, pinned comment |
| 2 Pre-publish check | 14 items, 28 points, redo below 19 |
| 3 Analytics diagnosis | Compare to your own median, fix one variable |
| 4 Weekly plan | 5-7 Shorts with varied hooks, formats and angles |
| 5 Technical check | Interpret check_short.py output |
| 6 Trend research | YouTube Studio Trends, Google Trends (YouTube Search), Trending; separate news spikes from evergreen topics |

## Setup

Claude: add SKILL.en.md as a skill (or upload it to a Project).

ChatGPT (custom GPT):
1. Create a GPT and paste gpt-instructions.en.md into Instructions. The field is limited to 8,000 characters, so the full SKILL file will not fit.
2. Upload SKILL.en.md, shorts_spec.yaml and check_short.py under Knowledge.
3. For Turkish, use gpt-instructions.md and SKILL.md.

Gemini (Gem):
1. Create a Gem and paste gpt-instructions.en.md as its instructions.
2. Add SKILL.en.md and shorts_spec.yaml as knowledge files (up to 10 files per Gem).

## Checker

Requirements: ffmpeg, ffprobe, Python 3.8+, PyYAML (`pip install pyyaml`).

```
python3 check_short.py video.mp4 --lang en
python3 check_short.py video.mp4 --lang en --title "Title" --description "Text #topic #tag"
python3 check_short.py video.mp4 --lang en --overlay safe_zone.png --at 2.0
python3 check_short.py video.mp4 --json
```

It measures: resolution and ratio, constant frame rate, duration, loudness (LUFS) and true peak, silence at the start, dead air, visual-change rhythm, motion in the first 1.5 s, last-frame to first-frame similarity, title length, hashtag count. Exit code is 1 if any check fails.

It does not measure: hook strength, story, factual accuracy, copyright, or whether a topic is trending. The skill modes cover those.

## Limits

- The niche table rests on secondary sources and is an ASSUMPTION, not a current trend list. Get trends from the live sources in Mode 6.
- Safe-zone margins differ between sources; adjust them in shorts_spec.yaml.
- The script has not yet been tried on a real CapCut export; it was tested on synthetic samples.
- The AI-use disclosure and the inauthentic-content policy are the creator's responsibility; the skill reminds, it does not replace them.
