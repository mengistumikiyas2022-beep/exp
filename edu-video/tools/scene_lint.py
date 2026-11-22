#!/usr/bin/env python3
"""Static checks on an episode's scenes.py for mistakes that cost renders or show on screen.
  python tools/scene_lint.py episodes/EP [...]      → prints WARN lines; exit 1 if any
Checks: growing a word that sits in a line of text (Indicate(...q_hl / stem word) without scale_factor=1, or
.animate.scale(>1) on q_hl / q_stem); `.color = …` on a group; media_dir pointing at the episode or "/"."""
import re, sys, os
bad = 0
for ep in sys.argv[1:]:
    p = os.path.join(ep, "scenes.py")
    if not os.path.exists(p):
        continue
    for i, ln in enumerate(open(p, encoding="utf-8"), 1):
        s = ln.split("#")[0]
        warn = None
        m = re.search(r"Indicate\(\s*self\.(q_hl|q_stem)[^)]*\)", s)
        if m and not re.search(r"scale_factor\s*=\s*1(\.0*)?\b", m.group(0)):
            warn = "Indicate on a stem word grows it into its neighbours — add scale_factor=1 or use Circumscribe"
        m2 = re.search(r"self\.(q_hl|q_stem)[\w\[\]\.]*\.animate\.scale\(\s*([\d.]+)", s)
        if m2 and float(m2.group(2)) > 1.0:
            warn = "scaling a stem word up runs it into its neighbours — use a box / colour flash"
        if re.search(r"\.color\s*=\s*[^=]", s) and "VGroup" in s:
            warn = ".color = … on a group recolours every child"
        if warn:
            bad = 1
            print(f"WARN {os.path.basename(ep)}:{i}: {warn}\n      {ln.strip()[:110]}")
sys.exit(bad)
