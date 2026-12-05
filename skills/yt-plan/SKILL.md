---
name: yt-plan
description: >-
  Plan a week or a month of YouTube uploads - what to post, when, and in
  what order, sized to the creator's actual capacity. Use for "plan my
  week", "content calendar", "what should I post", "I have no idea what to
  make next".
---

# yt-plan

A plan that does not fit the week is a list of regrets. Ask two questions before writing anything:
**how many hours do you actually have**, and **what is already half-made**.

## Before you write

1. Read `~/.claude/youtube/voice.md` if it exists. That is the channel's narrator profile: how the
   narrator sounds, the TTS voice or human voice actor used, the words the channel never uses, who
   it is talking to, what it will not claim. If it does not exist, ask for **three videos the user
   wants to sound like** (their own, or channels in the niche), read or transcribe them, infer the
   voice, and write the file. On a faceless channel the narration IS the presenter, so a script in
   the wrong voice is worse than no script.
2. Never invent a number, a result or a source. If a figure would strengthen it and you do not have
   one, ask for it or write the line without it.

## The shape of a week

- **One anchor.** The video the week is for. It gets the most time and it goes out on the day the
  channel's own analytics say is best - ask for that, do not assume Tuesday.
- **One cheap one.** Built from something that exists: a follow-up to the comment that got the
  most replies last week, a short explainer reusing research from the anchor, a list built from
  notes you already have. Not a reupload of someone else's footage (see `/yt-policy`).
- **Shorts from the anchor.** Three, cut from the long video, not written separately. `/yt-shorts`
  finds them.

Three uploads on a seven-day week, not seven. A plan that posts daily is not a plan anyone
recognises, and the empty days are what make the filled ones survive a bad week.

## What to hand back

A table: day, format, working title, the one sentence it promises, and what already exists for it.
For each video, split the hours into the faceless pipeline - research, script (`/yt-script`), voice,
visuals (`/yt-visuals`), edit - because on a faceless channel the visuals step is usually the one
that blows the week, and the plan should show it.

Batch where it is safe: research and scripting several videos in one sitting is fine. Run
`/yt-policy` on the batch before producing it, because a batch is exactly where videos start to
look like one template.
Then the honest line at the bottom - how many hours this costs, and what to drop first if the week
goes wrong.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
