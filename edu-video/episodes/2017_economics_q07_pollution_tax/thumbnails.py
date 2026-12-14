"""2017 Economics Q7 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a factory pouring brown waste into a river, a dead fish, and "TAX ?" / "SUBSIDY ?" as two
    identical white chips — neither is marked
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q7" tag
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
QNO, YEAR, TOPIC = 7, "2017", "market failure: river pollution"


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


NEU = "#F1F5F9"


def chip(text, size=40):
    t = bold(text, size, NEU, stroke=8)
    box = RoundedRectangle(corner_radius=0.18, width=t.width + 0.5, height=t.height + 0.32, fill_color=BLK,
                           fill_opacity=0.7, stroke_color=NEU, stroke_width=5)
    return VGroup(box, t.move_to(box))


def mini_river(w=4.6, chips=True):
    """factory + waste pipe + brown plume in a cyan river + a dead fish; TAX ? / SUBSIDY ? as identical white chips."""
    s = w / 6.0
    h = 3.6 * s

    def pt(x, y):
        return np.array([x * s, y * s, 0.0])
    plate = RoundedRectangle(corner_radius=0.25, width=w + 0.5, height=h + 0.6, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=5).move_to(pt(0, 0.1))
    xs = np.linspace(-3, 3, 40)
    river = Polygon(*[pt(x, -0.45 + 0.06 * np.sin(2.2 * x)) for x in xs],
                    *[pt(x, -1.5 + 0.06 * np.sin(2.2 * x + 1.3)) for x in xs[::-1]],
                    stroke_color=BLK, stroke_width=6, fill_color="#22D3EE", fill_opacity=1)
    us = np.linspace(0, 1, 18)
    plume = Polygon(*[pt(-0.9 + 3.6 * u, -0.5) for u in us],
                    *[pt(-0.9 + 3.6 * u, -0.5 - 0.85 * np.sin(PI * u) ** 0.6) for u in us[::-1]],
                    stroke_width=0, fill_color="#7C2D12", fill_opacity=0.95)
    body = Rectangle(width=1.7 * s, height=1.05 * s, fill_color="#64748B", fill_opacity=1, stroke_color=BLK,
                     stroke_width=6).move_to(pt(-2.0, 0.2))
    roof = VGroup(*[Polygon(pt(-2.85 + 0.567 * k, 0.72), pt(-2.283 + 0.567 * k, 0.72), pt(-2.283 + 0.567 * k, 1.1),
                            fill_color="#94A3B8", fill_opacity=1, stroke_color=BLK, stroke_width=5) for k in range(3)])
    chim = Rectangle(width=0.3 * s, height=0.9 * s, fill_color="#334155", fill_opacity=1, stroke_color=BLK,
                     stroke_width=5).move_to(pt(-2.65, 1.05))
    smoke = VGroup(*[Circle(radius=(0.17 + 0.06 * k) * s, fill_color="#CBD5E1", fill_opacity=0.85, stroke_color=BLK,
                            stroke_width=3).move_to(pt(-2.6 + 0.28 * k, 1.75 + 0.25 * k)) for k in range(3)])
    wins = VGroup(*[Square(0.24 * s, fill_color="#FDE047", fill_opacity=1, stroke_color=BLK, stroke_width=3)
                    .move_to(pt(x, 0.2)) for x in (-2.5, -2.0, -1.5)])
    pipe_o = VMobject(stroke_color=BLK, stroke_width=22).set_points_as_corners([pt(-1.15, -0.05), pt(-0.9, -0.05), pt(-0.9, -0.55)])
    pipe = VMobject(stroke_color="#CBD5E1", stroke_width=13).set_points_as_corners([pt(-1.15, -0.05), pt(-0.9, -0.05), pt(-0.9, -0.55)])
    fbody = Ellipse(width=0.75 * s, height=0.34 * s, fill_color="#FBBF24", fill_opacity=1, stroke_color=BLK, stroke_width=4)
    tail = Triangle(fill_color="#FBBF24", fill_opacity=1, stroke_color=BLK, stroke_width=4).scale(0.18 * s).rotate(PI / 2)
    tail.next_to(fbody, LEFT, buff=-0.06 * s)
    ex = VGroup(Line(UL, DR), Line(UR, DL)).set_stroke(BLK, 4).scale(0.06 * s).move_to(fbody.get_right() + LEFT * 0.17 * s)
    fish = VGroup(tail, fbody, ex).rotate(PI).move_to(pt(1.9, -0.6))
    g = VGroup(plate, river, plume, chim, smoke, body, roof, wins, pipe_o, pipe, fish)
    if chips:
        cs = VGroup(chip("TAX ?", 40), chip("SUBSIDY ?", 40)).arrange(DOWN, buff=0.18, aligned_edge=RIGHT)
        cs.scale_to_fit_width(min(cs.width, w * 0.48)).move_to(pt(1.55, 1.15))
        g.add(cs)
    return g


# ---------------------------------------------------------------- variant A: who should pay?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ማን", 120)
        h2 = amb("ይክፈል?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.7)
        head.set_y(top - 0.45 - head.height / 2)
        m = mini_river(5.0).to_edge(RIGHT, buff=0.5)
        m.align_to(UP * (top - 0.35), UP)
        self.add(m, head, band)


# ---------------------------------------------------------------- variant B: tax or subsidy?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("TAX", 120, "#6EE7B7", stroke=12)
        mid = amb("ወይስ", 64, YEL)
        w2 = bold("SUBSIDY?", 104, "#F9A8D4", stroke=12)
        col = VGroup(w1, mid, w2).arrange(DOWN, buff=0.15)
        col.scale_to_fit_width(min(col.width, 6.2)).to_edge(LEFT, buff=0.6)
        col.set_y((top - config.frame_height / 2) / 2 + 0.1)
        m = mini_river(4.4, chips=False).to_edge(RIGHT, buff=0.6)
        m.align_to(UP * (top - 0.4), UP)
        self.add(m, col, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = amb("የትኛው", 110)
        h2 = amb("ነው?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("MARKET FAILURE", 44, NEU, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=1.2)
        tiles.align_to(UP * (top - 0.35), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self)
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h = VGroup(amb("ማን", 110), amb("ይክፈል?", 110, YEL)).arrange(RIGHT, buff=0.3)
        h.scale_to_fit_width(min(h.width, 6.0)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = mini_river(5.2).next_to(h, DOWN, buff=0.45).set_x(-0.3)
        tp = bold("RIVER POLLUTION", 50, NEU, stroke=8)
        tp.scale_to_fit_width(min(tp.width, 5.8)).next_to(m, DOWN, buff=0.4).set_x(-0.3)
        self.add(m, h, tp, band)
