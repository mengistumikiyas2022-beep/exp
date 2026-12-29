"""2017 Biology Q9 (which students test exhaled air for water vapour and carbon dioxide) YouTube thumbnails
(3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the three set-ups I (cold glass + blue paper), II (ice cubes), III (lime water + straw), each
    with "?"; the paper stays blue and the lime water stays clear, and no set-up is singled out — the answer is NOT
    shown. The versus variant puts ice and the blue paper at the same size, weight and colour.
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q9"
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
QNO, YEAR, TOPIC = 9, "2017", "exhaled air tests"
C_H2O, C_CO2, C_COB = "#7DD3FC", "#FB923C", "#2F5FD0"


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


# ---------------------------------------------------------------- the three set-ups (no answer shown)
def glass_paper():
    glass = Polygon([-0.5, 0.75, 0], [0.5, 0.75, 0], [0.4, -0.75, 0], [-0.4, -0.75, 0], fill_color="#E0F2FE",
                    fill_opacity=0.55, stroke_color=BLK, stroke_width=7)
    snow = VGroup(*[Line(LEFT * 0.16, RIGHT * 0.16, stroke_width=5, color=WHITE).rotate(a)
                    for a in (0, PI / 3, 2 * PI / 3)]).move_to([0.2, 0.45, 0])
    paper = Rectangle(width=0.32, height=1.2, fill_color=C_COB, fill_opacity=1, stroke_color=BLK,
                      stroke_width=6).move_to([0.95, 0.0, 0])
    return VGroup(glass, snow, paper)


def ice_cubes():
    dish = Ellipse(width=1.7, height=0.38, fill_color="#475569", fill_opacity=1, stroke_color=BLK,
                   stroke_width=6).move_to([0, -0.65, 0])
    cubes = VGroup()
    for (x, y, a) in ((-0.36, -0.2, 0.05), (0.36, -0.18, -0.08), (0.0, 0.5, 0.2)):
        cubes.add(RoundedRectangle(corner_radius=0.1, width=0.66, height=0.66, fill_color="#CFFAFE", fill_opacity=1,
                                   stroke_color=BLK, stroke_width=6).rotate(a).move_to([x, y, 0]))
    return VGroup(dish, cubes)


def lime_tube():
    def u(hw, top, cy, n=20):
        pts = [np.array([-hw, top, 0]), np.array([-hw, cy, 0])]
        pts += [np.array([hw * np.cos(a), cy + hw * np.sin(a), 0]) for a in np.linspace(PI, TAU, n)]
        return pts + [np.array([hw, top, 0])]
    out = VMobject(stroke_color=BLK, stroke_width=7).set_points_as_corners(u(0.34, 0.85, -0.55))
    liq = Polygon(*u(0.3, 0.2, -0.55), stroke_width=0, fill_color="#BAE6FD", fill_opacity=0.6)
    straw = Line([0.05, 1.25, 0], [0.05, -0.55, 0], stroke_width=12, color="#FDE68A").set_stroke(BLK, 16, background=True)
    return VGroup(liq, straw, out)


def setup_tile(k, size=2.3):
    art = (glass_paper, ice_cubes, lime_tube)[k - 1]()
    sq = RoundedRectangle(corner_radius=0.25, width=size, height=size, fill_color=WHITE, fill_opacity=0.94,
                          stroke_color=BLK, stroke_width=7)
    art.scale_to_fit_height(size * 0.62).move_to(sq).shift(DOWN * 0.07 * size)
    lab = Text(("I", "II", "III")[k - 1], font=LAT, font_size=44, color=BLK, weight=HEAVY)
    lab.move_to(sq.get_corner(UL) + np.array([0.15 + lab.width / 2, -0.32, 0]))
    q = bold("?", 70, YEL, stroke=10).move_to(sq.get_corner(UR) + np.array([-0.32, -0.38, 0]))
    return VGroup(sq, art, lab, q)


def three_setups(size=2.3, buff=0.3, direction=RIGHT):
    return VGroup(*[setup_tile(k, size) for k in (1, 2, 3)]).arrange(direction, buff=buff)


# ---------------------------------------------------------------- variant A: which student?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("የትኛው", 120, WHITE, stroke=14)
        h2 = amb("ተማሪ?", 120, YEL, stroke=14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_height(min(head.height, top - bot - 1.4))
        if head.width > 4.6:
            head.scale_to_fit_width(4.6)
        head.to_edge(LEFT, buff=0.6).set_y((top + bot) / 2 + 0.3)
        tiles = VGroup(setup_tile(1, 2.6), setup_tile(2, 2.6), setup_tile(3, 2.6))
        tiles[0].move_to(ORIGIN)
        tiles[1].next_to(tiles[0], RIGHT, buff=0.3)
        tiles[2].next_to(VGroup(tiles[0], tiles[1]), DOWN, buff=0.3).align_to(tiles[0], LEFT)   # bottom-right stays empty
        tiles.scale_to_fit_height(top - bot - 0.45)
        if tiles.width > 7.0:
            tiles.scale_to_fit_width(7.0)
        tiles.next_to(head, RIGHT, buff=0.5).align_to(UP * (top - 0.2), UP)
        self.add(tiles, head, band)


# ---------------------------------------------------------------- variant B: ice or cobalt paper?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        w1 = amb("በረዶ?", 104, WHITE, stroke=14)
        orr = amb("ወይስ", 56, YEL, stroke=10)
        w2 = amb("ኮባልት?", 104, WHITE, stroke=14)
        col = VGroup(w1, orr, w2).arrange(DOWN, buff=0.15)
        col.scale_to_fit_height(min(col.height, top - bot - 0.7))
        if col.width > 4.4:
            col.scale_to_fit_width(4.4)
        col.to_edge(LEFT, buff=0.7).set_y((top + bot) / 2)
        a = setup_tile(2, 2.9)
        b = setup_tile(1, 2.9)
        for t in (a, b):
            t.remove(t[2])     # no I / II label: the two candidates look exactly alike
        h2o = bold("H₂O ?", 64, C_H2O, stroke=12)
        pair = VGroup(a, b).arrange(RIGHT, buff=0.45)
        grp = VGroup(h2o, pair).arrange(DOWN, buff=0.25)
        grp.scale_to_fit_height(min(grp.height, top - bot - 0.5))
        if grp.width > 6.6:
            grp.scale_to_fit_width(6.6)
        grp.next_to(col, RIGHT, buff=0.6).align_to(UP * (top - 0.2), UP)
        self.add(grp, col, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = VGroup(amb("ውሃ እና", 84), bold("CO₂", 92, C_CO2, stroke=12)).arrange(RIGHT, buff=0.3)
        h2 = amb("የቱ?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        s3 = three_setups(1.7, 0.22)
        s3.next_to(head, DOWN, buff=0.35).align_to(head, LEFT)
        if s3.width > 6.0:
            s3.scale_to_fit_width(6.0).next_to(head, DOWN, buff=0.35).align_to(head, LEFT)
        if s3.get_bottom()[1] < bot + 0.25:
            s3.scale_to_fit_height(s3.height - (bot + 0.25 - s3.get_bottom()[1])).next_to(head, DOWN, buff=0.35
                                                                                         ).align_to(head, LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bot - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, s3, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        tiles = VGroup(setup_tile(1, 2.9), setup_tile(2, 2.9)).arrange(RIGHT, buff=0.3)
        t3 = setup_tile(3, 2.9).next_to(tiles, DOWN, buff=0.3)
        g = VGroup(tiles, t3)
        g.scale_to_fit_width(6.2)
        g.next_to(band, DOWN, buff=0.5).set_x(-0.3)
        words = VGroup(amb("የትኛው", 110, WHITE, stroke=14), amb("ተማሪ?", 110, YEL, stroke=14)).arrange(RIGHT, buff=0.3)
        words.scale_to_fit_width(min(words.width, 6.2))
        avail = g.get_bottom()[1] - 0.4 - (-5.4)
        if words.height > avail:
            words.scale_to_fit_height(avail)
        words.next_to(g, DOWN, buff=0.45).set_x(-0.3)
        self.add(g, words, band)
