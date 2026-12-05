#!/usr/bin/env python3
"""niche.py - rank faceless channel niches on evidence you collected, not on a listicle.

    python3 niche.py niches.json
    python3 niche.py niches.json --hours 10     # hours a week you can actually spend
    python3 niche.py niches.json --json

Input, one object per candidate niche. Every number is something you looked up or decided; leave a
field out (or null) when you do not know it and the tool says what is missing instead of guessing:

    [{"niche": "Unsolved aviation mysteries",
      "demand": 4,            # 1-5: search and browse interest, from vidIQ / keyword research
      "rpm": 6.5,             # USD per 1,000 views, from a source you can name - not a blog's guess
      "outlier_rate": 0.18,   # share of small channels' videos at 3x+ their median (yt-viral/swipe.py)
      "hours_per_video": 6,   # research + script + voice + visuals + edit, honestly
      "ideas": 60,            # distinct video ideas you can list today (write them down)
      "interest": 5,          # 1-5: would you research this for two years unpaid
      "sensitive": false,     # finance, health, legal, news about real people
      "needs_clips": false}]  # depends on other people's footage to work

Score is 60% the mean and 40% the weakest property, like hookscore.py: a niche with one dead
property is a niche that dies at that property. Then three gates that override the score:
  THIN      fewer than 30 ideas - you run out before the channel finds its audience
  BUDGET    one video a week does not fit the hours you have
  POLICY    sensitive topic or clip-dependent - monetizable only with real expertise or commentary

WHAT IT DOES NOT DO. It does not research for you or know any niche's RPM. /yt-niche collects the
evidence; this keeps the comparison honest.
"""
import json, os, sys

def scale(v, lo, hi):
    return max(0, min(100, round((v - lo) / (hi - lo) * 100)))

PROPS = {
    "DEMAND":   ("demand",       lambda v: scale(v, 1, 5)),
    "MONEY":    ("rpm",          lambda v: scale(v, 1, 12)),
    "OPENING":  ("outlier_rate", lambda v: scale(v, 0.02, 0.25)),
    "DEPTH":    ("ideas",        lambda v: scale(v, 10, 100)),
    "STAMINA":  ("interest",     lambda v: scale(v, 1, 5)),
}

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    hours = None
    if "--hours" in a:
        i = a.index("--hours"); hours = float(a[i + 1]); del a[i:i + 2]
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    rows = json.load(open(a[0]))
    out = []
    for r in rows:
        parts, missing = {}, []
        for name, (key, fn) in PROPS.items():
            v = r.get(key)
            if v is None: missing.append(key)
            else: parts[name] = fn(float(v))
        vals = list(parts.values())
        score = round(0.6 * sum(vals) / len(vals) + 0.4 * min(vals)) if vals else 0
        gates = []
        if r.get("ideas") is not None and r["ideas"] < 30: gates.append("THIN")
        hpv = r.get("hours_per_video")
        if hours is not None and hpv is not None and hpv > hours: gates.append("BUDGET")
        if r.get("sensitive") or r.get("needs_clips"): gates.append("POLICY")
        out.append({"niche": r.get("niche", "?"), "score": score, "properties": parts,
                    "missing": missing, "gates": gates, "hours_per_video": hpv})
    out.sort(key=lambda x: (len(x["gates"]) > 0, len(x["missing"]) > 0, -x["score"]))
    if as_json: print(json.dumps(out, indent=1)); return
    print()
    for r in out:
        tag = ("  [" + ", ".join(r["gates"]) + "]") if r["gates"] else ""
        print(f"  {r['score']:3d}  {r['niche'][:50]}{tag}")
        print("       " + "  ".join(f"{k} {v}" for k, v in r["properties"].items()))
        if r["properties"]:
            low = min(r["properties"], key=r["properties"].get)
            print(f"       weakest: {low}")
        if r["missing"]: print(f"       unknown: {', '.join(r['missing'])} - go find these before trusting the score")
        if hours is not None and r["hours_per_video"]:
            print(f"       {hours / r['hours_per_video']:.1f} videos a week at {r['hours_per_video']:g}h each")
    print("\n  gates: THIN under 30 ideas, BUDGET a video takes longer than your week,")
    print("         POLICY sensitive or clip-dependent (needs real expertise or real commentary)\n")

if __name__ == "__main__":
    main()
