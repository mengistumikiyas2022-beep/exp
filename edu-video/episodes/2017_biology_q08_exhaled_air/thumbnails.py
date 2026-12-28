"""2017 Biology Q8 (percentages of nitrogen, oxygen and carbon dioxide in exhaled air) YouTube thumbnails
(3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a head breathing out a cloud of gas bubbles labelled N₂ / O₂ / CO₂, each with "?" instead of a
    number; the versus variant puts the two candidate oxygen values "16%?" and "4%?" at the same size, weight and
    colour — the answer is NOT shown
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q8"
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "pipeline"))
sys.path.insert(0, str(HERE))
from voicesync import AM_FONT, C_BAD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 8, "2017", "exhaled air"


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


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ባዮሎጂ · BIOLOGY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


C_N2, C_O2, C_CO2 = "#CBD5E1", "#22D3EE", "#FB923C"
SKIN = "#E0B084"


def breath_head(s=1.0):
    """a head in profile breathing out a cloud: small gas dots plus three big bubbles N₂ / O₂ / CO₂, each '?'."""
    h = Circle(radius=1.0, fill_color=SKIN, fill_opacity=1, stroke_color=BLK, stroke_width=7)
    hair = Arc(radius=1.03, start_angle=PI * 0.35, angle=PI * 0.9, stroke_color="#1F2937", stroke_width=22)
    eye = Dot(h.get_center() + RIGHT * 0.45 + UP * 0.25, radius=0.09, color=BLK)
    mo = Circle(radius=0.14, fill_color="#7F1D1D", fill_opacity=1, stroke_color=BLK, stroke_width=4).move_to(
        h.get_center() + RIGHT * 0.72 + DOWN * 0.35)
    neck = Rectangle(width=0.6, height=0.5, fill_color=SKIN, fill_opacity=1, stroke_width=0).next_to(h, DOWN, buff=-0.12)
    body = RoundedRectangle(corner_radius=0.4, width=2.1, height=0.9, fill_color="#1E293B", fill_opacity=1,
                            stroke_color=BLK, stroke_width=6).next_to(neck, DOWN, buff=-0.06)
    person = VGroup(body, neck, h, hair, eye, mo)
    m = mo.get_center()
    rng = np.random.default_rng(3)
    dots = VGroup()
    for k in range(26):
        u = rng.uniform(0.05, 1)
        col = [C_N2] * 5 + [C_O2] * 2 + [C_CO2]
        dots.add(Dot(m + np.array([0.3 + 3.6 * u, rng.uniform(-0.6, 0.6) * (0.3 + 1.5 * u), 0]), radius=0.09,
                     color=col[k % len(col)]).set_stroke(BLK, 2))
    bubbles = VGroup()
    for (lab, col, dx, dy, r) in (("N₂", C_N2, 2.2, 1.0, 0.72), ("O₂", C_O2, 3.4, -0.25, 0.72), ("CO₂", C_CO2, 2.0, -1.35, 0.72)):
        c = Circle(radius=r, fill_color=col, fill_opacity=1, stroke_color=BLK, stroke_width=7).move_to(m + np.array([dx, dy, 0]))
        t = VGroup(Text(lab, font=LAT, font_size=40, color=BLK, weight=HEAVY),
                   Text("?", font=LAT, font_size=46, color=BLK, weight=HEAVY)).arrange(DOWN, buff=0.02).move_to(c)
        bubbles.add(VGroup(c, t))
    return VGroup(person, dots, bubbles).scale(s)


def pair_words(size=88):
    """16%? and 4%? (the two oxygen values the options offer) — equal size, weight and fill: neither is singled out."""
    w1 = bold("16%?", size, WHITE, stroke=14)
    orr = amb("ወይስ", size * 0.5, YEL, stroke=10)
    w2 = bold("4%?", size, WHITE, stroke=14)
    return VGroup(w1, orr, w2).arrange(DOWN, buff=0.12)


# ---------------------------------------------------------------- variant A: how much oxygen is left?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = bold("O₂", 150, C_O2, stroke=14)
        h2 = amb("ስንት %?", 104, YEL, stroke=14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_height(min(head.height, top - bot - 1.2))
        if head.width > 5.0:
            head.scale_to_fit_width(5.0)
        head.to_edge(LEFT, buff=0.6).set_y((top + bot) / 2 + 0.2)
        g = breath_head()
        g.scale_to_fit_height(top - bot - 0.7)
        if g.width > 7.2:
            g.scale_to_fit_width(7.2)
        g.next_to(head, RIGHT, buff=0.4).set_y((top + bot) / 2 + 0.15)
        self.add(g, head, band)


# ---------------------------------------------------------------- variant B: 16 % or 4 % oxygen?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        lab = bold("O₂ =", 84, C_O2, stroke=12)
        words = pair_words(108)
        col = VGroup(lab, words).arrange(DOWN, buff=0.15)
        col.scale_to_fit_height(min(col.height, top - bot - 0.6))
        if col.width > 4.6:
            col.scale_to_fit_width(4.6)
        col.to_edge(LEFT, buff=0.7).set_y((top + bot) / 2)
        g = breath_head()
        g.scale_to_fit_height(top - bot - 0.9)
        if g.width > 7.2:
            g.scale_to_fit_width(7.2)
        g.next_to(col, RIGHT, buff=0.5).set_y((top + bot) / 2 + 0.25)
        self.add(g, col, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("የምናስወጣው አየር", 80)
        h2 = amb("የቱ ትክክል?", 84, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        g = breath_head(0.55)
        g.next_to(head, DOWN, buff=0.25).set_x(head.get_center()[0])
        if g.get_bottom()[1] < bot + 0.2:
            g.scale_to_fit_height(g.height - (bot + 0.2 - g.get_bottom()[1])).next_to(head, DOWN, buff=0.25
                                                                                      ).set_x(head.get_center()[0])
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bot - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, g, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        g = breath_head()
        g.scale_to_fit_width(6.2)
        g.next_to(band, DOWN, buff=0.5).set_x(-0.3)
        words = VGroup(bold("O₂", 130, C_O2, stroke=14), amb("ስንት %?", 96, YEL, stroke=14)).arrange(RIGHT, buff=0.3)
        words.scale_to_fit_width(min(words.width, 6.0))
        avail = g.get_bottom()[1] - 0.4 - (-5.4)
        if words.height > avail:
            words.scale_to_fit_height(avail)
        words.next_to(g, DOWN, buff=0.5).set_x(-0.3)
        self.add(g, words, band)
