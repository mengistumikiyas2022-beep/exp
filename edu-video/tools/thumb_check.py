#!/usr/bin/env python3
"""Thumbnail safe-zone check: YouTube stamps the video length on the bottom-right corner of every thumbnail.
  python tools/thumb_check.py out/EP/EP_thumb_*.png   → WARN for any thumbnail with busy content there."""
import sys
from PIL import Image, ImageStat
bad = 0
for f in sys.argv[1:]:
    im = Image.open(f).convert("L")
    w, h = im.size
    box = im.crop((int(w * 0.80), int(h * 0.84), w, h))          # duration-stamp area (~256×115 px at 1280×720)
    sd = ImageStat.Stat(box).stddev[0]
    if sd > 38:      # a plain or gently shaded background stays well under this; text / tiles / icons go far above
        bad = 1
        print(f"WARN {f.split('/')[-1]}: busy bottom-right corner (contrast {sd:.0f}) — YouTube's duration stamp covers it")
sys.exit(bad)
