"""2017 Geography Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ጂኦግራፊ" pill top-left, "Q1" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD, C_VX  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 1, "2017", "SDG progress"


def bold(text, size, color=WHITE, font=LAT, stroke=10):
    t = Text(text, font=font, font_size=size, color=color, weight=HEAVY if font == LAT else BOLD)
    return t.set_stroke(BLK, stroke, background=True)


def amb(text, size, color=WHITE, stroke=10):
    return bold(text, size, color, font=AM_FONT, stroke=stroke)


def background(scene, c1="#1E0B5C", c2="#7C2BEA"):
    w, h = config.frame_width, config.frame_height
    bg = Rectangle(width=w + 0.1, height=h + 0.1, stroke_width=0)
    bg.set_fill(color=[c1, c2], opacity=1).set_sheen_direction(UR)
    rays = VGroup(*[Line(ORIGIN, rotate_vector(RIGHT * 14, a), stroke_width=60, color=WHITE, stroke_opacity=0.035)
                    for a in np.linspace(0, TAU, 18, endpoint=False)]).move_to(RIGHT * w * 0.22)
    vign = Rectangle(width=w + 0.1, height=h + 0.1, stroke_width=0).set_fill(BLK, 0)
    scene.add(bg, rays, vign)


def pill(text, size=30, fg=BLK, bgc=YEL, font=AM_FONT):
    t = Text(text, font=font, font_size=size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.45, height=t.height + 0.28,
                           fill_color=bgc, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def series_tag():
    return VGroup(pill(f"{YEAR} ማትሪክ · ጂኦግራፊ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ጂኦግራፊ · GEOGRAPHY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    side = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
    qb_t = Text(f"Q{QNO}", font=LAT, font_size=84, color=WHITE, weight=HEAVY)
    qb = VGroup(RoundedRectangle(corner_radius=0.2, width=qb_t.width + 0.5, height=qb_t.height + 0.36, fill_color=C_BAD,
                                 fill_opacity=1, stroke_color=BLK, stroke_width=6), qb_t)
    qb_t.move_to(qb[0])
    if portrait:
        row2 = VGroup(side, qb).arrange(RIGHT, buff=0.35)
        content = VGroup(big, row2).arrange(DOWN, buff=0.22)
        content.scale_to_fit_width(min(content.width, w - 1.4))
        bar = RoundedRectangle(corner_radius=0.3, width=w - 0.6, height=content.height + 0.6, fill_color=YEL,
                               fill_opacity=1, stroke_color=BLK, stroke_width=8)
        return VGroup(bar, content.move_to(bar))
    div = Line(UP * 0.6, DOWN * 0.6, color=BLK, stroke_width=6)
    content = VGroup(big, div, side, qb).arrange(RIGHT, buff=0.35)
    content.scale_to_fit_width(min(content.width, w - 0.9))
    bar = Rectangle(width=w + 0.2, height=content.height + 0.5, fill_color=YEL, fill_opacity=1, stroke_width=0)
    edge = Line(bar.get_corner(DL), bar.get_corner(DR), color=BLK, stroke_width=10)
    band = VGroup(bar, edge, content.move_to(bar))
    return band.to_edge(UP, buff=0)



C_PROG, C_DONE = "#4ADE80", YEL
ETH = [(36.5, 14.3), (37.4, 14.5), (38.4, 14.4), (39.1, 14.7), (40.0, 14.5), (40.8, 13.9), (41.6, 13.3),
       (42.4, 12.5), (41.8, 11.6), (42.0, 11.0), (42.9, 10.9), (43.6, 9.4), (44.5, 8.9), (46.0, 8.0),
       (47.9, 8.0), (45.0, 5.0), (44.0, 4.9), (42.8, 4.3), (42.0, 4.0), (41.0, 3.9), (40.0, 3.9), (39.5, 3.5),
       (38.7, 3.6), (38.0, 3.6), (37.0, 4.4), (36.0, 4.5), (35.3, 5.4), (35.0, 6.0), (34.6, 6.5), (34.0, 7.2),
       (33.0, 7.8), (33.3, 8.4), (34.1, 8.6), (34.1, 9.5), (34.4, 10.6), (35.0, 11.0), (35.3, 12.0),
       (36.1, 12.7)]


def ethiopia(width=3.0):
    poly = Polygon(*[np.array([lo - 40.5, la - 9.0, 0]) for lo, la in ETH], fill_color="#15803D", fill_opacity=1,
                   stroke_color=BLK, stroke_width=8)
    return poly.scale_to_fit_width(width)


def sdg_tile(n, color, side=1.0):
    sq = RoundedRectangle(corner_radius=0.1, width=side, height=side, fill_color=color, fill_opacity=1,
                          stroke_color=BLK, stroke_width=6)
    return VGroup(sq, Text(str(n), font=LAT, font_size=60 * side, color=WHITE, weight=HEAVY).move_to(sq))


def pbar(frac, color, W=5.0, h=0.5):
    track = RoundedRectangle(corner_radius=h / 2, width=W, height=h, fill_color="#1F2937", fill_opacity=1,
                             stroke_color=BLK, stroke_width=7)
    f = RoundedRectangle(corner_radius=h * 0.38, width=W * frac - 0.1, height=h * 0.76, fill_color=color,
                         fill_opacity=1, stroke_width=0)
    f.move_to(track.get_left() + RIGHT * (f.width / 2 + 0.05))
    return VGroup(track, f)


def poverty_visual(s=1.0):
    """Ethiopia + SDG 1 tile + a FULL yellow bar with '?': the trap claim, not the answer."""
    m = ethiopia(3.2)
    row = VGroup(sdg_tile(1, "#E5243B", 0.9), pbar(1.0, C_DONE, 4.2)).arrange(RIGHT, buff=0.2)
    row.next_to(m, DOWN, buff=0.35)
    return VGroup(m, row).scale(s)


# ---------------------------------------------------------------- variant A: poverty gone?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ድህነት", 116)
        h2 = amb("ጠፋ?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.02).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("ETHIOPIA · SDGs", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        v = poverty_visual(1.0).to_edge(RIGHT, buff=0.7)
        v.set_y((top - config.frame_height / 2) / 2 + 0.2)
        q = bold("?", 170, YEL, stroke=14).move_to(v[0].get_center())
        self.add(v, q, head, sub, band)


# ---------------------------------------------------------------- variant B: progress or done?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("PROGRESS", 100, C_PROG, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("DONE?", 100, YEL, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(11.6).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        b1 = pbar(0.55, C_PROG, 6.0, 0.6)
        b2 = pbar(1.0, YEL, 6.0, 0.6)
        bars = VGroup(b1, b2).arrange(DOWN, buff=0.4).next_to(row, DOWN, buff=0.6).to_edge(LEFT, buff=1.0)
        m = ethiopia(3.4).next_to(bars, RIGHT, buff=0.6)
        self.add(bars, m, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ኢትዮጵያ", 104)
        h2 = amb("ምን አሳካች?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        cols = [("#E5243B", 1), ("#C5192D", 4), ("#DD1367", 10), ("#3F7E44", 13)]
        sdg = VGroup(*[sdg_tile(n, c, 0.85) for c, n in cols]).arrange(RIGHT, buff=0.2)
        sdg.next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, sdg, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ድህነት", 130)
        h2 = amb("ጠፋ?", 140, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        v = poverty_visual(1.25).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=14).move_to(v[0].get_center())
        topic = bold("PROGRESS vs DONE", 52, C_PROG, stroke=8).scale_to_fit_width(6.0).next_to(v, DOWN, buff=0.4).set_x(-0.3)
        self.add(v, q, head, topic, band)
