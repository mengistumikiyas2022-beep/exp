"""2017 Economics Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "government spending"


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


def mini_adas(w=4.6, h=3.6, q=True):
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
    if q:
        g.add(bold("?", 120, YEL, stroke=12).move_to(ax.c2p(5.9, 2.3)))
    return g


C_G = "#2DD4BF"


def gov_icon(s=1.0):
    """government building with a G on the roof (teal, black outlines for phone size)."""
    base = Rectangle(width=1.8, height=0.22, fill_color=C_G, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    cols = VGroup(*[Rectangle(width=0.2, height=0.85, fill_color="#CCFBF1", fill_opacity=1, stroke_color=BLK, stroke_width=4)
                    for _ in range(4)]).arrange(RIGHT, buff=0.2).next_to(base, UP, buff=0)
    lintel = Rectangle(width=1.8, height=0.18, fill_color=C_G, fill_opacity=1, stroke_color=BLK, stroke_width=5).next_to(cols, UP, buff=0)
    roof = Polygon([-1.0, 0, 0], [1.0, 0, 0], [0, 0.6, 0], fill_color=C_G, fill_opacity=1, stroke_color=BLK,
                   stroke_width=5).next_to(lintel, UP, buff=0)
    g = bold("G", 34, WHITE, stroke=6).move_to(roof.get_center() + DOWN * 0.07)
    return VGroup(base, cols, lintel, roof, g).scale(s)


def price_q(size=96):
    """'ዋጋ ↑ ወይስ ↓?' — the trap as a question (Amharic words + Latin arrows)."""
    return VGroup(amb("ዋጋ", size), bold("↑", size, C_GOOD), amb("ወይስ", size * 0.8, YEL), bold("↓?", size, "#FF5A5A")
                  ).arrange(RIGHT, buff=0.22)


# ---------------------------------------------------------------- variant A: the government spends — price up or down?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("መንግስት ሲያወጣ", 84)
        h2 = price_q(96)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        head.scale_to_fit_width(min(head.width, 7.2)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        gv = gov_icon(1.15).next_to(head, DOWN, buff=0.4).align_to(head, LEFT).shift(RIGHT * 0.3)
        sub = VGroup(bold("GOVERNMENT", 34, C_G, stroke=8), bold("SPENDING", 34, C_G, stroke=8)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        sub.next_to(gv, RIGHT, buff=0.35).align_to(gv, DOWN)
        m = mini_adas(4.2, 3.4).to_edge(RIGHT, buff=0.6)
        m.set_y((top - config.frame_height / 2) / 2 + 0.25)
        self.add(m, gv, sub, head, band)


# ---------------------------------------------------------------- variant B: right or left?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ቀኝ", 120, C_D, stroke=12)
        vs = amb("ወይስ", 70, YEL)
        right = amb("ግራ?", 120, "#FF8A3D", stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.5)
        row.scale_to_fit_width(min(row.width, 9.5)).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        m = mini_adas(3.8, 2.8, q=False).to_edge(LEFT, buff=0.9).to_edge(DOWN, buff=0.35)
        ad_mid = m[3].get_center()
        arrs = VGroup(Arrow(ad_mid, ad_mid + RIGHT * 1.3, buff=0, color=WHITE, stroke_width=12),
                      Arrow(ad_mid, ad_mid + LEFT * 1.3, buff=0, color=WHITE, stroke_width=12)).set_z_index(5)
        gv = gov_icon(1.1).next_to(m, RIGHT, buff=0.8).shift(UP * 0.2)
        q = bold("?", 200, YEL, stroke=14).next_to(gv, RIGHT, buff=0.5).shift(UP * 0.1)
        self.add(m, arrs, gv, q, row, band)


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
        topic = bold("GOVERNMENT SPENDING", 38, C_G, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("መንግስት ሲያወጣ", 100)
        h2 = price_q(110)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.15).scale_to_fit_width(6.2).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        m = mini_adas(4.4, 3.0).next_to(head, DOWN, buff=0.4).set_x(-0.3)
        gv = gov_icon(0.75)
        tp = VGroup(bold("GOVERNMENT", 44, C_G, stroke=8), bold("SPENDING", 44, C_G, stroke=8)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        row = VGroup(gv, tp).arrange(RIGHT, buff=0.3)
        row.scale_to_fit_width(min(row.width, 5.6)).next_to(m, DOWN, buff=0.3).set_x(-0.3)
        self.add(m, row, head, band)
