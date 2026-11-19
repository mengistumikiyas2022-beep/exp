"""2017 History Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · ታሪክ" pill top-left, "Q1" tag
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
QNO, YEAR, TOPIC = 1, "2017", "primary source"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ታሪክ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ታሪክ · HISTORY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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



C_EYE, C_ORAL, C_BOOK = "#4ADE80", "#FB923C", C_VX
SKIN = "#C68642"


def person(color, s=1.0, hair=None):
    head = Circle(radius=0.3, fill_color=SKIN, fill_opacity=1, stroke_color=BLK, stroke_width=6)
    body = RoundedRectangle(corner_radius=0.25, width=0.85, height=0.75, fill_color=color, fill_opacity=1,
                            stroke_color=BLK, stroke_width=6).next_to(head, DOWN, buff=0.04)
    g = VGroup(body, head)
    if hair:
        g.add(Arc(radius=0.3, start_angle=0, angle=PI, color=hair, stroke_width=12).move_to(head.get_top() + DOWN * 0.1))
    return g.scale(s)


def bubble(s=1.0):
    box = RoundedRectangle(corner_radius=0.25, width=1.2, height=0.85, fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=6)
    tail = Polygon([-0.25, -0.4, 0], [0.08, -0.4, 0], [-0.35, -0.75, 0], fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=6)
    star = Star(5, outer_radius=0.3, fill_color=YEL, fill_opacity=1, stroke_color=BLK, stroke_width=4).move_to(box)
    cover = Rectangle(width=0.36, height=0.12, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(box.get_bottom() + UP * 0.02 + LEFT * 0.08)
    return VGroup(tail, box, cover, star).scale(s)


def story_scene(s=1.0):
    """grandparent telling a story to a child: the trap picture (oral tradition), no answer shown."""
    gp = person("#6B7280", 1.6, hair="#E5E7EB")
    kid = person(C_ORAL, 1.15).next_to(gp, RIGHT, buff=1.1).align_to(gp, DOWN)
    b = bubble(1.1).next_to(gp, UR, buff=-0.15).shift(RIGHT * 0.2)
    return VGroup(gp, kid, b).scale(s)


def scroll(s=1.0):
    paper = Rectangle(width=1.3, height=1.7, fill_color="#FAF7EE", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    lines = VGroup(*[Line(LEFT * 0.42, RIGHT * 0.42, color="#64748B", stroke_width=6).shift(UP * (0.45 - 0.3 * i)) for i in range(4)]).move_to(paper)
    return VGroup(paper, lines).scale(s)


def book(color, s=1.0):
    l = Polygon([-0.9, -0.55, 0], [0, -0.7, 0], [0, 0.65, 0], [-0.9, 0.8, 0], fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=6)
    r = l.copy().flip(UP, about_point=ORIGIN)
    return VGroup(l, r).scale(s)


# ---------------------------------------------------------------- variant A: is grandpa's story primary?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ይህ", 100)
        h2 = bold("PRIMARY", 120, YEL, stroke=12)
        h3 = amb("ነው?", 100)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_width(6.3)
        if head.height > top - (-config.frame_height / 2) - 0.7:
            head.scale_to_fit_height(top - (-config.frame_height / 2) - 0.7)
        head.to_edge(LEFT, buff=0.55).set_y((top - config.frame_height / 2) / 2)
        pic = story_scene(1.05).to_edge(RIGHT, buff=0.9)
        pic.set_y((top - config.frame_height / 2) / 2 + 0.45)
        q = bold("?", 170, YEL, stroke=14).next_to(pic, UP, buff=-0.6).shift(RIGHT * 1.6)
        self.add(pic, q, head, band)


# ---------------------------------------------------------------- variant B: primary or secondary?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("PRIMARY", 100, C_EYE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("SECONDARY", 100, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.4).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        icons = VGroup(scroll(1.0), story_scene(0.55), book(C_BOOK, 1.0)).arrange(RIGHT, buff=0.7).scale(1.45)
        icons.set_x(-1.4).to_edge(DOWN, buff=0.5)
        q = bold("?", 200, YEL, stroke=14).to_edge(RIGHT, buff=1.0).to_edge(DOWN, buff=0.3).shift(UP * 0.6)
        self.add(icons, q, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = bold("PRIMARY", 100, YEL, stroke=12)
        h3 = amb("ነው?", 100)
        head = VGroup(h1, h2, h3).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        head.scale_to_fit_width(6.3)
        if head.height > top - (-config.frame_height / 2) - 0.7:
            head.scale_to_fit_height(top - (-config.frame_height / 2) - 0.7)
        head.to_edge(LEFT, buff=0.55).set_y((top - config.frame_height / 2) / 2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ይህ", 120)
        h2 = bold("PRIMARY", 130, YEL, stroke=12)
        h3 = amb("ነው?", 120)
        head = VGroup(h1, h2, h3).arrange(DOWN, buff=0.05)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        pic = story_scene(1.0).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=14).next_to(pic, UP, buff=-0.9).shift(RIGHT * 2.6)
        topic = bold("PRIMARY vs SECONDARY SOURCE", 44, C_EYE, stroke=8).scale_to_fit_width(6.0).next_to(pic, DOWN, buff=0.45).set_x(-0.3)
        self.add(pic, q, head, topic, band)
