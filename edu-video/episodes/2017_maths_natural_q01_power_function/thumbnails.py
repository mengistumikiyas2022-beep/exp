"""2017 Maths (Natural) Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2018 ማትሪክ · ፊዚክስ" pill top-left, "Q1" tag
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
QNO, YEAR, TOPIC = 1, "2017", "power function vs exponential"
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


def exam_card(width=6.2):
    """white exam-paper snippet with the exact option C text; 'uniform' circled in red."""
    head = Text("C", font=LAT, font_size=44, color="#5B21B6", weight=HEAVY)
    l1 = Text("Its acceleration stays", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2a = Text("uniform", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2b = Text("throughout its motion", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2 = VGroup(l2a, l2b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
    body = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    row = VGroup(head, body).arrange(RIGHT, buff=0.35)
    paper = RoundedRectangle(corner_radius=0.12, width=row.width + 0.7, height=row.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    row.move_to(paper)
    ring = Ellipse(width=l2a.width + 0.55, height=l2a.height + 0.5, color=C_BAD, stroke_width=9).move_to(l2a)
    ring.rotate(-6 * DEGREES)
    card = VGroup(paper, row, ring)
    return card.scale_to_fit_width(width), ring


def arrow_to(start, end, color=C_BAD):
    a = CurvedArrow(start, end, angle=-0.6, color=color, stroke_width=14, tip_length=0.42)
    return VGroup(a.copy().set_stroke(BLK, 24), a)


def car(color=C_VX, s=1.0):
    body = RoundedRectangle(corner_radius=0.12, width=1.3, height=0.4, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    cab = RoundedRectangle(corner_radius=0.12, width=0.7, height=0.32, fill_color=color, fill_opacity=1,
                           stroke_color=BLK, stroke_width=5).next_to(body, UP, buff=-0.05).shift(LEFT * 0.1)
    win = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.17, fill_color="#0B1020", fill_opacity=0.9,
                           stroke_width=0).move_to(cab).shift(DOWN * 0.02)
    wh = VGroup(*[Circle(radius=0.15, fill_color="#111", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
                  .move_to(body.get_bottom() + RIGHT * d) for d in (-0.4, 0.4)])
    return VGroup(cab, body, win, wh).scale(s)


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


C_X, C_K, C_POW, C_EXP = "#38BDF8", YEL, "#4ADE80", "#FB923C"


def mtex(tex_parts, size, colors, stroke=12):
    m = MathTex(*tex_parts, font_size=size)
    for i, col in enumerate(colors):
        m[i].set_color(col)
    return m.set_stroke(BLK, stroke, background=True)


def swap_pair(size=150):
    """x³  ⇄  3ˣ : the same symbols, x moved from the base to the exponent."""
    l = mtex(["x", "^{3}"], size, [C_X, YEL])
    r = mtex(["3", "^{x}"], size, [YEL, C_X])
    arr = MathTex(r"\rightleftarrows", font_size=size * 0.7, color=WHITE).set_stroke(BLK, 10, background=True)
    return VGroup(l, arr, r).arrange(RIGHT, buff=0.45)


# ---------------------------------------------------------------- variant A: where is x?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0B3B66", "#2563EB")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("x የት", 112)
        h2 = amb("ነው?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.02).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("POWER FUNCTION?", 40, C_POW, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        pair = swap_pair(150).scale_to_fit_width(5.4).to_edge(RIGHT, buff=0.55)
        pair.set_y((top - config.frame_height / 2) / 2 + 0.45)
        ring = Ellipse(width=pair[2][1].width + 0.7, height=pair[2][1].height + 0.6, color=C_BAD, stroke_width=10).move_to(pair[2][1])
        q = bold("?", 120, YEL, stroke=12).next_to(pair, DOWN, buff=0.0).set_x(pair[1].get_x())
        self.add(glow(pair, WHITE, w=24), pair, ring, q, head, sub, band)


# ---------------------------------------------------------------- variant B: power or exponential?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#064E3B", "#10B981")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("POWER", 100, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("EXPONENTIAL", 100, C_EXP, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.4).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        f1 = mtex(["k", r"\cdot", "x", "^{a}"], 130, [WHITE, WHITE, C_X, YEL])
        f2 = mtex(["b", "^{x}"], 130, [YEL, C_X])
        vs2 = bold("vs", 70, WHITE, stroke=10)
        pair = VGroup(f1, vs2, f2).arrange(RIGHT, buff=0.8).scale_to_fit_width(8.2)
        pair.move_to(LEFT * 1.4 + UP * ((top - config.frame_height / 2) / 2 - 0.1))
        q = bold("?", 200, YEL, stroke=14).next_to(pair, RIGHT, buff=0.7).shift(UP * 0.4)
        self.add(pair, q, row, band)


# ---------------------------------------------------------------- variant C: which one is NOT? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("አይደለም?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("NOT A POWER FUNCTION", 36, C_POW, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#0B3B66", "#2563EB")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("x የት", 124)
        h2 = amb("ነው?", 134, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        pair = swap_pair(120).scale_to_fit_width(5.8).next_to(head, DOWN, buff=0.7).set_x(-0.3)
        ring = Ellipse(width=pair[2][1].width + 0.6, height=pair[2][1].height + 0.5, color=C_BAD, stroke_width=10).move_to(pair[2][1])
        q = bold("?", 140, YEL, stroke=14).next_to(pair, DOWN, buff=0.2).set_x(-0.3)
        topic = bold("POWER FUNCTION?", 44, C_POW, stroke=8).scale_to_fit_width(5.6).next_to(q, DOWN, buff=0.3).set_x(-0.3)
        self.add(glow(pair, WHITE, w=24), pair, ring, q, head, topic, band)
