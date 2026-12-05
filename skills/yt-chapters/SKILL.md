---
name: yt-chapters
description: >-
  Write YouTube chapters from a transcript, validated against YouTube's own
  rules so they actually render. Use for "add chapters", "timestamps",
  "break this video into sections".
---

# yt-chapters

```bash
python3 chapters.py transcript.srt --target 8
```

## The rules, which are not optional

A chapter list that breaks any of these silently does not become chapters at all - the block just
sits in the description doing nothing:

- The first entry must be **00:00**.
- There must be **at least three**.
- Each must be **at least 10 seconds** long.

The tool checks all three and tells you when a list is invalid rather than letting you paste it.

## Check every line

`chapters.py` finds the BOUNDARIES well - it scores the pauses by how much the vocabulary shifts
across them. Each draft title is the section's own opening sentence with the transition words
("first", "next", "let's talk about") and filler stripped, falling back to topic words when that
sentence is too short. They are drafts. Rewrite each one as the promise of that section, in the
channel's voice, three to five words. On a faceless channel the section headers from the
`/yt-script` beats are usually the best starting point.

Chapters are also a retention diagnostic: if a section cannot be named in five words, it is two
sections or it is filler.

## The gate

Nothing here publishes. This skill writes and you publish. Every output ends in a block the user
copies, and the last line of every run is the question: **ship it, or change it?**
