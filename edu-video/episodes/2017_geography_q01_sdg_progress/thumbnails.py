"""Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2018 ማትሪክ · ፊዚክስ" pill top-left, "Q1" tag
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
QNO, YEAR, TOPIC = 2, "2018", "distance vs displacement"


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


def exam_card(width=6.2):
    """white exam-paper snippet with the exact option C text; 'uniform' circled in red."""
    head = Text("C", font=LAT, font_size=44, color="#5B21B6", weight=HEAVY)
    l1 = Text("Its acceleration stays", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2a = Text("uniform", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2b = Text("throughout its motion", font=LAT, font_size=34, color="#111", weight=BOLD)
    l2 = VGroup(l2a, l2b).arrange(RIGHT, buff=0.18, aligned_edge=DOWN)
    body = VGroup(l1, l2).arrange(DOWN, aligned_edge=LEFT, buff=0.14)
    row = VGroup(head, body).arrange(RIGHT, buff=0.35)
    paper = RoundedRectangle(corner_radius=0.12, width=row.width + 0.7, height=row.height + 0.6,
                             fill_color="#FAFAF5", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    row.move_to(paper)
    ring = Ellipse(width=l2a.width + 0.55, height=l2a.height + 0.5, color=C_BAD, stroke_width=9).move_to(l2a)
    ring.rotate(-6 * DEGREES)
    card = VGroup(paper, row, ring)
    return card.scale_to_fit_width(width), ring


def arrow_to(start, end, color=C_BAD):
    a = CurvedArrow(start, end, angle=-0.6, color=color, stroke_width=14, tip_length=0.42)
    return VGroup(a.copy().set_stroke(BLK, 24), a)


def car(color=C_VX, s=1.0):
    body = RoundedRectangle(corner_radius=0.12, width=1.3, height=0.4, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    cab = RoundedRectangle(corner_radius=0.12, width=0.7, height=0.32, fill_color=color, fill_opacity=1,
                           stroke_color=BLK, stroke_width=5).next_to(body, UP, buff=-0.05).shift(LEFT * 0.1)
    win = RoundedRectangle(corner_radius=0.06, width=0.5, height=0.17, fill_color="#0B1020", fill_opacity=0.9,
                           stroke_width=0).move_to(cab).shift(DOWN * 0.02)
    wh = VGroup(*[Circle(radius=0.15, fill_color="#111", fill_opacity=1, stroke_color=WHITE, stroke_width=3)
                  .move_to(body.get_bottom() + RIGHT * d) for d in (-0.4, 0.4)])
    return VGroup(cab, body, win, wh).scale(s)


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


C_A, C_B, C_DISP = C_VX, "#F472B6", "#4ADE80"


def school(s=1.0):
    body = Rectangle(width=1.0, height=0.62, fill_color="#E5E7EB", fill_opacity=1, stroke_color=BLK, stroke_width=4)
    roof = Triangle(fill_color="#B91C1C", fill_opacity=1, stroke_color=BLK, stroke_width=4).stretch_to_fit_width(1.15).stretch_to_fit_height(0.35)
    roof.next_to(body, UP, buff=0)
    pole = Line(roof.get_top(), roof.get_top() + UP * 0.45, color=WHITE, stroke_width=4)
    flag = VGroup(*[Rectangle(width=0.28, height=0.07, fill_color=col, fill_opacity=1, stroke_width=0)
                    for col in ("#16A34A", "#FACC15", "#DC2626")]).arrange(DOWN, buff=0).next_to(pole.get_end(), RIGHT, buff=0, aligned_edge=UP)
    return VGroup(body, roof, pole, flag).scale(s)


def house(s=1.0):
    body = Square(0.62, fill_color="#FDE68A", fill_opacity=1, stroke_color=BLK, stroke_width=4)
    roof = Triangle(fill_color="#92400E", fill_opacity=1, stroke_color=BLK, stroke_width=4).stretch_to_fit_width(0.85).stretch_to_fit_height(0.38)
    return VGroup(body, roof.next_to(body, UP, buff=0)).scale(s)


def dot(letter, color, s=1.0):
    d = Circle(radius=0.3, fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    return VGroup(d, Text(letter, font=LAT, font_size=30, color=BLK, weight=HEAVY).move_to(d)).scale(s)


def mini_map(R=2.6, s=1.0, arrow=False):
    cen = ORIGIN
    S, H = cen + LEFT * R, cen + RIGHT * R
    hill = VMobject(fill_color="#3F6212", fill_opacity=1, stroke_color=BLK, stroke_width=4)
    w, hh = R * 0.55, R * 0.45
    hill.set_points_smoothly([LEFT * w, LEFT * w * 0.5 + UP * hh * 0.75, UP * hh, RIGHT * w * 0.5 + UP * hh * 0.75, RIGHT * w]).add_line_to(LEFT * w)
    road = Arc(radius=R, start_angle=PI, angle=-PI, color=C_B, stroke_width=16)
    road_o = road.copy().set_stroke(BLK, 26)
    line = Line(S, H, color=C_A, stroke_width=14)
    line_o = line.copy().set_stroke(BLK, 24)
    sc, ho = school(0.95).next_to(S, DOWN, buff=0.08), house(0.95).next_to(H, DOWN, buff=0.08)
    a = dot("A", C_A).move_to(cen + DOWN * 0.0 + RIGHT * R * 0.62)
    b = dot("B", C_B).move_to(R * np.array([np.cos(PI * 0.3), np.sin(PI * 0.3), 0]))
    g = VGroup(road_o, road, hill, line_o, line, sc, ho, a, b)
    if arrow:
        g.add(Arrow(S, H, buff=0, color=C_DISP, stroke_width=12).shift(DOWN * 0.0).set_z_index(3))
    return g.scale(s)


# ---------------------------------------------------------------- variant A: who walked farther?
class ThumbTrap(Scene):
    def construct(self):
        background(self)
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ማን ብዙ", 108)
        h2 = amb("ሄደ?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.02).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.35 - head.height / 2)
        sub = bold("DISTANCE vs DISPLACEMENT", 32, C_DISP, stroke=7).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        m = mini_map(2.5, 1.0).to_edge(RIGHT, buff=0.55)
        m.set_y((top - config.frame_height / 2) / 2 - 0.1)
        q = bold("?", 170, YEL, stroke=14).move_to(m.get_center() + UP * 0.2)
        self.add(m, q, head, sub, band)


# ---------------------------------------------------------------- variant B: distance or displacement?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("DISTANCE", 92, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("DISPLACEMENT", 92, C_DISP, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.6).set_x(0)
        row.set_y(top - 0.4 - row.height / 2)
        m = mini_map(2.2, 0.95).set_x(-1.2).to_edge(DOWN, buff=0.45)
        q = bold("?", 200, YEL, stroke=14).to_edge(RIGHT, buff=1.0).to_edge(DOWN, buff=0.3)
        lab = VGroup(bold("400 m", 50, C_A, stroke=8), bold("628 m", 50, C_B, stroke=8)).arrange(DOWN, buff=0.15)
        lab.next_to(m, RIGHT, buff=0.5)
        self.add(m, lab, q, row, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("እውነት ነው?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("DISTANCE vs DISPLACEMENT", 36, C_DISP, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("ማን ብዙ", 120)
        h2 = amb("ሄደ?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        m = mini_map(2.5, 1.0).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=14).move_to(m.get_center() + UP * 0.25)
        topic = bold("DISTANCE vs DISPLACEMENT", 44, C_DISP, stroke=8).scale_to_fit_width(6.2).next_to(m, DOWN, buff=0.35).set_x(-0.3)
        self.add(m, q, head, topic, band)
