"""2017 Physics Q6 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ፊዚክስ" pill top-left, "Q6" tag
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
QNO, YEAR, TOPIC = 6, "2017", "magnetic field / straight wire"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ፊዚክስ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ፊዚክስ · PHYSICS", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


C_I, C_B = "#FB923C", "#22D3EE"
WIRE = "#E2E8F0"


def ring_arrow(center, a, b, th0, th1, color, width, tip=0.3):
    f = lambda t: center + np.array([a * np.cos(t), b * np.sin(t), 0])
    curve = ParametricFunction(f, t_range=[th0, th1], color=color, stroke_width=width)
    d = np.array([-a * np.sin(th1), b * np.cos(th1), 0])
    t = Triangle(fill_color=color, fill_opacity=1, stroke_width=0).scale(tip)
    t.rotate(angle_of_vector(d) - PI / 2).move_to(f(th1))
    return VGroup(curve, t)


def mini_wire(s=1.0):
    """a vertical wire through a card, current arrow I (orange); next to it two equal white candidates:
    a dashed arrow straight up and a dashed ring round the wire, each with a '?'. Never shows the answer."""
    card = Polygon([-3.0, -0.9, 0], [3.0, -0.9, 0], [2.4, 0.9, 0], [-2.4, 0.9, 0], fill_color="#1E293B",
                   fill_opacity=1, stroke_color=BLK, stroke_width=10)
    lo = Line([0, -2.4, 0], [0, 0, 0], stroke_color=WIRE, stroke_width=22)
    lo_o = lo.copy().set_stroke(BLK, 34)
    hi = Line([0, 0, 0], [0, 2.6, 0], stroke_color=WIRE, stroke_width=22)
    hi_o = hi.copy().set_stroke(BLK, 34)
    ia = Arrow([0.5, -2.35, 0], [0.5, -1.05, 0], buff=0, color=C_I, stroke_width=18, max_tip_length_to_length_ratio=0.25)
    ia_o = ia.copy().set_stroke(BLK, 28).set_fill(BLK)
    il = bold("I", 70, C_I, stroke=8).next_to(ia, RIGHT, buff=0.1)
    up = DashedVMobject(Arrow([-1.3, 0.4, 0], [-1.3, 2.7, 0], buff=0, color=WHITE, stroke_width=16,
                              max_tip_length_to_length_ratio=0.2), num_dashes=7)
    rnd = ring_arrow(np.array([0, 1.5, 0]), 1.0, 0.36, -PI * 0.15, PI * 1.6, WHITE, 12, 0.22)
    rnd = VGroup(DashedVMobject(rnd[0], num_dashes=14), rnd[1])
    q1 = bold("?", 100, YEL, stroke=12).next_to(up, LEFT, buff=0.15)
    q2 = bold("?", 100, YEL, stroke=12).next_to(rnd, RIGHT, buff=0.2)
    return VGroup(lo_o, lo, card, hi_o, hi, ia_o, ia, il, up, rnd, q1, q2).scale(s)


# ---------------------------------------------------------------- variant A: where does the field go?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ፊልዱ", 130)
        h2 = amb("ወዴት ነው?", 100, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 5.6:
            head.scale_to_fit_width(5.6).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("WIRE · CURRENT", 52, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = mini_wire()
        m.scale_to_fit_height(top + config.frame_height / 2 - 0.5)
        m.move_to([(max(head.get_right()[0], sub.get_right()[0]) + 6.6) / 2 - 0.2,
                   (top - config.frame_height / 2) / 2, 0])
        self.add(m, head, sub, band)


# ---------------------------------------------------------------- variant B: up or around?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        a = Arrow(DOWN * 0.9, UP * 0.9, buff=0, color=WHITE, stroke_width=30, max_tip_length_to_length_ratio=0.4)
        ao = a.copy().set_stroke(BLK, 44).set_fill(BLK)
        b = ring_arrow(ORIGIN, 0.85, 0.85, -PI * 0.3, PI * 1.45, WHITE, 26, 0.3)
        bo = VGroup(b[0].copy().set_stroke(BLK, 40), b[1].copy().set_stroke(BLK, 10))
        vs = amb("ወይስ", 80, YEL)
        row = VGroup(VGroup(ao, a), vs, VGroup(bo, b)).arrange(RIGHT, buff=0.5).to_edge(LEFT, buff=0.7)
        row.set_y(top - 0.6 - row.height / 2)
        sub = amb("ማግኔቲክ ፊልድ", 64, WHITE, stroke=8).next_to(row, DOWN, buff=0.5, aligned_edge=LEFT)
        m = mini_wire()
        m.scale_to_fit_height(top + config.frame_height / 2 - 0.5)
        m.move_to([4.3, (top - config.frame_height / 2) / 2, 0])
        if m.get_right()[0] > 6.7:
            m.shift(LEFT * (m.get_right()[0] - 6.7))
        self.add(m, row, sub, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("MAGNETIC FIELD · WIRE", 40, C_B, stroke=5)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#0C2A5B", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ፊልዱ", 130)
        h2 = amb("ወዴት ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        fit_w(head, 6.3)
        m = mini_wire()
        fit_w(m, 5.6)
        m.next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = bold("WIRE · CURRENT", 56, WHITE, stroke=8).next_to(m, DOWN, buff=0.45).set_x(-0.3)
        self.add(m, head, topic, band)
