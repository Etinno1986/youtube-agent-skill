---
name: yt-niche
description: >-
  Help pick a niche for a faceless YouTube channel on evidence - demand,
  money, whether small channels are breaking through, how many ideas it
  holds, the hours it takes, and policy risk - then rank the candidates.
  Use for "what niche should I pick", "is this niche any good", "faceless
  channel ideas", or comparing channel concepts.
---

# yt-niche

Most "best faceless niches" lists are guesses copied from each other, and the niches on them are
the most crowded on the platform for exactly that reason. This picks on evidence, and it weighs
one thing those lists never ask: whether the user can make 60 good videos about it.

```bash
python3 niche.py niches.json --hours 10
```

## The conversation first

Ask, in one message, and save the answers to `~/.claude/youtube/voice.md` under **Channel**:

1. Hours a week, honestly, and whether that includes weekends.
2. Topics they already read about for fun. Interest is a production cost: a niche they find boring
   costs twice the hours per video by month three.
3. What they can bring that a template cannot: expertise, access, research skill, a point of view,
   a language, a place. This is what keeps the channel on the right side of YouTube's
   inauthentic-content rule, so it is not optional.
4. Budget for voice, stock and AI tools, even if it is zero.

Then propose 5-8 candidate niches that fit those answers. Specific beats broad: "unsolved aviation
mysteries" not "mystery"; "how medieval things were made" not "history".

## Collecting the evidence

For each candidate, fill the fields `niche.py` takes. Never invent a figure; leave it null and the
tool will say it is unknown.

- **demand** (1-5) and keyword ideas: vidIQ keyword research if the vidIQ connector is available,
  otherwise YouTube search suggestions and the view counts of the top results.
- **outlier_rate**: collect 10+ videos each from 5+ small channels (under ~50k subs) in the niche,
  run `../yt-viral/swipe.py --min 3.0 --json`, and take the share of videos that cleared it. A
  niche where small channels never break out is a niche that only rewards the incumbents.
- **rpm**: from a source the user can name (their own Studio, a creator who published theirs,
  vidIQ's estimate labelled as an estimate). Say which.
- **ideas**: actually write down the video ideas. Thirty is the floor; under that the channel runs
  dry before it finds its audience.
- **hours_per_video**: walk one video through script, voice, visuals and edit, and add it up.
- **sensitive**: finance, health, legal, or news about real people. YouTube will not monetize AI
  personas giving advice in these areas, and accuracy matters more; it can still work with real
  expertise, a human voice and sourcing.
- **needs_clips**: does the format only work with other people's footage (movie recaps, sports,
  compilations)? Reused content is not monetized without real commentary that transforms it.

## What to hand back

- the ranked table from `niche.py`, with the unknowns called out
- the top pick, with the ONE reason it wins and the ONE risk to watch
- ten video ideas for the top pick, the first three marked as the launch videos
- what would change the answer (for example: "if RPM in your Studio comes in under $3, switch to
  number two")

## The gate

Nothing here publishes. This skill writes and you decide. The last line of every run is the
question: **pick this, or change it?**
