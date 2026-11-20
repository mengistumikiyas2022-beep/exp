"""2017 Maths (Natural) Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "chain rule: derivative of sqrt(1 - 2x)"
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


C_IN, C_OUT, C_X = "#38BDF8", "#FB923C", "#4ADE80"


def root_expr(size, stroke=12):
    """√(1 − 2x): radical orange (outer), 1 − 2x blue (inner)."""
    m = MathTex(r"\sqrt{1 - 2x}", font_size=size)
    m[0][:-4].set_color(C_OUT)
    m[0][-4:].set_color(C_IN)
    return m.set_stroke(BLK, stroke, background=True)


def fprime_q(size, stroke=10):
    m = MathTex(r"f'(x) = \,?", font_size=size)
    m[0][:-1].set_color(WHITE)
    m[0][-1].set_color(YEL)
    return m.set_stroke(BLK, stroke, background=True)


def gear(r, color, n=10):
    step = TAU / n
    pts = []
    for i in range(n):
        a = i * step
        for rr, da in ((r, 0.0), (r * 1.28, 0.18), (r * 1.28, 0.42), (r, 0.6)):
            pts.append(rr * np.array([np.cos(a + da * step), np.sin(a + da * step), 0]))
    body = Polygon(*pts, stroke_color=BLK, stroke_width=8, fill_color=color, fill_opacity=1)
    hub = Circle(radius=r * 0.32, stroke_color=BLK, stroke_width=8, fill_color=WHITE, fill_opacity=1)
    return VGroup(body, hub)


def inner_ring(expr):
    inner = expr[0][-4:]
    return Ellipse(width=inner.width + 0.75, height=expr.height + 0.45, color=C_BAD, stroke_width=12).move_to(inner)


# ---------------------------------------------------------------- variant A: forgot the inside?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#2E1065", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ውስጡን", 116)
        h2 = amb("ረሳችሁ?", 112, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("CHAIN RULE", 46, C_X, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        expr = root_expr(150).scale_to_fit_width(5.6).to_edge(RIGHT, buff=0.6)
        expr.set_y(top - 0.55 - expr.height / 2)
        ring = inner_ring(expr)
        fq = fprime_q(120).next_to(expr, DOWN, buff=0.55).align_to(expr, LEFT).shift(LEFT * 0.6)
        self.add(glow(expr, WHITE, w=24), expr, ring, fq, head, sub, band)


# ---------------------------------------------------------------- variant B: outside × inside (two gears)
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = amb("ውጭ", 120, WHITE)
        x = bold("×", 110, YEL, stroke=12)
        w2 = amb("ውስጥ", 120, C_IN)
        row = VGroup(w1, x, w2).arrange(RIGHT, buff=0.4).scale_to_fit_width(7.0).to_edge(LEFT, buff=0.6)
        row.set_y(top - 0.45 - row.height / 2)
        expr = VGroup(MathTex(r"\big(", font_size=120), root_expr(120), MathTex(r"\big)'", font_size=120),
                      MathTex(r"= \,?", font_size=120, color=YEL)).arrange(RIGHT, buff=0.1)
        for k in (0, 2, 3):
            expr[k].set_stroke(BLK, 12, background=True)
        expr.scale_to_fit_width(7.4).next_to(row, DOWN, buff=0.6).align_to(row, LEFT)
        g1 = gear(1.05, C_OUT)
        g2 = gear(0.62, C_IN).next_to(g1, DR, buff=-0.35)
        gears = VGroup(g1, g2).to_edge(RIGHT, buff=0.7).set_y(top - 1.75)
        self.add(gears, expr, row, band)


# ---------------------------------------------------------------- variant C: which one? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ነው?", 116, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        expr = VGroup(fprime_q(80)).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, expr, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#2E1065", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ውስጡን", 124)
        h2 = amb("ረሳችሁ?", 118, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        expr = root_expr(140).scale_to_fit_width(5.2).next_to(head, DOWN, buff=0.8).set_x(-0.3)
        ring = inner_ring(expr)
        fq = fprime_q(100).next_to(expr, DOWN, buff=0.5).set_x(-0.3)
        topic = bold("CHAIN RULE", 56, C_X, stroke=8).next_to(fq, DOWN, buff=0.45).set_x(-0.3)
        self.add(glow(expr, WHITE, w=24), expr, ring, fq, head, topic, band)
