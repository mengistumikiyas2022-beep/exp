"""2017 Maths (Social) Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: two look-alike theorem statements / a remainder box with "?", the answer is NOT shown
  * series identity in the same place every episode: yellow exam band on top, red "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "factor theorem vs remainder theorem"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "SOCIAL"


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


C_ROOT, C_REM, C_F = "#4ADE80", "#FB923C", "#38BDF8"


def paper(tex, width, size=44):
    """white exam-paper strip with one statement (black LaTeX)."""
    t = Tex(r"\sffamily\bfseries\boldmath " + tex, font_size=size, color="#111")
    box = RoundedRectangle(corner_radius=0.14, width=t.width + 0.6, height=t.height + 0.5, fill_color="#FAFAF5",
                           fill_opacity=1, stroke_color=BLK, stroke_width=7)
    g = VGroup(box, t.move_to(box))
    return g.scale_to_fit_width(width)


def twins(width=5.6, vertical=True):
    """the two look-alike statements, same paper, same weight: which one is the Factor Theorem?"""
    p1 = paper(r"$f(c) = 0 \iff (x - c)$ is a factor", width)
    p2 = paper(r"remainder $= f(c)$", width * 0.62)
    eq = MathTex(r"\approx", font_size=110, color=YEL).set_stroke(BLK, 10, background=True)
    g = VGroup(p1, eq, p2).arrange(DOWN if vertical else RIGHT, buff=0.18)
    p1.rotate(2 * DEGREES); p2.rotate(-3 * DEGREES)
    q = bold("?", 170, YEL, stroke=16).next_to(g, RIGHT, buff=0.1).shift(UP * 0.2)
    return VGroup(g, glow(q, YEL, w=28), q)


def synth_mini(fs=64):
    """synthetic division by x − 2 with the remainder box left as '?'."""
    def n(v, col=WHITE):
        return MathTex(str(v), font_size=fs, color=col).set_stroke(BLK, 8, background=True)
    col = 1.1
    top = VGroup(*[n(v).move_to([j * col, 0, 0]) for j, v in enumerate((1, -2, 1, -2))])
    mid = VGroup(*[n(v, C_ROOT).move_to([j * col, -0.85, 0]) for j, v in ((1, 2), (2, 0), (3, 2))])
    bot = VGroup(*[n(v).move_to([j * col, -1.9, 0]) for j, v in enumerate((1, 0, 1))])
    c = n(2, C_ROOT).move_to([-1.25, 0, 0])
    vl = Line([-0.7, 0.45, 0], [-0.7, -1.3, 0], color=WHITE, stroke_width=8).set_stroke(BLK, 14, background=True)
    hl = Line([-0.7, -1.35, 0], [3 * col + 0.55, -1.35, 0], color=WHITE, stroke_width=8)
    hl.set_stroke(BLK, 14, background=True)
    box = RoundedRectangle(corner_radius=0.12, width=1.0, height=0.95, fill_color=YEL, fill_opacity=1,
                           stroke_color=BLK, stroke_width=7).move_to([3 * col, -1.9, 0])
    q = bold("?", 80, BLK, stroke=0).move_to(box)
    return VGroup(vl, hl, c, top, mid, bot, box, q)


def graph_mini(w=4.6, h=3.6):
    ax = Axes(x_range=[-0.5, 3, 1], y_range=[-4, 6, 2], x_length=w, y_length=h,
              axis_config=dict(color=WHITE, stroke_width=6, include_tip=False))
    f = lambda x: x ** 3 - 2 * x ** 2 + x - 2  # noqa: E731
    cur = ax.plot(f, x_range=[-0.45, 2.62], color=C_F, stroke_width=12)
    cur_o = cur.copy().set_stroke(BLK, 20)
    d = Dot(ax.c2p(2, 0), radius=0.16, color=C_ROOT).set_stroke(BLK, 4)
    lb = MathTex("(x - 2)?", font_size=60, color=C_ROOT).set_stroke(BLK, 9, background=True)
    lb.next_to(ax.c2p(2, 0), DR, buff=0.15)
    return VGroup(ax, cur_o, cur, glow(d, C_ROOT, w=30), d, lb)


# ---------------------------------------------------------------- variant A: two look-alike twins
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የቱ ነው", 104)
        h2 = bold("FACTOR", 104, YEL, stroke=12)
        h3 = bold("THEOREM?", 84, YEL, stroke=12)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.08).to_edge(LEFT, buff=0.55)
        head.set_y((top - config.frame_height / 2) / 2 + 0.1)
        t = twins(6.3).to_edge(RIGHT, buff=0.3)
        t.set_y((top - config.frame_height / 2) / 2 + 0.15)
        self.add(t, head, band)


# ---------------------------------------------------------------- variant B: factor or remainder?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        row = VGroup(bold("FACTOR", 96, C_ROOT, stroke=12), amb("ወይስ", 60, YEL), bold("REMAINDER?", 96, WHITE, stroke=12))
        row.arrange(RIGHT, buff=0.4).scale_to_fit_width(12.2).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        g = graph_mini(4.4, 3.3)
        s = synth_mini(60)
        pair = VGroup(g, s).arrange(RIGHT, buff=0.9).scale_to_fit_height(3.6)
        if pair.width > 10.6:
            pair.scale_to_fit_width(10.6)
        pair.next_to(row, DOWN, buff=0.35).set_x(-0.7)
        self.add(pair, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0B3B66", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ልክ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("FACTOR THEOREM", 44, C_ROOT, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L, v in zip("ABCD", (r"f(c) = 0", r"f(a)f(b)<0", r"f = gq + r", r"r = f(c)")):
            sq = RoundedRectangle(corner_radius=0.22, width=3.3, height=1.9, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            m = MathTex(v, font_size=56, color=BLK)
            m.scale_to_fit_width(min(m.width, 2.7))
            t = VGroup(Text(L, font=LAT, font_size=56, color="#5B21B6", weight=HEAVY), m).arrange(DOWN, buff=0.12)
            tiles.add(VGroup(sq, t.move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.25)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9)
        if tiles.width > 6.4:
            tiles.scale_to_fit_width(6.4)
        tiles.to_edge(RIGHT, buff=0.5)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("የቱ ነው", 120)
        h2 = bold("FACTOR", 120, YEL, stroke=12)
        h3 = bold("THEOREM?", 96, YEL, stroke=12)
        head = VGroup(h1, h2, h3).arrange(DOWN, buff=0.08).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        t = twins(5.4).next_to(head, DOWN, buff=0.5).set_x(-0.3)
        if t.width > 6.6:
            t.scale_to_fit_width(6.6).set_x(-0.3)
        self.add(t, head, band)
