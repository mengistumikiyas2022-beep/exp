"""2017 Maths (Natural) Q9 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the subtraction sign of f − g is circled on the exam card; no option or result is shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ · ሒሳብ · NATURAL" on top, red "Q9" tag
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
QNO, YEAR, TOPIC = 9, "2017", "adding / subtracting / multiplying polynomials"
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


C3, C2, C1, C0, C_FLIP = "#38BDF8", "#FB923C", "#F472B6", "#CBD5E1", "#FACC15"


def fminusg(size=150):
    """'f − g = ?' with the minus in yellow (the trap) and a yellow question mark."""
    m = MathTex("f", "-", "g", r"=\,?", font_size=size)
    for i, col in ((0, WHITE), (1, C_FLIP), (2, WHITE), (3, YEL)):
        m[i].set_color(col).set_stroke(col, 5)
    return m.set_stroke(BLK, 14, background=True)


def exam_card(width=6.2):
    """white exam-paper snippet: f, g and 'f(x) − g(x) = ?' with the minus circled in red. No option is shown."""
    ink = "#111"
    rows = [MathTex(r"f(x) = x^3 + 2x + 1", font_size=46, color=ink),
            MathTex(r"g(x) = x^2 + 1", font_size=46, color=ink),
            MathTex(r"f(x)", "-", r"g(x) = \,?", font_size=50, color=ink)]
    for r in rows:
        r.set_stroke(ink, 1.6)
    lines = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.26)
    paper = RoundedRectangle(corner_radius=0.12, width=lines.width + 0.8, height=lines.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    lines.move_to(paper)
    ring = Circle(radius=0.3, color=C_BAD, stroke_width=9).move_to(rows[2][1])
    return VGroup(paper, lines, ring).scale_to_fit_width(width)


def flip_pair(size=96):
    """'−( x² + 1 )' — which sign does the 1 get?"""
    m = MathTex("-", "(", "x^2", "+", "1", ")", font_size=size)
    for i, col in ((0, C_FLIP), (1, WHITE), (2, C2), (3, WHITE), (4, C0), (5, WHITE)):
        m[i].set_color(col).set_stroke(col, 4)
    return m.set_stroke(BLK, 12, background=True)


# ---------------------------------------------------------------- variant A: f − g = ?  (the minus circled)
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band()
        top = band.get_bottom()[1]
        r = fminusg(170).to_edge(LEFT, buff=0.7)
        r.set_y(top - 0.4 - r.height / 2)
        h = amb("ምልክቱ!", 110, YEL).next_to(r, DOWN, buff=0.35, aligned_edge=LEFT)
        card = exam_card(5.6).move_to([3.55, top - 0.45 - 1.35, 0])
        self.add(glow(card[0], WHITE, w=24), card, r, h, band)


# ---------------------------------------------------------------- variant B: +1 ? −1
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]

        def tile(tex):
            t = MathTex(tex, font_size=150, color=WHITE).set_stroke(WHITE, 5).set_stroke(BLK, 14, background=True)
            box = RoundedRectangle(corner_radius=0.3, width=t.width + 0.9, height=t.height + 0.6, fill_color="#111827",
                                   fill_opacity=0.92, stroke_color=WHITE, stroke_width=8)
            return VGroup(box, t.move_to(box))
        a, b = tile("+1"), tile("-1")
        q = bold("?", 200, YEL, stroke=16)
        row = VGroup(a, q, b).arrange(RIGHT, buff=0.45)
        if row.width > 10.0:
            row.scale_to_fit_width(10.0)
        row.move_to([-0.6, top - 0.35 - row.height / 2, 0])
        sub = flip_pair(104).next_to(row, DOWN, buff=0.45).align_to(row, LEFT).shift(RIGHT * 0.2)
        self.add(row, sub, band)


# ---------------------------------------------------------------- variant C: which one is right? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E0B5C", "#7C2BEA")
        band = exam_band()
        top = band.get_bottom()[1]
        r = MathTex(r"f \pm g", font_size=150, color=WHITE).set_stroke(WHITE, 5).set_stroke(BLK, 14, background=True)
        r.to_edge(LEFT, buff=0.6).set_y(top - 0.4 - r.height / 2)
        h = amb("የትኛው ትክክል?", 84, YEL).next_to(r, DOWN, buff=0.3, aligned_edge=LEFT)
        sub = bold("POLYNOMIALS", 52, WHITE, stroke=8).next_to(h, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#831843", "#EC4899")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        r = fminusg(160).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        h = amb("ምልክቱ!", 120, YEL).next_to(r, DOWN, buff=0.3).set_x(-0.3)
        h.scale_to_fit_width(min(h.width, 6.4))
        card = exam_card(5.6).next_to(h, DOWN, buff=0.5).set_x(-0.3)
        self.add(card, r, h, band)
