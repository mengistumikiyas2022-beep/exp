"""2017 Maths (Natural) Q11 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the two turning points carry a "?" — neither is labelled min or max, and no order is shown,
    so the answer (which point comes first) is not given away
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q11" tag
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
QNO, YEAR, TOPIC = 11, "2017", "local minimum and local maximum of f(x) = x³ − 3x² + 3"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "NATURAL"
C_F = "#0F766E"


def f(x):
    return x ** 3 - 3 * x ** 2 + 3


def x_at(y, a=-2.0, b=0.0):
    """x in (−2, 0) where the curve reaches height y (it rises there)."""
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < y else (a, m)
    return (a + b) / 2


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
    scene.add(bg, rays)


def pill(text, size=30, fg=BLK, bgc=YEL, font=AM_FONT):
    t = Text(text, font=font, font_size=size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.45, height=t.height + 0.28,
                           fill_color=bgc, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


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


def formula(size=96):
    """'f(x) = x³ − 3x² + 3' in white with a black outline."""
    m = MathTex("f(x)=x^3-3x^2+3", font_size=size, color=WHITE).set_stroke(WHITE, 3)
    return m.set_stroke(BLK, 12, background=True)


def mini_graph(width=5.6):
    """white card: the cubic on (−2, 3) with its two turning points, each carrying a yellow '?' (neither named)."""
    ink = "#111"
    ax = Axes(x_range=[-2, 3.5, 1], y_range=[-4.5, 4.5, 1], x_length=5.0, y_length=3.6,
              axis_config=dict(color="#555", stroke_width=4, include_tip=False, tick_size=0.06))
    lo = x_at(-4.5)   # where the curve leaves the card's bottom
    curve = ax.plot(f, x_range=[lo, 3, 0.01], color=C_F, stroke_width=9)
    end = Circle(radius=0.11, stroke_color=C_F, stroke_width=6, fill_color="#FAFAF5", fill_opacity=1)
    end.move_to(ax.c2p(3, 3))
    parts = [ax, curve, end]
    for x, side in ((0, UP), (2, DOWN)):
        d = Dot(ax.c2p(x, f(x)), radius=0.15, color=ink)
        q = MathTex("?", font_size=80, color="#CA8A04").set_stroke("#CA8A04", 3)
        q.next_to(d, side, buff=0.12)
        if x == 0:
            q.shift(LEFT * 0.35)
        parts += [d, q]
    pic = VGroup(*parts)
    paper = RoundedRectangle(corner_radius=0.14, width=pic.width + 0.8, height=pic.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    return VGroup(paper, pic.move_to(paper)).scale_to_fit_width(width)


def pt_tile(tex, size=150):
    t = MathTex(tex, font_size=size, color=WHITE).set_stroke(WHITE, 5).set_stroke(BLK, 14, background=True)
    box = RoundedRectangle(corner_radius=0.3, width=t.width + 0.9, height=t.height + 0.7, fill_color="#111827",
                           fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
    return VGroup(box, t.move_to(box))


# ---------------------------------------------------------------- variant A: which point comes first?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        r = formula(84)
        r.scale_to_fit_width(min(r.width, 7.0)).to_edge(LEFT, buff=0.6)
        r.set_y(top - 0.45 - r.height / 2)
        h = amb("የትኛው ይቀድማል?", 100, YEL)
        h.scale_to_fit_width(min(h.width, 7.6)).next_to(r, DOWN, buff=0.45, aligned_edge=LEFT)
        h2 = bold("MIN · MAX", 64, WHITE, stroke=9).next_to(h, DOWN, buff=0.35, aligned_edge=LEFT)
        card = mini_graph(4.9).next_to(band, DOWN, buff=0.4).to_edge(RIGHT, buff=0.45)
        self.add(glow(card[0], WHITE, w=24), card, r, h, h2, band)


# ---------------------------------------------------------------- variant B: (0, 3) ⇄ (2, −1)
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        a, b = pt_tile(r"(0,\,3)"), pt_tile(r"(2,\,-1)")
        sw = MathTex(r"\rightleftarrows", font_size=170, color=YEL).set_stroke(YEL, 4)
        sw.set_stroke(BLK, 14, background=True)
        row = VGroup(a, sw, b).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, 11.6))
        row.move_to([-0.6, top - 0.45 - row.height / 2, 0])
        sub = bold("MIN, MAX?", 110, YEL, stroke=14).next_to(row, DOWN, buff=0.5).align_to(row, LEFT)
        self.add(row, sub, band)


# ---------------------------------------------------------------- variant C: which one is right? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E0B5C", "#7C2BEA")
        band = exam_band()
        top = band.get_bottom()[1]
        r = formula(80)
        r.to_edge(LEFT, buff=0.6).set_y(top - 0.45 - r.height / 2)
        h = amb("የትኛው ትክክል?", 84, YEL).next_to(r, DOWN, buff=0.4, aligned_edge=LEFT)
        sub = bold("LOCAL MIN & MAX", 56, WHITE, stroke=8).next_to(h, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        bottom = -config.frame_height / 2
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.35), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, sub, r, h, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        r = formula(80).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        r.scale_to_fit_width(min(r.width, 6.4))
        h = amb("የትኛው ይቀድማል?", 110, YEL).next_to(r, DOWN, buff=0.35).set_x(-0.3)
        h.scale_to_fit_width(min(h.width, 6.4))
        h2 = bold("MIN · MAX", 76, WHITE, stroke=9).next_to(h, DOWN, buff=0.3).set_x(-0.3)
        card = mini_graph(5.6).next_to(h2, DOWN, buff=0.45).set_x(-0.3)
        self.add(card, r, h, h2, band)
