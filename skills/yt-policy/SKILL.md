---
name: yt-policy
description: >-
  Check faceless YouTube scripts, titles and channel plans against YouTube's
  monetization rules on inauthentic (mass-produced, repetitive, templated)
  content, reused content, AI personas on sensitive topics and shock
  content, before anything is produced. Use for "will this get monetized",
  "is this AI slop", "check my scripts", "YPP rules", "inauthentic content",
  or before batch-producing videos.
---

# yt-policy

Faceless channels are exactly what YouTube's inauthentic-content rule was written for, so this
check runs before production, while a fix costs a rewrite and not a demonetized channel.

```bash
python3 policycheck.py scripts/*.md --titles titles.txt
```

Run it on the BATCH, not one script. The most common way a faceless channel fails the rule is not
one bad video; it is twenty videos that are the same video with the nouns swapped, and you can
only see that across the set.

## What YouTube says (check it is still current)

Read the live policy before relying on this summary:
https://support.google.com/youtube/answer/1311392 . As of the July 2026 update:

- **Inauthentic content** (renamed from "repetitious content" in July 2025): content that looks made
  from a template with little variation between videos, including AI-generated content "made with
  generic or unoriginal templates giving the impression of mass production", and "image
  slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or
  educational value". Reusing the same intro and outro is fine if the bulk of each video differs.
- **Reused content**: repurposing content from YouTube or elsewhere without adding significant
  original commentary or value. This applies even with the original creator's permission. Critical
  review and reaction with real commentary are allowed.
- **AI personas on sensitive topics**: AI presenters giving medical, legal or financial guidance as
  if they were a human expert are not monetizable.
- **Off-putting content**: videos designed to distress or shock for views (staged animal rescues
  are the named example), with or without AI.
- Using AI is allowed: to edit a script, generate background visuals, or bring an original story or
  character to life. The test is whether the video adds something, not which tools made it.
- Separately from monetization, realistic altered or synthetic content that could be mistaken for
  real must be disclosed at upload.

YouTube applies these at the CHANNEL level: a channel with too much of this content cannot
monetize at all. That is why this is a batch check.

## How to run it

1. Run `policycheck.py` on every script in the next batch, with the planned titles.
2. For each flag, explain it in one line and propose the specific rewrite, not a general warning.
   TEMPLATE: change the structure or angle of one of the pair, not just its wording. THIN-VO: add
   narration that explains, argues or tells a story over those visuals. CLIPS: write what the clip
   shows and why it matters. PERSONA: cut the advice, cite sources, or use a real named expert.
3. Then the judgement the tool cannot make. Ask, for the channel as a whole: **what does a viewer
   get here that they could not get from the ten videos already ranking for this topic?** If the
   honest answer is "nothing", say so plainly; that is the finding that matters most.

## What to hand back

- the `policycheck.py` report
- each flag with its rewrite
- the one-paragraph answer to "what does this channel add"
- disclosure notes for any realistic AI visuals (from `/yt-visuals`)

Never say a video "will be monetized" or "is safe". Say what was checked and what was found.

## The gate

Nothing here publishes. This skill checks and you decide. The last line of every run is the
question: **ship it, or change it?**
