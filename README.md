# The faceless YouTube agent skill

Fourteen Claude skills that run a faceless YouTube channel: no face, no camera, a narrator and
something worth looking at under every line. Free, MIT, no signup, no API key, nothing to connect.

It helps you pick the niche on evidence instead of a listicle. It writes the script voiceover-first,
for a TTS voice or a voice actor, off 21 hook formulas, and scores the hook before you spend a
voiceover on it. It turns that script into a timed shot list with stock search terms and AI image
and video prompts in one consistent style. And before you produce a batch, it checks the scripts
against YouTube's inauthentic-content, reused-content and AI-persona rules, because faceless
channels are exactly what those rules were written for.

The original eleven are still here: the title and thumbnail linted as one pairing, a retention
reader that finds the exact second people left, an edit list for your voiceover, Shorts, chapters,
SEO, comments, the weekly plan, a channel audit, and an outlier finder that ranks your niche by how
far each video beat its own channel.

**Nothing gets published until you do it.** These skills write. You upload.

## Install

Paste this into Claude:

```
https://github.com/Etinno1986/youtube-agent-skill

Install this skill, then confirm /yt-script works.
```

Or do it yourself, in Claude Code:

```bash
git clone https://github.com/Etinno1986/youtube-agent-skill.git
cp -r youtube-agent-skill/skills/yt-* ~/.claude/skills/
```

Or as a plugin:

```
/plugin marketplace add Etinno1986/youtube-agent-skill
/plugin install faceless-youtube-agent
```

Project-local instead of global: copy the same folders into your repo's `.claude/skills/`. No Claude
Code at all? Paste any single `SKILL.md` at the top of a chat and it runs as a mode. You lose the
Python tools, which is most of the point of `/yt-script`, `/yt-visuals`, `/yt-policy` and
`/yt-retention`, but the rest works.

Then spend ten minutes on [`templates/voice.md`](templates/voice.md). Copy it to
`~/.claude/youtube/voice.md` and fill it in, or run `/yt-niche` and let it fill in the channel
section. Every skill reads that file. On a faceless channel the narrator and the visual style are
the presenter, and they are the only things a template cannot copy.

## The faceless workflow

1. `/yt-niche` - pick the niche, write the first ten ideas.
2. `/yt-script` - narration and a visual on every beat.
3. `/yt-visuals` - stock search terms, AI prompts, a timed shot list for the editor.
4. `/yt-policy` - check the batch before you produce it.
5. Voice it, build it, then `/yt-edit` on the voiceover and `/yt-package` for title and thumbnail.
6. After it is live: `/yt-retention`, `/yt-shorts`, `/yt-comment`, and `/yt-audit` once a month.

## The fourteen

| command | what it does |
| --- | --- |
| `/yt-niche` | **New.** Candidate niches ranked on demand, money, whether small channels break out, depth of ideas, your hours and policy risk. |
| `/yt-script` | **Reworked.** One idea into a voiceover script. Five hooks off [21 formulas](skills/yt-script/hooks.json), scored, then narration written for a voice, with a visual on every beat. |
| `/yt-visuals` | **New.** The script into a timed shot list: stock search terms, AI image and video prompts with one style block, on-screen text. |
| `/yt-policy` | **New.** Scripts and titles checked against YouTube's inauthentic, reused, AI-persona and shock-content rules, across the whole batch. |
| `/yt-package` | Title and thumbnail as one pairing, linted for truncation, duplication and vagueness. |
| `/yt-edit` | A voiceover transcript into an edit decision list: dead air, filler, retakes, with timecodes. |
| `/yt-comment` | The comment section triaged into four piles, then replies in the channel's voice. Says which one to pin. |
| `/yt-plan` | A week that fits the hours you actually have, with the faceless pipeline costed per video. |
| `/yt-viral` | What is working in your niche, ranked by multiple over each channel's own median. |
| `/yt-retention` | Your retention export read properly: hook leak, the cliffs, the slide, and what to change. |
| `/yt-shorts` | The Shorts already inside a long video, with a new first line and 9:16 visuals for each. |
| `/yt-seo` | The description, the tags that are worth having, and the three queries this should win. |
| `/yt-chapters` | Chapters from a transcript, validated against YouTube's own rules so they render. |
| `/yt-audit` | The whole channel, ending in ONE fix rather than twenty. |

## The tools

Every one of these runs on a clean Python 3 with no dependencies. They are the reason the skills are
not just prompts.

```bash
python3 skills/yt-niche/niche.py niches.json --hours 10      # niches ranked, with gates
python3 skills/yt-script/hookscore.py --hook "one line"        # 5-property hook panel
python3 skills/yt-visuals/shotlist.py script.md --csv shots.csv  # timing, visual coverage, shot list
python3 skills/yt-policy/policycheck.py scripts/*.md --titles titles.txt  # monetization-policy check
python3 skills/yt-package/title.py --title "..." --thumb "..." # title + thumbnail linter
python3 skills/yt-edit/deadair.py voiceover.srt                # edit decision list
python3 skills/yt-chapters/chapters.py transcript.srt          # validated chapters
python3 skills/yt-retention/retention.py retention.csv --duration 613  # where they left, and why
python3 skills/yt-viral/swipe.py collected.json --min 2.0      # outliers by own-channel multiple
```

## The fine print

The part most packs leave out.

**It does not publish.** YouTube's Data API would allow it with your own OAuth. It is still not
built here: every skill ends in a block you copy and a question — ship it, or change it?
Anything that claims to run a faceless channel unattended is describing the mass production YouTube
will not monetize.

**`policycheck.py` is a heuristic, not YouTube's review.** It looks for the patterns the policy
describes - templated scripts, thin narration, uncommented clips, AI expert personas, shock bait -
in the words. A clean report is not a promise of monetization. Read the live policy too:
https://support.google.com/youtube/answer/1311392

**`hookscore.py` is a heuristic, not a predictor.** The panel was built and calibrated against 74
real short-form hooks (the first 15 seconds of auto-captions, top-8 and bottom-8 by views across
five channels). It separates deliberately bad hooks from real ones well. It separates a given
creator's hits from their own misses barely at all. A low score is a reason to look again; a high
score is not a promise.

**The formula classifier is about the words, not the result.** When `/yt-viral` says a title used
The Statistic, that is a judgement about the title you can see, not a claim about why the video got
its views.

**`/yt-viral` reads, it does not scrape.** Public listings only. It never logs in as you and never
touches your credentials.

**Tags barely matter** and this pack says so instead of selling you a tag generator.

**Nothing invents a number.** If a skill wants a figure it does not have, it asks you for it or
writes the line without it.

## Credits and licence

Built on [Jake Schincariol's YouTube agent skill](https://github.com/Jakeschincariol/youtube-agent-skill),
reworked for faceless channels. MIT, see [LICENSE](LICENSE). Use it, change it, ship it.
