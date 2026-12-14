"""2017 English Q7 (what "there" in ¶4 refers to) YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: 'THERE የት ነው?' with a pointer arrow that loops back to a map pin holding a '?'; the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · እንግሊዝኛ" pill top-left, "Q7" tag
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
QNO, YEAR, TOPIC = 7, "2017", "there"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · እንግሊዝኛ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("እንግሊዝኛ · ENGLISH", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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

C_REF = "#2DD4BF"


def pin(s=1.0, color="#EF4444"):
    """a bold map pin with a white '?' (which place?)."""
    head = Circle(radius=1.0, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=10)
    tip = Polygon(LEFT * 0.78 + DOWN * 0.62, RIGHT * 0.78 + DOWN * 0.62, DOWN * 1.9, fill_color=color, fill_opacity=1,
                  stroke_color=BLK, stroke_width=10)
    cover = Circle(radius=0.93, fill_color=color, fill_opacity=1, stroke_width=0)
    q = bold("?", 150, WHITE, stroke=12).move_to(head).shift(DOWN * 0.04)
    g = VGroup(tip, head, cover, q)
    g.q = q
    return g.scale(s)


def back_arrow(start, end, angle=PI / 2.2, w=16):
    """the reference pointer: a fat yellow arrow that loops BACK from the word."""
    a = CurvedArrow(start, end, angle=angle, color=YEL, stroke_width=w, tip_length=0.45)
    a.set_stroke(BLK, w + 10, background=True)
    return a


# ---------------------------------------------------------------- variant A: THERE የት ነው?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0284C7")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("THERE", 150, YEL, stroke=14)
        h2 = amb("የት ነው?", 104, WHITE)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        head.scale_to_fit_width(min(head.width, 5.6)).to_edge(RIGHT, buff=0.9)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("REFERENCE WORD · ¶4", 34, "#E0F2FE", stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        p = pin(1.05).to_edge(LEFT, buff=1.2)
        p.set_y((top - config.frame_height / 2) / 2 + 0.15)
        arr = back_arrow(h1.get_left() + LEFT * 0.15 + DOWN * 0.1, p[1].get_right() + RIGHT * 0.2, angle=-PI / 3)
        self.add(glow(p[1], YEL, w=26), p, arr, head, sub, band)


# ---------------------------------------------------------------- variant B: Salvation Army or the street?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#4A044E", "#C026D3")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("SALVATION ARMY", 80, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("STREET?", 80, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.35).scale_to_fit_width(11.8).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        w = bold("THERE", 140, YEL, stroke=14)
        q = bold("= ?", 130, WHITE, stroke=14)
        mid = VGroup(w, q).arrange(RIGHT, buff=0.4)
        mid.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 - 0.05).set_x(-1.2)
        self.add(mid, row, band)


# ---------------------------------------------------------------- variant C: THERE = ? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#7C2D12", "#EA580C")
        band = exam_band()
        top = band.get_bottom()[1]
        bottom = -config.frame_height / 2
        h1 = bold("THERE", 120, YEL, stroke=12)
        h2 = bold("= ?", 112, WHITE, stroke=12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(min(head.width, 5.4)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("READING · PASSAGE I · ¶4", 34, "#FFEDD5", stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - bottom - 1.75).to_edge(RIGHT, buff=1.0)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 170, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0284C7")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = bold("THERE", 150, YEL, stroke=14)
        h2 = amb("የት ነው?", 120, WHITE)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.15)
        head.scale_to_fit_width(min(head.width, 5.6)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        p = pin(1.15).next_to(head, DOWN, buff=0.9).set_x(-0.3)
        arr = back_arrow(h1.get_left() + LEFT * 0.1, p[1].get_left() + LEFT * 0.15, angle=PI / 1.6)
        topic = bold("REFERENCE WORD", 50, "#E0F2FE", stroke=9).scale_to_fit_width(5.2).next_to(p, DOWN, buff=0.5).set_x(-0.3)
        self.add(glow(p[1], YEL, w=26), p, arr, topic, head, band)
