#!/usr/bin/env python3
"""policycheck.py - check faceless scripts against YouTube's inauthentic, reused and AI-persona rules
before you make them, while they are still cheap to change.

    python3 policycheck.py script.md                    # one script
    python3 policycheck.py scripts/*.md                 # a batch - the template check needs 2+
    python3 policycheck.py scripts/*.md --titles titles.txt
    python3 policycheck.py scripts/*.md --json

Scripts in the /yt-script format (VO: / VISUAL: lines) get the full check; plain text is read as
all narration. What it flags, and the YouTube Partner Program rule each one maps to:

  TEMPLATE    two scripts share too much wording or the same skeleton        inauthentic content
  TITLES      most titles are one pattern with the nouns swapped              inauthentic content
  THIN-VO     little narration for the visuals - slideshow / scrolling text   inauthentic content
  CLIPS       third-party clips with too little said about them               reused content
  PERSONA     an expert voice on finance, health or legal topics              AI personas, sensitive
  SHOCK       distress or shock bait (rescues, "gone wrong", gore)            off-putting content

WHAT IT IS NOT. A heuristic on the words, not YouTube's classifier, and not a guarantee either way.
A clean report means none of these patterns showed up; it does not mean a video is monetizable. A
flag is a reason to look again. Check the current policy text before relying on any of this:
https://support.google.com/youtube/answer/1311392
"""
import itertools, json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "yt-visuals"))
from shotlist import parse  # noqa: E402  (same script format, one parser)

SENSITIVE = re.compile(r"\b(invest\w*|stocks?|crypto\w*|bitcoin|retire\w*|debt|loan|tax(es)?|trading|"
                       r"diagnos\w*|symptom\w*|cure|treatment|dose|medication|disease|supplement\w*|"
                       r"lawsuit|legal advice|sue|attorney|lawyer|court case)\b", re.I)
EXPERT = re.compile(r"\b(as an? (doctor|physician|nurse|lawyer|attorney|financial (advisor|adviser|planner)|"
                    r"accountant|pharmacist|expert)|i('m| am) an? (doctor|lawyer|financial|certified|licensed)|"
                    r"my (patients|clients)|(medical|legal|financial) advice)\b", re.I)
SHOCK = re.compile(r"\b((puppy|kitten|dog|cat|animal|baby) rescue[sd]?|rescu\w* (a|the|this) (starving |tiny )?"
                   r"(puppy|kitten|dog|cat|animal)|abandoned (puppy|kitten|dog|cat)|starving|gone wrong|you won'?t believe|"
                   r"gruesome|graphic footage|horrifying|disturbing|bloody|scream\w*)\b", re.I)

def words(t): return re.findall(r"[a-z']+", t.lower())

def shingles(t, n=4):
    w = words(t)
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}

def skeleton(t):
    """A title or sentence with its specifics replaced, so 'Top 10 Dark Facts About Rome' and
    'Top 7 Dark Facts About Egypt' come out the same."""
    t = re.sub(r"\d[\d,.]*", "#", t)
    t = re.sub(r"\b[A-Z][a-z]+\b", "X", t.strip()[0:1].lower() + t.strip()[1:]) if t.strip() else t
    t = re.sub(r"(X\s*)+", "X ", t)
    return re.sub(r"\s+", " ", t).strip().lower()

def read(path):
    beats = parse(path)
    if beats and any(b["vo"] for b in beats):
        vo = " ".join(" ".join(b["vo"]) for b in beats)
        return {"path": path, "beats": beats, "vo": vo, "structured": True}
    text = open(path, encoding="utf-8", errors="replace").read()
    return {"path": path, "beats": [], "vo": text, "structured": False}

def check_one(s):
    f = []
    vo = s["vo"]
    if s["structured"]:
        nvis = sum(len(b["visuals"]) for b in s["beats"])
        wv = len(words(vo)) / nvis if nvis else 99
        if nvis and wv < 6:
            f.append(("THIN-VO", f"{wv:.1f} narration words per visual - reads as a slideshow or scrolling text"))
        silent = [b["title"] for b in s["beats"] if b["visuals"] and not b["vo"]]
        if len(silent) > max(1, len(s["beats"]) // 4):
            f.append(("THIN-VO", f"{len(silent)} beats have visuals and no narration"))
        clip_beats = [b for b in s["beats"] if any(v["tag"] == "CLIP" for v in b["visuals"])]
        if clip_beats:
            thin = [b for b in clip_beats if len(words(" ".join(b["vo"]))) < 25]
            share = len(clip_beats) / len(s["beats"])
            if thin or share > 0.4:
                f.append(("CLIPS", f"{len(clip_beats)} clip beats ({share:.0%}), {len(thin)} with under 25 words "
                                   "of commentary - say what the clip shows and why it matters"))
    sens = sorted(set(m.group(0).lower() for m in SENSITIVE.finditer(vo)))
    exp = sorted(set(m.group(0).lower() for m in EXPERT.finditer(vo)))
    if exp:
        f.append(("PERSONA", f"expert voice ({', '.join(exp[:3])}) - not allowed for an AI narrator; "
                             "needs a real, named expert"))
    elif len(sens) >= 3:
        f.append(("PERSONA", f"sensitive topic ({', '.join(sens[:5])}) - inform, cite sources, do not advise, "
                             "and never present an AI voice as a professional"))
    seen = vo + " " + " ".join(v["desc"] for b in s["beats"] for v in b["visuals"])
    sh = sorted(set(m.group(0).lower() for m in SHOCK.finditer(seen)))
    if sh: f.append(("SHOCK", f"shock or distress language ({', '.join(sh[:4])})"))
    return f

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    titles = None
    if "--titles" in a:
        i = a.index("--titles"); titles = a[i + 1]; del a[i:i + 2]
    paths = [p for p in a if os.path.isfile(p)]
    if not paths and not titles: print(__doc__); sys.exit(1)
    scripts = [read(p) for p in paths]
    report = {s["path"]: check_one(s) for s in scripts}
    batch = []
    for x, y in itertools.combinations(scripts, 2):
        A, B = shingles(x["vo"]), shingles(y["vo"])
        overlap = len(A & B) / min(len(A), len(B)) if A and B else 0
        bx = [skeleton(b["title"]) for b in x["beats"]]; by = [skeleton(b["title"]) for b in y["beats"]]
        same_shape = len(bx) >= 4 and bx == by
        sx = [skeleton(t) for t in re.split(r"(?<=[.!?])\s+", x["vo"])[:3]]
        sy = [skeleton(t) for t in re.split(r"(?<=[.!?])\s+", y["vo"])[:3]]
        same_open = sx == sy and len(" ".join(sx)) > 20
        if overlap > 0.15 or same_shape or same_open:
            why = []
            if overlap > 0.15: why.append(f"{overlap:.0%} of 4-word phrases shared")
            if same_shape: why.append("identical beat structure")
            if same_open: why.append("same opening with the nouns swapped")
            batch.append(("TEMPLATE", f"{os.path.basename(x['path'])} ~ {os.path.basename(y['path'])}: " + ", ".join(why)))
    if titles:
        ts = [l.strip() for l in open(titles, encoding="utf-8", errors="replace") if l.strip()]
        sk = {}
        for t in ts: sk.setdefault(skeleton(t), []).append(t)
        top = max(sk.values(), key=len) if sk else []
        if len(ts) >= 4 and len(top) / len(ts) >= 0.5:
            batch.append(("TITLES", f"{len(top)} of {len(ts)} titles share one pattern, e.g. \"{top[0]}\""))
    if as_json:
        print(json.dumps({"scripts": {k: [{"flag": a1, "why": b1} for a1, b1 in v] for k, v in report.items()},
                          "batch": [{"flag": a1, "why": b1} for a1, b1 in batch]}, indent=1)); return
    print()
    for p, fl in report.items():
        print(f"  {p}   {'clean' if not fl else str(len(fl)) + ' flag' + ('s' if len(fl) > 1 else '')}")
        for k, w in fl: print(f"    {k:<9} {w}")
    if len(scripts) < 2 and not titles:
        print("\n  (template check needs 2+ scripts - run it on the batch you plan to publish)")
    if batch:
        print("\n  across the batch")
        for k, w in batch: print(f"    {k:<9} {w}")
    elif len(scripts) >= 2 or titles:
        print("\n  across the batch: no template pattern found")
    print("\n  A heuristic on the words, not YouTube's review. Clean is not a guarantee; a flag is a reason to look again.\n")

if __name__ == "__main__":
    main()
