#!/usr/bin/env python3
"""shotlist.py - time a voiceover script and check every second of it has something to look at.

    python3 shotlist.py script.md                  # report
    python3 shotlist.py script.md --wpm 165        # at your TTS voice's real pace
    python3 shotlist.py script.md --csv shots.csv  # shot list an editor can work from
    python3 shotlist.py script.md --json

Reads the /yt-script format:

    ## BEAT 3 - The money
    VO: one line of narration
    VISUAL: [STOCK] what is on screen
    SOURCE: where the claim comes from

It times each beat from its word count, then flags the things that make a faceless video leak or
read as mass-produced:
  NO VISUAL   a beat with narration and nothing on screen
  HOLD        one visual held longer than --max-hold seconds (default 8)
  UNTAGGED    a VISUAL line without a [TYPE] tag, so nobody knows how to source it
  SAY-IT      symbols or shorthand a TTS voice will read wrong ($1.2M, 40%, &, e.g.)
  SOURCE?     a beat with a figure in it and no SOURCE line

WHAT IT DOES NOT DO. It does not judge whether the visuals are good, fetch footage, or generate
images. It counts and times. /yt-visuals writes the prompts and search terms.
"""
import csv, json, os, re, sys

TAGS = {"STOCK", "AI-IMAGE", "AI-VIDEO", "TEXT", "GRAPHIC", "SCREEN", "CLIP"}
SAYIT = re.compile(r"\$\s?[\d.,]*\d[kKmMbB]?|\d\s?%|\d+(\.\d+)?\s?[kKmMbB]\b|&|\be\.g\.|\bi\.e\.|\betc\.|\bvs\.?\b|/")
FIGURE = re.compile(r"\d|\b(percent|million|billion|thousand|hundred)\b", re.I)

def parse(path):
    beats, cur = [], None
    for raw in open(path, encoding="utf-8", errors="replace"):
        line = raw.strip()
        if re.match(r"^#{1,4}\s*BEAT\b", line, re.I):
            cur = {"title": re.sub(r"^#+\s*", "", line), "vo": [], "visuals": [], "sources": []}
            beats.append(cur); continue
        m = re.match(r"^(VO|VISUAL|SOURCE)\s*:\s*(.*)$", line, re.I)
        if not m: continue
        if cur is None:
            cur = {"title": "BEAT (untitled)", "vo": [], "visuals": [], "sources": []}; beats.append(cur)
        k, v = m.group(1).upper(), m.group(2).strip()
        if k == "VO": cur["vo"].append(v)
        elif k == "SOURCE": cur["sources"].append(v)
        else:
            t = re.match(r"^\[([A-Za-z-]+)\]\s*(.*)$", v)
            tag = t.group(1).upper() if t and t.group(1).upper() in TAGS else None
            cur["visuals"].append({"tag": tag, "desc": t.group(2) if t else v})
    return beats

def mmss(t): t = int(round(t)); return f"{t // 60}:{t % 60:02d}"

def main():
    a = sys.argv[1:]
    as_json = "--json" in a; a = [x for x in a if x != "--json"]
    def opt(name, default):
        if name in a:
            i = a.index(name); v = a[i + 1]; del a[i:i + 2]; return v
        return default
    wpm = float(opt("--wpm", 150)); hold = float(opt("--max-hold", 8)); out_csv = opt("--csv", None)
    if not a or not os.path.exists(a[0]): print(__doc__); sys.exit(1)
    beats = parse(a[0])
    if not beats: print("no VO:/VISUAL: lines found - is this in the /yt-script format?"); sys.exit(1)
    t, rows, flags, mix = 0.0, [], [], {}
    for n, b in enumerate(beats, 1):
        text = " ".join(b["vo"])
        words = len(re.findall(r"[\w'-]+", text))
        secs = words / wpm * 60
        nvis = len(b["visuals"])
        per = secs / nvis if nvis else secs
        f = []
        if words and not nvis: f.append("NO VISUAL")
        if nvis and per > hold: f.append(f"HOLD {per:.0f}s per visual")
        if any(v["tag"] is None for v in b["visuals"]): f.append("UNTAGGED")
        bad = sorted(set(m.group(0).strip() for m in SAYIT.finditer(text)))
        if bad: f.append("SAY-IT " + " ".join(bad[:4]))
        if FIGURE.search(text) and not b["sources"]: f.append("SOURCE?")
        for v in b["visuals"]: mix[v["tag"] or "untagged"] = mix.get(v["tag"] or "untagged", 0) + 1
        rows.append({"beat": n, "title": b["title"], "start": round(t, 1), "end": round(t + secs, 1),
                     "words": words, "visuals": nvis, "flags": f})
        if out_csv is not None:
            for i, v in enumerate(b["visuals"] or [{"tag": "", "desc": "(none)"}]):
                s0 = t + i * per
                flags.append([n, mmss(s0), mmss(s0 + per), v["tag"] or "", v["desc"], text if i == 0 else ""])
        t += secs
    total_vis = sum(mix.values())
    clip_share = mix.get("CLIP", 0) / total_vis if total_vis else 0
    if out_csv:
        with open(out_csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh); w.writerow(["beat", "in", "out", "type", "visual", "narration"]); w.writerows(flags)
    if as_json:
        print(json.dumps({"wpm": wpm, "runtime_seconds": round(t, 1), "beats": rows, "visual_mix": mix,
                          "clip_share": round(clip_share, 2)}, indent=1)); return
    print(f"\n  {a[0]}   {len(beats)} beats   {mmss(t)} at {wpm:g} wpm   {total_vis} visuals "
          f"(one every {t / total_vis:.1f}s)\n" if total_vis else f"\n  {a[0]}   {len(beats)} beats   {mmss(t)}   NO VISUALS\n")
    for r in rows:
        print(f"    {mmss(r['start']):>5}-{mmss(r['end']):<5} {r['words']:4d}w {r['visuals']:2d}v  {r['title'][:40]:<40} "
              + ("  " + "; ".join(r["flags"]) if r["flags"] else ""))
    print("\n  visual mix   " + ", ".join(f"{k} {v}" for k, v in sorted(mix.items(), key=lambda x: -x[1])))
    if clip_share > 0.3:
        print(f"  CLIP is {clip_share:.0%} of visuals - check /yt-policy: reused content needs real commentary on it")
    flagged = sum(1 for r in rows if r["flags"])
    print(f"  {flagged} of {len(rows)} beats flagged" + (f", shot list written to {out_csv}" if out_csv else "") + "\n")

if __name__ == "__main__":
    main()
