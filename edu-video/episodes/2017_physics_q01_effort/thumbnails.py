"""2017 Physics Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ፊዚክስ" pill top-left, "Q1" tag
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
QNO, YEAR, TOPIC = 1, "2017", "effort, load, friction, normal"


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


C_EFF, C_LOAD = "#38BDF8", "#FB923C"
SKIN = "#C68642"


def mini_lever(s=1.0, mark="?"):
    """lever + fist pushing down + a rock; the force arrow carries a big question mark (never the answer)."""
    th = 0.2
    P = ORIGIN
    rot = lambda v: rotate_vector(v, -th)
    la, ea = 0.9, 3.6
    beam = Rectangle(width=la + ea + 0.4, height=0.22, fill_color="#B45309", fill_opacity=1, stroke_color=BLK, stroke_width=5)
    beam.move_to(P + rot(RIGHT * (ea - la) / 2)).rotate(-th)
    ful = Polygon(P + DOWN * 0.1, P + DOWN * 1.35 + LEFT * 0.6, P + DOWN * 1.35 + RIGHT * 0.6, fill_color="#94A3B8",
                  fill_opacity=1, stroke_color=BLK, stroke_width=5)
    ground = Line(P + DOWN * 1.35 + LEFT * 1.8, P + DOWN * 1.35 + RIGHT * 4.2, color=BLK, stroke_width=8)
    r = 0.62
    pts = [r * np.array([np.cos(a) * (1 + 0.12 * np.sin(3 * a)), 0.82 * np.sin(a), 0]) for a in np.linspace(0, TAU, 12, endpoint=False)]
    rk = VMobject(fill_color="#78716C", fill_opacity=1, stroke_color=BLK, stroke_width=5).set_points_smoothly(pts + [pts[0]])
    rk.move_to(P + rot(LEFT * (la - 0.15) + UP * 0.11) + UP * (rk.height / 2))
    end = P + rot(RIGHT * (ea - 0.2) + UP * 0.11)
    sleeve = Rectangle(width=0.5, height=1.1, fill_color="#475569", fill_opacity=1, stroke_color=BLK, stroke_width=4)
    fist = RoundedRectangle(corner_radius=0.15, width=0.72, height=0.55, fill_color=SKIN, fill_opacity=1, stroke_color=BLK, stroke_width=4)
    hd = VGroup(sleeve, fist.next_to(sleeve, DOWN, buff=0))
    hd.move_to(end + UP * hd.height / 2)
    arr = Arrow(end + RIGHT * 0.75 + UP * 1.9, end + RIGHT * 0.75 + UP * 0.3, buff=0, color=WHITE, stroke_width=16,
                max_tip_length_to_length_ratio=0.3)
    arr_o = arr.copy().set_stroke(BLK, 26).set_fill(BLK)
    g = VGroup(ground, ful, beam, rk, hd, arr_o, arr)
    q = bold(mark, 120, YEL, stroke=12).next_to(arr, RIGHT, buff=0.1)
    g.add(q)
    return g.scale(s)


# ---------------------------------------------------------------- variant A: what is this force called?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ይህ ሃይል", 104)
        h2 = amb("ማን ይባላል?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("SIMPLE MACHINES", 36, C_EFF, stroke=5).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = mini_lever(0.95).to_edge(RIGHT, buff=0.5)
        m.set_y((top - config.frame_height / 2) / 2 + 0.1)
        self.add(m, head, sub, band)


# ---------------------------------------------------------------- variant B: effort or load?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("EFFORT", 104, WHITE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("LOAD?", 104, C_LOAD, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.45).scale_to_fit_width(11.6).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        m = mini_lever(0.95).set_x(-1.3).to_edge(DOWN, buff=0.4)
        self.add(m, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ይህ ሃይል", 104)
        h2 = amb("የትኛው ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("INPUT WORK", 44, C_EFF, stroke=5).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("ይህ ሃይል", 116)
        h2 = amb("ማን ይባላል?", 100, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        fit_w = lambda m, w: m.scale_to_fit_width(w) if m.width > w else m
        fit_w(head, 6.3)
        m = mini_lever(1.0)
        fit_w(m, 6.0).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = bold("EFFORT · LOAD · FRICTION · NORMAL", 40, C_EFF, stroke=5).scale_to_fit_width(6.2).next_to(m, DOWN, buff=0.45).set_x(-0.3)
        self.add(m, head, topic, band)
