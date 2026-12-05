---
name: yt-script
description: >-
  Write a voiceover-first script for a faceless YouTube video from a raw
  idea - hook options off 21 formulas, scored, then narration beat by beat
  with a visual on every beat, written to be read by a TTS voice or a voice
  actor. Use whenever the user wants a video script, narration, a hook, an
  opening line, "write my next video", or "what should the voiceover say".
---

# yt-script

One idea into a narration somebody finishes listening to, with something worth looking at under
every line of it.

On a faceless channel there is no face to hold attention. The narration carries the story and the
visuals carry the eyes, and a beat with nothing new on screen is where people leave. So every beat
in this script is written as a pair: what is SAID and what is SEEN.

Two tools actually run. Use them. Do not eyeball the hook or the pacing.

```bash
python3 hookscore.py hooks.txt                     # rank your hook options
python3 hookscore.py --hook "one line"             # score a single one
python3 ../yt-visuals/shotlist.py script.md        # pacing and visual coverage check
```

## Before you write

1. Read `~/.claude/youtube/voice.md` if it exists. That is the channel's narrator profile: how the
   narrator sounds, the TTS voice or human voice actor used, the words the channel never uses, who
   it is talking to, what it will not claim. If it does not exist, ask for **three videos the user
   wants to sound like** (their own, or channels in the niche), read or transcribe them, infer the
   voice, and write the file. On a faceless channel the narration IS the presenter, so a script in
   the wrong voice is worse than no script.
2. Never invent a number, a result or a source. If a figure would strengthen it and you do not have
   one, ask for it or write the line without it. Faceless channels in history, science, finance and
   true crime live or die on being right; put the source for every factual claim in a `SOURCE:`
   line under the beat so the user can check it before it goes to voice.
3. Bring something the channel adds. YouTube does not monetize content that looks mass-produced
   from a template (see `/yt-policy`). Before writing, name in one line the angle, research,
   opinion or story this video has that the videos already ranking for this topic do not. If there
   is none, say so and suggest one rather than writing a generic script.

## The shape

**The first 15 seconds is the whole job.** It does three things or the video leaks: confirm the
click the title promised, open a question the viewer cannot close, and prove the payoff exists.

1. **Hook.** Write FIVE against [the 21 formulas](hooks.json), run them through `hookscore.py`,
   keep the top two, and show the user both with their scores. Never hand over one hook. The first
   visual must show the thing the title promised, and it must change inside the first two seconds.
2. **The turn** (0:15-0:45). Say what the video is going to do, in one sentence, and start doing it.
   No channel intro, no "before we get started", no subscribe pitch. Those are the single most
   common cause of the 0:30 cliff.
3. **The body.** One idea per beat. A beat is 1-3 sentences of narration and at least one visual.
   Change the visual at least every 5-8 seconds; a still image held for 20 seconds under a voice is
   exactly what YouTube's inauthentic-content rule calls a slideshow.
4. **The payoff.** Deliver the thing the hook promised, explicitly, and say that you are delivering
   it.
5. **The close.** One ask. Not three.

## Writing for a voice, not for a page

The narration will be read by a TTS voice or a voice actor reading cold. Write for the ear:

- Short sentences. One clause where possible. If a sentence needs a comma to breathe, split it.
- Write numbers the way they should be SAID: "one point two million dollars", not "$1.2M". Note in
  voice.md how the chosen voice reads years and figures, and follow it.
- No abbreviations, acronyms the voice will spell wrong, or symbols (&, %, /). Write "percent".
- Add a pronunciation note for every proper noun the voice might mangle:
  `PRONOUNCE: Nguyen = "win"`.
- Mark deliberate pauses with `...` (most TTS tools honour it).
- Time it at the narrator's real pace from voice.md. Default 150 words per minute; many TTS voices
  run 160-175. Pass it to the checker with `--wpm`.

## Script format

Use exactly this format so `shotlist.py`, `/yt-visuals` and `/yt-policy` can read it:

```
## BEAT 1 - Hook
VO: Ninety-seven percent of new channels quit before video thirty.
VO: Here is what the other three percent do differently.
VISUAL: [STOCK] close-up of a hand dragging a video file to the trash
VISUAL: [TEXT] "97%" slams onto screen
SOURCE: (ask the user, do not invent)

## BEAT 2 - The turn
VO: ...
VISUAL: [AI-IMAGE] ...
```

Visual tags: `[STOCK]` stock or b-roll footage, `[AI-IMAGE]`, `[AI-VIDEO]`, `[TEXT]` kinetic type or
on-screen text, `[GRAPHIC]` chart, map or diagram, `[SCREEN]` screen recording, `[CLIP]` a
third-party clip the narration is commenting on. Keep descriptions to one line here; `/yt-visuals`
turns them into search terms and full prompts.

## What to hand back

- the two best hooks with their scored panels
- the one-line "what this video adds" statement
- the script, beat by beat, in the format above, with a VISUAL on every beat
- the `shotlist.py` summary: runtime at the narrator's pace and any beat it flags
- one line naming which formula the winning hook used and why it fits this idea

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
