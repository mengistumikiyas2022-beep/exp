"""Playlist cover for "2018 ማትሪክ ፊዚክስ — ጥያቄ በጥያቄ" (1280x720).

    SERIES=2017_physics manim -s -r 1280,720 playlist_cover.py PlaylistCover
Labels come from series/<SERIES>_playlist.json; ticked tiles = questions whose status is "done" in series/<SERIES>.json.
"""
import json
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "pipeline"))
from voicesync import AM_FONT  # noqa: E402

SID = os.environ.get("SERIES", "2018_ec_physics_v1")
_HERE = Path(__file__).resolve().parent
_PL = json.loads((_HERE / f"{SID}_playlist.json").read_text())
_MAN = json.loads((_HERE / f"{SID}.json").read_text())
YEAR, SUBJ_AM, SUBJ_EN, TOTAL = _PL["year"], _PL["subj_am"], _PL["subj_en"], _PL["total"]
DONE = {q["n"] for q in _MAN["questions"] if q.get("status") == "done"}
# Prefer ticking only the questions already public (or scheduled to go public by now) on YouTube.
_PUB = _HERE.parent / "publish" / "published.jsonl"
if _PUB.exists():
    import re
    from datetime import datetime, timezone
    _now = datetime.now(timezone.utc).isoformat()
    _live = set()
    for _line in _PUB.read_text().splitlines():
        try:
            _r = json.loads(_line)
        except ValueError:
            continue
        _m = re.match(rf"{re.escape(SID)}_q(\d+)_", _r.get("ep", ""))
        _at = (_r.get("result") or {}).get("publish_at") or ""
        if _m and _r.get("ok") and _r.get("target") == "youtube_main" and _at and _at <= _now:
            _live.add(int(_m.group(1)))
    if _live:
        DONE = _live
if config.pixel_height >= config.pixel_width * 0.95:   # square render: square frame too
    config.frame_height = config.frame_width * config.pixel_height / config.pixel_width
YEL, BLK, LAT, GRN = "#FFD60A", "#05040A", "Noto Sans", "#22C55E"


def stroke(m, w=10):
    return m.set_stroke(BLK, w, background=True)


class PlaylistCover(Scene):
    def construct(self):
        w, h = config.frame_width, config.frame_height
        bg = Rectangle(width=w + .1, height=h + .1, stroke_width=0).set_fill(color=_PL.get("bg", ["#1E0B5C", "#7C2BEA"]), opacity=1)
        self.add(bg.set_sheen_direction(UR))

        # big exam band, same as every episode thumbnail
        big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
        l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
        l2 = Text(f"{SUBJ_AM} · {SUBJ_EN}", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
        side = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        bt = Text("ሙሉ ፈተና", font=AM_FONT, font_size=50, color=WHITE, weight=BOLD)
        badge = VGroup(RoundedRectangle(corner_radius=0.2, width=bt.width + 0.5, height=bt.height + 0.4, fill_color="#EF4444",
                                        fill_opacity=1, stroke_color=BLK, stroke_width=6), bt)
        bt.move_to(badge[0])
        div = Line(UP * 0.6, DOWN * 0.6, color=BLK, stroke_width=6)
        content = VGroup(big, div, side, badge).arrange(RIGHT, buff=0.35)
        content.scale_to_fit_width(min(content.width, w - 0.9))
        bar = Rectangle(width=w + 0.2, height=content.height + 0.5, fill_color=YEL, fill_opacity=1, stroke_width=0)
        band = VGroup(bar, Line(bar.get_corner(DL), bar.get_corner(DR), color=BLK, stroke_width=10), content.move_to(bar))
        band.to_edge(UP, buff=0)
        top = band.get_bottom()[1]

        # left: the promise
        t1 = stroke(Text(SUBJ_AM, font=AM_FONT, font_size=_PL.get("cover_font", 150), color=WHITE, weight=BOLD), 12)
        t2 = stroke(Text("ጥያቄ በጥያቄ", font=AM_FONT, font_size=80, color=YEL, weight=BOLD), 10)
        t3 = stroke(Text(f"{TOTAL} ጥያቄዎች · አንድ በአንድ", font=AM_FONT, font_size=44, color="#38BDF8", weight=BOLD), 8)
        left = VGroup(t1, t2, t3).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
        if left.width > w * 0.46:
            left.scale_to_fit_width(w * 0.46)
        left.to_edge(LEFT, buff=0.6)
        left.set_y((top - h / 2) / 2)

        # right: one tile per exam question, published ones ticked
        tiles = VGroup()
        for n in range(1, TOTAL + 1):
            done = n in DONE
            sq = RoundedRectangle(corner_radius=0.08, width=0.62, height=0.62, stroke_color=BLK, stroke_width=3,
                                  fill_color=GRN if done else WHITE, fill_opacity=1 if done else 0.9)
            num = Text(str(n), font=LAT, font_size=22, color=WHITE if done else BLK, weight=HEAVY).move_to(sq)
            tiles.add(VGroup(sq, num))
        tiles.arrange_in_grid(cols=8 if TOTAL <= 48 else 10, buff=0.1)
        tiles.scale_to_fit_height(min(tiles.height, top - (-h / 2) - 0.8))
        if tiles.width > w * 0.42:
            tiles.scale_to_fit_width(w * 0.42)
        tiles.to_edge(RIGHT, buff=0.55)
        tiles.set_y((top - h / 2) / 2)
        if h >= w * 0.95:   # square cover (YouTube's playlist image is 1:1)
            left.arrange(DOWN, aligned_edge=ORIGIN, buff=0.2)
            left.scale_to_fit_width(min(w * 0.86, left.width * 1.55))
            left.set_x(0).next_to(band, DOWN, buff=0.55)
            tiles.scale_to_fit_width(w * 0.82)
            if tiles.height > left.get_bottom()[1] + h / 2 - 0.9:
                tiles.scale_to_fit_height(left.get_bottom()[1] + h / 2 - 0.9)
            tiles.set_x(0).set_y((left.get_bottom()[1] - h / 2) / 2)
        self.add(tiles, left, band)
