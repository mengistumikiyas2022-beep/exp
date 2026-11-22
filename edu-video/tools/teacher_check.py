#!/usr/bin/env python3
"""Collect every episode's '⚠️ Answer check' section into one review list for a teacher:
  python tools/teacher_check.py   → writes series/TEACHER_CHECK.md (episode, our answer, notes)"""
import glob, json, os, re
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out = ["# Answers to confirm with a teacher", "",
       "Each item below has no official key, or a nuance worth a second opinion. Our answer is what the video teaches.", ""]
n = 0
for q in sorted(glob.glob(os.path.join(root, "episodes", "2017_*", "question.md"))):
    ep = os.path.basename(os.path.dirname(q))
    t = open(q, encoding="utf-8").read()
    m = re.search(r"^##[^\n]*⚠️[^\n]*\n(.*?)(?=^## |\Z)", t, re.S | re.M)
    if not m:
        continue
    key = "?"
    sj = os.path.join(os.path.dirname(q), "script.json")
    if os.path.exists(sj):
        key = (json.load(open(sj, encoding="utf-8")).get("question", {}) or {}).get("key") or "?"
    built = os.path.exists(os.path.join(root, "out", ep, f"{ep}_youtube_16x9.mp4"))
    n += 1
    out += [f"## {ep.replace('2017_', '')} — video answer **{key}**{'' if built else ' (not built yet)'}", "", m.group(1).strip(), ""]
p = os.path.join(root, "series", "TEACHER_CHECK.md")
open(p, "w", encoding="utf-8").write("\n".join(out))
print(f"wrote {p} ({n} items)")
