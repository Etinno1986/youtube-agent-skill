---
name: yt-visuals
description: >-
  Turn a faceless YouTube script into a shot list - stock and b-roll search
  terms, AI image and AI video prompts in one consistent style, on-screen
  text and graphics - timed against the narration. Use for "b-roll for this
  script", "what visuals do I need", "write image prompts", "AI visuals",
  "shot list", or any faceless video that needs something on screen.
---

# yt-visuals

On a faceless channel the visuals do the job a face does: they give the eye a reason to stay. This
takes a script in the `/yt-script` format and makes every VISUAL line something an editor can
source in one search or generate in one prompt.

```bash
python3 shotlist.py script.md --wpm 160                 # timing and coverage check
python3 shotlist.py script.md --csv shots.csv           # the shot list, timed, for the editor
```

Run `shotlist.py` first and fix what it flags (NO VISUAL, HOLD, UNTAGGED) before writing prompts.
Pacing problems are cheaper to fix in the script than in the edit.

## Before you write

1. Read `~/.claude/youtube/voice.md`. The **Visual style** section is the channel's look: palette,
   era, illustration or photo, aspect, what it never shows. If it is empty, propose a style in five
   lines and ask the user to confirm it before writing a single prompt. Consistency across a video,
   and across the channel, is what makes AI visuals look like a show rather than a slideshow.
2. Ask which tools they use, once, and save the answer to voice.md: the stock library (Pexels,
   Pixabay, Storyblocks, Envato...), the image model, the video model. Write prompts for those
   tools; do not assume one.

## For each VISUAL line, by tag

- **[STOCK]** Three search terms, most specific first, written the way stock libraries are tagged
  (concrete nouns, no adjectives they will not have indexed): `vintage airport terminal`,
  `1970s airport`, `airport crowd film grain`. Plus one fallback if nothing fits.
- **[AI-IMAGE]** A full prompt: subject, action, setting, composition and camera, lighting, then
  the channel's STYLE BLOCK pasted verbatim at the end. Add the aspect ratio (16:9 long, 9:16
  Shorts). Add a negative line for the usual failures (extra fingers, garbled text, watermarks).
- **[AI-VIDEO]** The image prompt plus the motion, in one sentence, and the clip length to match
  the beat's timing from `shotlist.py`. Keep motion simple; complex action is where video models
  fall apart.
- **[TEXT]** The exact words, under six, and when they land against the narration.
- **[GRAPHIC]** What the chart, map or diagram shows, the data it needs, and where that data comes
  from. Never invent the data.
- **[SCREEN]** What to record and from where.
- **[CLIP]** Where it comes from, how long, and what the narration says ABOUT it. A clip with no
  commentary on it is reused content and will not be monetized. Note fair use is a legal judgement
  the user makes, not this skill.

## The style block

Write it once per channel and reuse it in every AI prompt, word for word. Five parts: medium
(e.g. "cinematic photograph" or "flat vector illustration"), palette, lighting, era or texture,
and what to avoid. Recurring characters get a CHARACTER SHEET line too (age, build, hair,
clothing) pasted into every prompt they appear in, so the same person looks like the same person.

## Rules

- No real person's likeness in AI images unless the user confirms they have the right to use it,
  and never in a way that could be taken for real footage of them.
- Realistic AI footage of real places or events that could be taken as real needs YouTube's
  altered or synthetic content disclosure when uploading. Say so in the hand-back when it applies.
- Vary the shots. If three beats in a row are the same kind of image, change one.

## What to hand back

- the `shotlist.py` summary and the CSV path
- the style block (new or confirmed)
- every visual, in beat order, with its timing, tag and the search terms or prompt
- a one-line count: how many to source, how many to generate, and the disclosure note if needed

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
