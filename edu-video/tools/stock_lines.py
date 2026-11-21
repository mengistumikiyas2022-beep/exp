#!/usr/bin/env python3
"""List the stock lines already voiced (pause, lab, outro, tt_pause, next, tt_cta, answer, …) with the episodes that use
them, most-shared first, so a new script can copy one word-for-word and reuse_audio.py can copy the wav.
  python tools/stock_lines.py            # all stock cue ids
  python tools/stock_lines.py next tt_cta
"""
import json, sys, glob, os, collections
ids = sys.argv[1:] or ["pause", "lab", "outro", "tt_pause", "next", "tt_cta", "answer"]
root = os.path.join(os.path.dirname(__file__), "..", "episodes")
use = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(root, "2017_*", "script.json"))):
    ep = os.path.basename(os.path.dirname(f))
    voiced = os.path.exists(os.path.join(os.path.dirname(f), "durations.json"))
    cues = json.load(open(f)).get("cues", {})
    for cid in ids:
        if cid in cues and voiced:
            use[(cid, cues[cid]["tts"])].append(ep.replace("2017_", ""))
for cid in ids:
    rows = sorted([(t, e) for (c, t), e in use.items() if c == cid], key=lambda r: -len(r[1]))
    if rows:
        print(f"== {cid}")
        for t, e in rows:
            print(f"  [{len(e)}×] {t}\n        e.g. {', '.join(e[:3])}")
