"""2017 SAT Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, "Q1" tag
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
QNO, YEAR, TOPIC = 1, "2017", "analogy: key : lock"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · SAT", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("SAT · SCHOLASTIC APTITUDE", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


ORANGE, BLUE, GREEN = "#FB923C", "#38BDF8", "#4ADE80"


def key_t(s=1.0):
    bow = Annulus(inner_radius=0.14, outer_radius=0.36, fill_color=ORANGE, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    shaft = Rectangle(width=1.25, height=0.17, fill_color=ORANGE, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    shaft.next_to(bow, RIGHT, buff=-0.05)
    teeth = VGroup(*[Rectangle(width=0.12, height=h, fill_color=ORANGE, fill_opacity=1, stroke_color=BLK, stroke_width=4)
                     for h in (0.26, 0.18, 0.28)]).arrange(RIGHT, buff=0.08)
    teeth.next_to(shaft, DOWN, buff=-0.03).align_to(shaft, RIGHT).shift(LEFT * 0.06)
    return VGroup(teeth, shaft, bow).scale(s)


def lock_t(s=1.0):
    body = RoundedRectangle(corner_radius=0.16, width=1.3, height=1.05, fill_color="#1E3A5F", fill_opacity=1,
                            stroke_color=BLK, stroke_width=6)
    top = body.get_top()
    arc = VGroup(Line(top + LEFT * 0.4, top + LEFT * 0.4 + UP * 0.3), Line(top + RIGHT * 0.4, top + RIGHT * 0.4 + UP * 0.3),
                 Arc(radius=0.4, start_angle=PI, angle=-PI, arc_center=top + UP * 0.3))
    arc_o = arc.copy().set_stroke(BLK, 22)
    arc.set_stroke("#CBD5E1", 13)
    hole = VGroup(Circle(radius=0.11, fill_color=BLK, fill_opacity=1, stroke_width=0),
                  Polygon([-0.06, 0, 0], [0.06, 0, 0], [0, -0.24, 0], fill_color=BLK, fill_opacity=1, stroke_width=0)).move_to(body)
    return VGroup(arc_o, arc, body, hole).scale(s)


def pc_t(s=1.0):
    frame = RoundedRectangle(corner_radius=0.12, width=2.6, height=1.7, fill_color="#111C33", fill_opacity=1,
                             stroke_color=BLK, stroke_width=7)
    rim = frame.copy().set_fill(opacity=0).set_stroke(BLUE, 4).scale(0.94)
    neck = Rectangle(width=0.32, height=0.28, fill_color="#94A3B8", fill_opacity=1, stroke_color=BLK, stroke_width=4).next_to(frame, DOWN, buff=-0.02)
    foot = RoundedRectangle(corner_radius=0.05, width=1.1, height=0.14, fill_color="#94A3B8", fill_opacity=1,
                            stroke_color=BLK, stroke_width=4).next_to(neck, DOWN, buff=-0.02)
    field = RoundedRectangle(corner_radius=0.06, width=1.6, height=0.32, fill_color="#E2E8F0", fill_opacity=1,
                             stroke_width=0).move_to(frame.get_center() + DOWN * 0.15)
    avatar = Circle(radius=0.22, fill_color="#475569", fill_opacity=1, stroke_width=0).move_to(frame.get_center() + UP * 0.4)
    return VGroup(neck, foot, frame, rim, avatar, field).scale(s)


def analogy(s=1.0, gap=3.2):
    """KEY : LOCK  over  ? : COMPUTER  (the blank is a big yellow ?)."""
    k = key_t(1.0)
    lk = lock_t(1.0)
    c1 = bold(":", 110, WHITE, stroke=10)
    row1 = VGroup(k, c1, lk).arrange(RIGHT, buff=0.45)
    q = bold("?", 150, YEL, stroke=14)
    pc = pc_t(0.9)
    c2 = bold(":", 110, WHITE, stroke=10)
    row2 = VGroup(q, c2, pc).arrange(RIGHT, buff=0.45)
    c2.set_x(c1.get_x()); q.set_x(k.get_x()); pc.next_to(c2, RIGHT, buff=0.35)
    row2.next_to(row1, DOWN, buff=0.55)
    return VGroup(row1, row2).scale(s)


# ---------------------------------------------------------------- variant A: looks easy?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ቀላል", 130)
        h2 = amb("ይመስላል?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("KEY : LOCK  =  ? : COMPUTER", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        a = analogy(0.95).to_edge(RIGHT, buff=0.8)
        a.set_y((top - config.frame_height / 2) / 2 + 0.25)
        self.add(glow(a[1][0], YEL, w=30), a, head, sub, band)


# ---------------------------------------------------------------- variant B: monitor or password?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("MONITOR", 96, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("PASSWORD", 96, ORANGE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.4).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        a = analogy(0.78).set_x(-2.0).to_edge(DOWN, buff=0.35)
        q = bold("?", 200, YEL, stroke=14).to_edge(RIGHT, buff=1.8).to_edge(DOWN, buff=0.6)
        self.add(a, q, row, band)


# ---------------------------------------------------------------- variant C: which one fits? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ይገጥማል?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("KEY : LOCK  ;  ____ : COMPUTER", 30, ORANGE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ቀላል", 130)
        h2 = amb("ይመስላል?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        a = analogy(1.0).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = bold("ANALOGY · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(glow(a[1][0], YEL, w=30), a, head, topic, band)
