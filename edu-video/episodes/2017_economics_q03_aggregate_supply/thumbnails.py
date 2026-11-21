"""2017 Economics Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q3" tag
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
QNO, YEAR, TOPIC = 3, "2017", "aggregate supply"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ኢኮኖሚክስ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ኢኮኖሚክስ · ECONOMICS", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


C_D, C_S, C_E = C_VX, "#FB923C", C_ACC
C_COST, C_PROD = "#F472B6", "#2DD4BF"


def mini_adas(w=4.6, h=3.6, q=True, arrows=False):
    """mini AD–AS diagram: both curves, a yellow equilibrium dot, NO shift shown (the answer stays hidden)."""
    ax = Axes(x_range=[0, 10, 10], y_range=[0, 10, 10], x_length=w, y_length=h,
              axis_config=dict(color=WHITE, stroke_width=7, include_ticks=False, tip_length=0.28, tip_width=0.28))
    ad = Line(ax.c2p(0.8, 8.9), ax.c2p(9.4, 2.0), color=C_D, stroke_width=16)
    as_ = Line(ax.c2p(0.8, 1.6), ax.c2p(9.4, 8.5), color=C_S, stroke_width=16)
    outl = VGroup(ad.copy().set_stroke(BLK, 26), as_.copy().set_stroke(BLK, 26))
    lad = bold("AD", 44, C_D, stroke=8).next_to(ad.get_end(), UP, buff=0.12)
    las = bold("AS", 44, C_S, stroke=8).next_to(as_.get_end(), UP, buff=0.12)
    e = Dot(ax.c2p(5.3, 5.25), radius=0.16, color=C_E).set_stroke(BLK, 5)
    plate = RoundedRectangle(corner_radius=0.25, width=w + 0.9, height=h + 0.8, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=5).move_to(ax)
    g = VGroup(plate, ax, outl, ad, as_, lad, las, e)
    if arrows:   # AS: left or right? both arrows, neither chosen
        p = ax.c2p(7.6, 7.0)
        g.add(Arrow(p, p + RIGHT * 1.0, buff=0, color=WHITE, stroke_width=12).set_z_index(5),
              Arrow(p, p + LEFT * 1.0, buff=0, color=WHITE, stroke_width=12).set_z_index(5))
    if q:
        g.add(bold("?", 120, YEL, stroke=12).move_to(ax.c2p(5.9, 2.3)))
    return g


def factory(s=1.0):
    """bold factory: sawtooth roof, chimney with smoke, yellow output crates on a belt."""
    chim = Rectangle(width=0.3, height=1.1, fill_color="#64748B", fill_opacity=1, stroke_color=BLK, stroke_width=5).move_to([0.72, 0.8, 0])
    body = Rectangle(width=2.3, height=1.05, fill_color="#475569", fill_opacity=1, stroke_color=BLK, stroke_width=6).move_to([0, -0.1, 0])
    teeth = VGroup(*[Polygon([x, 0.42, 0], [x, 0.88, 0], [x + 0.767, 0.42, 0], fill_color="#94A3B8", fill_opacity=1,
                             stroke_color=BLK, stroke_width=5) for x in (-1.15, -0.383, 0.383)])
    wins = VGroup(*[Square(0.26, fill_color="#FDE68A", fill_opacity=1, stroke_color=BLK, stroke_width=3) for _ in range(3)])
    wins.arrange(RIGHT, buff=0.22).move_to([-0.35, 0.0, 0])
    belt = Line([-1.2, -0.9, 0], [1.3, -0.9, 0], color=WHITE, stroke_width=8)
    crates = VGroup(*[Square(0.3, fill_color=C_E, fill_opacity=1, stroke_color=BLK, stroke_width=4) for _ in range(4)])
    crates.arrange(RIGHT, buff=0.08).next_to(belt, UP, buff=0.02).align_to(belt, LEFT).shift(RIGHT * 0.1)
    puffs = VGroup(*[Circle(radius=r, fill_color=WHITE, fill_opacity=0.6, stroke_width=0).move_to([0.75 + dx, 1.55 + dy, 0])
                     for r, dx, dy in ((0.14, 0, 0), (0.19, 0.18, 0.25), (0.24, 0.4, 0.58))])
    return VGroup(chim, puffs, body, teeth, wins, belt, crates).scale(s)


def lever(letter, color, s=1.0):
    plate = RoundedRectangle(corner_radius=0.12, width=0.7, height=1.3, fill_color="#1E293B", fill_opacity=1,
                             stroke_color=BLK, stroke_width=5)
    pivot = plate.get_bottom() + UP * 0.25
    rod = Line(pivot, pivot + UP * 1.15, color=WHITE, stroke_width=10)
    knob = Circle(radius=0.24, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=5).move_to(rod.get_end())
    t = Text(letter, font=LAT, font_size=30, color=BLK, weight=HEAVY).move_to(knob)
    handle = VGroup(rod, knob, t).rotate(0.4, about_point=pivot)
    return VGroup(plate, handle, Dot(pivot, radius=0.09, color=WHITE)).scale(s)


def levers(s=1.0):
    cols = {"A": C_COST, "B": C_D, "C": C_COST, "D": C_PROD}
    return VGroup(*[lever(k, cols[k], s) for k in "ABCD"]).arrange(RIGHT, buff=0.3)


def which_lever(size=96):
    """'የትኛው ማንሻ?' — which lever?"""
    return VGroup(amb("የትኛው", size), amb("ማንሻ?", size, YEL)).arrange(RIGHT, buff=0.3)


# ---------------------------------------------------------------- variant A: which lever makes the factory produce more?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ብዙ ለማምረት", 84)
        h2 = which_lever(96)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        head.scale_to_fit_width(min(head.width, 7.0)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        fac = factory(0.95).next_to(head, DOWN, buff=0.35).align_to(head, LEFT).shift(RIGHT * 0.2)
        lv = levers(0.75).next_to(fac, RIGHT, buff=0.45).align_to(fac, DOWN)
        m = mini_adas(4.0, 3.3).to_edge(RIGHT, buff=0.6)
        m.set_y((top - config.frame_height / 2) / 2 + 0.3)
        self.add(m, fac, lv, head, band)


# ---------------------------------------------------------------- variant B: left or right?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        row = VGroup(amb("ግራ", 120, "#FF8A3D", stroke=12), amb("ወይስ", 70, YEL), amb("ቀኝ?", 120, C_PROD, stroke=12)
                     ).arrange(RIGHT, buff=0.5)
        row.scale_to_fit_width(min(row.width, 9.5)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        m = mini_adas(3.8, 2.8, q=False, arrows=True).to_edge(LEFT, buff=0.9).to_edge(DOWN, buff=0.35)
        fac = factory(0.95).next_to(m, RIGHT, buff=0.7).shift(UP * 0.1)
        q = bold("?", 200, YEL, stroke=14).next_to(fac, RIGHT, buff=0.4).shift(UP * 0.1)
        self.add(m, fac, q, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ነው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("AGGREGATE SUPPLY", 40, C_S, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self)
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ብዙ ለማምረት", 100)
        h2 = which_lever(110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.15).scale_to_fit_width(6.2).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        fac = factory(1.05)
        lv = levers(0.7)
        row = VGroup(fac, lv).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
        row.scale_to_fit_width(min(row.width, 6.0)).next_to(head, DOWN, buff=0.45).set_x(-0.3)
        m = mini_adas(4.2, 2.6).next_to(row, DOWN, buff=0.45).set_x(-0.3)
        tp = bold("AGGREGATE SUPPLY", 44, C_S, stroke=8)
        tp.scale_to_fit_width(min(tp.width, 5.6)).next_to(m, DOWN, buff=0.3).set_x(-0.3)
        self.add(m, row, tp, head, band)
