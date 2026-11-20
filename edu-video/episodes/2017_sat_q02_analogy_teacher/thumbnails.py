"""2017 SAT Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ" exam band on top, "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "analogy: physician : hospital"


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


ORANGE, BLUE, PINK = "#FB923C", "#38BDF8", "#F472B6"
SKIN = "#B7794A"


def doc_t(s=1.0):
    """physician: white coat, red cross, stethoscope (black outlines for phone size)."""
    head = Circle(radius=0.34, fill_color=SKIN, fill_opacity=1, stroke_color=BLK, stroke_width=6).move_to(UP * 0.72)
    body = RoundedRectangle(corner_radius=0.34, width=1.05, height=1.05, fill_color="#F8FAFC", fill_opacity=1,
                            stroke_color=BLK, stroke_width=6).move_to(DOWN * 0.22)
    cross = VGroup(Rectangle(width=0.26, height=0.09), Rectangle(width=0.09, height=0.26)).set_fill(C_BAD, 1)
    cross.set_stroke(width=0).move_to(body.get_center() + LEFT * 0.24 + UP * 0.16)
    steth = Arc(radius=0.27, start_angle=PI * 1.1, angle=PI * 0.8, stroke_color="#334155", stroke_width=7)
    steth.move_to(body.get_top() + DOWN * 0.25)
    return VGroup(body, head, cross, steth).scale(s)


def hosp_t(s=1.0):
    body = Rectangle(width=2.5, height=1.6, fill_color="#E2E8F0", fill_opacity=1, stroke_color=BLK, stroke_width=7)
    win = VGroup(*[Square(0.28, fill_color=BLUE, fill_opacity=1, stroke_color=BLK, stroke_width=3) for _ in range(8)])
    win.arrange_in_grid(2, 4, buff=(0.27, 0.18)).move_to(body.get_center() + UP * 0.22)
    door = Rectangle(width=0.5, height=0.55, fill_color="#334155", fill_opacity=1, stroke_color=BLK, stroke_width=4).align_to(body, DOWN)
    sign = Circle(radius=0.34, fill_color=WHITE, fill_opacity=1, stroke_color=BLK, stroke_width=6).move_to(body.get_top() + UP * 0.15)
    cross = VGroup(Rectangle(width=0.42, height=0.13), Rectangle(width=0.13, height=0.42)).set_fill(C_BAD, 1).set_stroke(width=0).move_to(sign)
    return VGroup(body, win, door, sign, cross).scale(s)


def school_t(s=1.0):
    body = Rectangle(width=2.5, height=1.3, fill_color="#FDE68A", fill_opacity=1, stroke_color=BLK, stroke_width=7)
    roof = Polygon(body.get_corner(UL) + LEFT * 0.18, body.get_corner(UR) + RIGHT * 0.18, body.get_top() + UP * 0.6,
                   fill_color="#B45309", fill_opacity=1, stroke_color=BLK, stroke_width=7)
    apex = body.get_top() + UP * 0.6
    pole = Line(apex, apex + UP * 0.6, stroke_color=BLK, stroke_width=6)
    flag = VGroup(*[Rectangle(width=0.45, height=0.1, fill_color=col, fill_opacity=1, stroke_width=0)
                    for col in ("#16A34A", "#FACC15", "#DC2626")]).arrange(DOWN, buff=0)
    flag.next_to(pole.get_end(), RIGHT, buff=0).align_to(pole.get_end(), UP)
    win = VGroup(*[Square(0.26, fill_color=BLUE, fill_opacity=1, stroke_color=BLK, stroke_width=3) for _ in range(4)])
    win.arrange(RIGHT, buff=0.22).move_to(body.get_center() + UP * 0.2)
    door = Rectangle(width=0.48, height=0.5, fill_color="#334155", fill_opacity=1, stroke_color=BLK, stroke_width=4).align_to(body, DOWN)
    return VGroup(pole, flag, roof, body, win, door).scale(s)


def analogy(s=1.0):
    """PHYSICIAN + HOSPITAL  over  ? + SCHOOL (the blank is a big yellow ?)."""
    d = doc_t(0.85)
    h = hosp_t(0.85)
    c1 = bold(":", 110, WHITE, stroke=10)
    row1 = VGroup(d, c1, h).arrange(RIGHT, buff=0.4)
    q = bold("?", 150, YEL, stroke=14)
    sc = school_t(0.85)
    c2 = bold(":", 110, WHITE, stroke=10)
    row2 = VGroup(q, c2, sc)
    row2.arrange(RIGHT, buff=0.4)
    row2.next_to(row1, DOWN, buff=0.45)
    c2.set_x(c1.get_x()); q.set_x(d.get_x()); sc.set_x(h.get_x())
    g = VGroup(row1, row2).scale(s)
    g.q = q
    return g


# ---------------------------------------------------------------- variant A: who fits?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ማን", 140)
        h2 = amb("ይገጥማል?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("PHYSICIAN : HOSPITAL = ? : SCHOOL", 28, WHITE, stroke=7).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        a = analogy(1.0).to_edge(RIGHT, buff=1.1)
        a.set_y((top - config.frame_height / 2) / 2 + 0.35)
        self.add(glow(a.q, YEL, w=30), a, head, sub, band)


# ---------------------------------------------------------------- variant B: student or teacher?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("STUDENT", 100, PINK, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("TEACHER", 100, ORANGE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.0).set_x(0)
        row.set_y(top - 0.45 - row.height / 2)
        a = analogy(0.82).set_x(-2.6).set_y((row.get_bottom()[1] - config.frame_height / 2) / 2)
        q = bold("?", 220, YEL, stroke=14).move_to([2.6, a.get_y() + 0.3, 0])
        self.add(a, q, row, band)


# ---------------------------------------------------------------- variant C: which one is the trap? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ወጥመዱ", 116)
        h2 = amb("የቱ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("PHYSICIAN : HOSPITAL ; ____ : SCHOOL", 23, ORANGE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("ማን", 140)
        h2 = amb("ይገጥማል?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        a = analogy(0.95).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("ANALOGY · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(glow(a.q, YEL, w=30), a, head, topic, band)
