"""2017 Maths (Natural) Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q3" tag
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
QNO, YEAR, TOPIC = 3, "2017", "scalar vs vector quantities"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "NATURAL"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ሒሳብ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def arrow_to(start, end, color=C_BAD):
    a = CurvedArrow(start, end, angle=-0.6, color=color, stroke_width=14, tip_length=0.42)
    return VGroup(a.copy().set_stroke(BLK, 24), a)


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2s = Text(SUBJ, font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    l2t = pill(SUBJ_TAG, 20, fg=WHITE, bgc="#5B21B6", font=LAT)
    l2 = VGroup(l2s, l2t).arrange(RIGHT, buff=0.15)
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


C_MAG, C_DIR, C_VEC = "#FB923C", "#38BDF8", "#4ADE80"


def compass_icon(r=1.3, ang=PI / 2):
    disc = Circle(radius=r, fill_color=WHITE, fill_opacity=0.95, stroke_color=BLK, stroke_width=10)
    ring = Circle(radius=r * 0.86, stroke_color=C_DIR, stroke_width=8)
    letters = VGroup(*[Text(s, font=LAT, font_size=int(34 * r), color=BLK, weight=HEAVY).move_to(v * r * 0.66)
                       for s, v in (("N", UP), ("E", RIGHT), ("S", DOWN), ("W", LEFT))])
    head = Polygon([0, r * 0.62, 0], [-0.14 * r, 0, 0], [0.14 * r, 0, 0], fill_color=C_DIR, fill_opacity=1,
                   stroke_color=BLK, stroke_width=5)
    tail = Polygon([0, -r * 0.62, 0], [-0.14 * r, 0, 0], [0.14 * r, 0, 0], fill_color="#94A3B8", fill_opacity=1,
                   stroke_color=BLK, stroke_width=5)
    needle = VGroup(head, tail, Dot(radius=0.08 * r, color=BLK)).rotate(ang - PI / 2, about_point=ORIGIN)
    return VGroup(disc, ring, letters, needle)


def thermo_icon(h=3.2):
    tube = RoundedRectangle(corner_radius=0.24, width=0.5, height=h, fill_color=WHITE, fill_opacity=0.95,
                            stroke_color=BLK, stroke_width=9)
    bulb = Circle(radius=0.45, fill_color="#EF4444", fill_opacity=1, stroke_color=BLK, stroke_width=9).move_to(tube.get_bottom())
    merc = Rectangle(width=0.22, height=h * 0.6, fill_color="#EF4444", fill_opacity=1, stroke_width=0)
    merc.move_to(tube.get_bottom() + UP * h * 0.3)
    return VGroup(tube, merc, bulb)


def big_arrow(length=3.6, color=C_VEC):
    a = Arrow(LEFT * length / 2, RIGHT * length / 2, buff=0, color=color, stroke_width=26, max_tip_length_to_length_ratio=0.3,
              max_stroke_width_to_length_ratio=20)
    return VGroup(a.copy().set_stroke(BLK, 40).set_fill(BLK), a)


# ---------------------------------------------------------------- variant A: only direction?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0B1F5C", "#2563EB")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("አቅጣጫ", 120, C_DIR)
        h2 = amb("ብቻ?", 124, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("SCALAR · VECTOR", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        cp = compass_icon(1.55).to_edge(RIGHT, buff=1.0).set_y(top - 0.45 - 1.55)
        q = bold("? m", 90, YEL, stroke=12).next_to(cp, LEFT, buff=0.35).shift(DOWN * 0.9)
        self.add(glow(cp[0], WHITE, w=24), cp, q, head, sub, band)


# ---------------------------------------------------------------- variant B: scalar ? vector
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        s = bold("SCALAR", 100, YEL, stroke=14)
        v = bold("VECTOR", 100, C_VEC, stroke=14)
        q = bold("?", 120, WHITE, stroke=14)
        row = VGroup(s, q, v).arrange(RIGHT, buff=0.4).scale_to_fit_width(11.6).move_to([0, top - 0.25, 0])
        row.shift(DOWN * row.height / 2)
        th = thermo_icon(2.9).move_to([-4.4, -2.0, 0])
        tl = bold("25 °C", 70, WHITE, stroke=10).next_to(th, RIGHT, buff=0.35)
        ar = big_arrow(3.0).move_to([2.2, -2.0, 0])
        al = bold("5 m", 70, WHITE, stroke=10).next_to(ar, UP, buff=0.2)
        self.add(th, tl, ar, al, row, band)


# ---------------------------------------------------------------- variant C: which one? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 100, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("SCALAR vs VECTOR", 46, WHITE, stroke=8).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0B1F5C", "#2563EB")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("አቅጣጫ", 124, C_DIR)
        h2 = amb("ብቻ?", 124, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        cp = compass_icon(1.5).next_to(head, DOWN, buff=0.6).set_x(-1.3)
        q = bold("? m", 90, YEL, stroke=12).next_to(cp, RIGHT, buff=0.25).shift(DOWN * 0.5)
        topic = bold("SCALAR vs VECTOR", 56, WHITE, stroke=8)
        topic.scale_to_fit_width(6.4).next_to(cp, DOWN, buff=0.6).set_x(-0.3)
        self.add(glow(cp[0], WHITE, w=24), cp, q, head, topic, band)
