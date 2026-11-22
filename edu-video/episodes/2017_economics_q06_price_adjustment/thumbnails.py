"""2017 Economics Q6 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the price line sits below P* with BOTH directions (up / down) as identical white '?' arrows
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band, red "Q6" tag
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
QNO, YEAR, TOPIC = 6, "2017", "price level adjustment"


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


C_D, C_S = C_VX, "#FB923C"
C_P = "#A78BFA"
NEU = "#F1F5F9"


def mini_graph(w=4.6, h=3.6, q=True, lab=True):
    """P–Y axes with AD, SRAS, E, a violet price line BELOW P*, and identical white up/down '?' arrows: answer hidden."""
    ax = Axes(x_range=[0, 170, 170], y_range=[0, 180, 180], x_length=w, y_length=h,
              axis_config=dict(color=WHITE, stroke_width=7, include_ticks=False, tip_length=0.28, tip_width=0.28))
    sras = Line(ax.c2p(25, 35), ax.c2p(150, 160), color=C_S, stroke_width=13)
    ad = Line(ax.c2p(40, 170), ax.c2p(165, 45), color=C_D, stroke_width=13)
    outl = VGroup(*[m.copy().set_stroke(BLK, 22) for m in (sras, ad)])
    pl = DashedLine(ax.c2p(0, 80), ax.c2p(165, 80), color=C_P, stroke_width=11, dash_length=0.22)
    pl_o = pl.copy().set_stroke(BLK, 16)
    lp = bold("P", 50, C_P, stroke=8).next_to(ax.c2p(0, 180), RIGHT, buff=0.15)
    ly = bold("Y", 50, WHITE, stroke=8).next_to(ax.c2p(170, 0), UP, buff=0.15)
    plate = RoundedRectangle(corner_radius=0.25, width=w + 0.9, height=h + 0.8, fill_color=BLK, fill_opacity=0.55,
                             stroke_color=WHITE, stroke_width=5).move_to(ax)
    e = VGroup(Circle(radius=0.36, stroke_width=0, fill_color=NEU, fill_opacity=0.18),
               Dot(radius=0.15, color=NEU).set_stroke(BLK, 4)).move_to(ax.c2p(100, 110))
    dial = Dot(ax.c2p(0, 80), radius=0.17, color=C_P).set_stroke(BLK, 4)
    g = VGroup(plate, ax, outl, sras, ad, pl_o, pl, lp, ly, e, dial)
    if lab:
        g.add(bold("AD", 40, C_D, stroke=8).next_to(ad.get_end(), UP, buff=0.08),
              bold("SRAS", 36, C_S, stroke=8).next_to(sras.get_end(), UP, buff=0.05).shift(LEFT * 0.35),
              bold("P*", 40, NEU, stroke=8).next_to(e, UP, buff=0.12))
    if q:
        base = ax.c2p(0, 80) + RIGHT * 0.42
        up = Arrow(base, base + UP * 0.85, buff=0, color=NEU, stroke_width=14, max_tip_length_to_length_ratio=0.4)
        dn = Arrow(base, base + DOWN * 0.8, buff=0, color=NEU, stroke_width=14, max_tip_length_to_length_ratio=0.4)
        for a in (up, dn):
            g.add(a.copy().set_stroke(BLK, 22), a)
        g.add(bold("?", 64, YEL, stroke=10).next_to(up, RIGHT, buff=0.12),
              bold("?", 64, YEL, stroke=10).next_to(dn, RIGHT, buff=0.12))
    return g


# ---------------------------------------------------------------- variant A: which way does P go?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ዋጋው", 120)
        h2 = amb("ወዴት?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.7)
        head.set_y(top - 0.45 - head.height / 2)
        tag = bold("P ↑ or P ↓ ?", 56, NEU, stroke=9).next_to(head, DOWN, buff=0.3).align_to(head, LEFT)
        m = mini_graph(4.4, 3.6).to_edge(RIGHT, buff=0.6)
        m.set_y((top - config.frame_height / 2) / 2 + 0.3)
        self.add(m, head, tag, band)


# ---------------------------------------------------------------- variant B: surplus or shortage?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("SURPLUS", 96, "#FDA4AF", stroke=12)
        mid = amb("ወይስ", 64, YEL)
        w2 = bold("SHORTAGE?", 96, "#67E8F9", stroke=12)
        col = VGroup(w1, mid, w2).arrange(DOWN, buff=0.15)
        col.scale_to_fit_width(min(col.width, 6.8)).to_edge(LEFT, buff=0.6)
        col.set_y((top - config.frame_height / 2) / 2 + 0.15)
        m = mini_graph(3.8, 3.1, q=True).to_edge(RIGHT, buff=0.7).set_y(col.get_y() + 0.1)
        self.add(m, col, band)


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
        topic = bold("PRICE LEVEL ADJUSTMENT", 34, NEU, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h = VGroup(amb("ዋጋው", 110), amb("ወዴት?", 110, YEL)).arrange(RIGHT, buff=0.3)
        h.scale_to_fit_width(min(h.width, 6.0)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        m = mini_graph(4.8, 3.9).next_to(h, DOWN, buff=0.45).set_x(-0.3)
        tp = bold("SURPLUS or SHORTAGE?", 50, NEU, stroke=8)
        tp.scale_to_fit_width(min(tp.width, 5.8)).next_to(m, DOWN, buff=0.4).set_x(-0.3)
        self.add(m, h, tp, band)
