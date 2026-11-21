"""2017 SAT Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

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
QNO, YEAR, TOPIC = 3, "2017", "analogy: nest : bird"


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


ORANGE, BLUE, PURPLE = "#FB923C", "#38BDF8", "#C084FC"
FUR, MANE = "#F59E0B", "#B45309"


def bird_t(s=1.0):
    """blue bird (black outlines for phone size)."""
    tail = Polygon([-0.3, 0.05, 0], [-0.72, 0.25, 0], [-0.66, -0.12, 0], fill_color="#2563EB", fill_opacity=1,
                   stroke_color=BLK, stroke_width=6)
    body = Ellipse(width=0.85, height=0.6, fill_color="#60A5FA", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    wing = Ellipse(width=0.45, height=0.24, fill_color="#2563EB", fill_opacity=1, stroke_color=BLK, stroke_width=4)
    wing.rotate(-0.35).move_to(LEFT * 0.05)
    head = Circle(radius=0.22, fill_color="#60A5FA", fill_opacity=1, stroke_color=BLK, stroke_width=6).move_to([0.35, 0.28, 0])
    beak = Polygon([0.53, 0.34, 0], [0.75, 0.27, 0], [0.53, 0.2, 0], fill_color=FUR, fill_opacity=1, stroke_color=BLK,
                   stroke_width=4)
    eye = Dot([0.42, 0.34, 0], radius=0.045, color=BLK)
    return VGroup(tail, body, wing, head, beak, eye).scale(s)


def nest_t(s=1.0):
    pts = [[0.75 * np.cos(a), 0.36 * np.sin(a), 0] for a in np.linspace(PI, TAU, 24)]
    bowl = Polygon(*pts, fill_color="#92400E", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    rim = Ellipse(width=1.55, height=0.28, fill_color="#D97706", fill_opacity=1, stroke_color=BLK, stroke_width=6)
    twigs = VGroup(*[Line(LEFT * 0.22, RIGHT * 0.22).rotate(a).move_to([x, y, 0]) for x, y, a in
                     ((-0.4, -0.12, 0.3), (0.0, -0.2, -0.2), (0.38, -0.1, 0.35), (-0.15, -0.05, -0.4))]).set_stroke("#FBBF24", 5)
    eggs = VGroup(*[Ellipse(width=0.24, height=0.3, fill_color="#E0F2FE", fill_opacity=1, stroke_color=BLK, stroke_width=4)
                    .move_to([dx, 0.12, 0]) for dx in (-0.16, 0.14)])
    return VGroup(eggs, rim, bowl, twigs).scale(s)


def lion_t(s=1.0):
    petals = VGroup(*[Circle(radius=0.2, fill_color=MANE, fill_opacity=1, stroke_color=BLK, stroke_width=5)
                      .move_to(0.42 * np.array([np.cos(a), np.sin(a), 0])) for a in np.linspace(0, TAU, 12, endpoint=False)])
    core = Circle(radius=0.45, fill_color=MANE, fill_opacity=1, stroke_width=0)
    ears = VGroup(*[Circle(radius=0.1, fill_color=FUR, fill_opacity=1, stroke_color=BLK, stroke_width=4)
                    .move_to([dx, 0.28, 0]) for dx in (-0.22, 0.22)])
    face = Circle(radius=0.33, fill_color=FUR, fill_opacity=1, stroke_color=BLK, stroke_width=5)
    muzzle = Ellipse(width=0.32, height=0.2, fill_color="#FDE68A", fill_opacity=1, stroke_width=0).move_to(DOWN * 0.12)
    nose = Polygon([-0.06, -0.03, 0], [0.06, -0.03, 0], [0, -0.09, 0], fill_color="#7C2D12", fill_opacity=1, stroke_width=0)
    eyes = VGroup(*[Dot([dx, 0.08, 0], radius=0.045, color=BLK) for dx in (-0.12, 0.12)])
    return VGroup(petals, core, ears, face, muzzle, nose, eyes).scale(s)


def analogy(s=1.0):
    """NEST + BIRD  over  ? + LION (the blank is a big yellow ?)."""
    n = nest_t(1.0)
    b = bird_t(1.05)
    c1 = bold(":", 110, WHITE, stroke=10)
    row1 = VGroup(n, c1, b).arrange(RIGHT, buff=0.4)
    q = bold("?", 150, YEL, stroke=14)
    li = lion_t(1.15)
    c2 = bold(":", 110, WHITE, stroke=10)
    row2 = VGroup(q, c2, li).arrange(RIGHT, buff=0.4)
    row2.next_to(row1, DOWN, buff=0.45)
    c2.set_x(c1.get_x()); q.set_x(n.get_x()); li.set_x(b.get_x())
    g = VGroup(row1, row2).scale(s)
    g.q = q
    return g


# ---------------------------------------------------------------- variant A: the lion's home?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የአንበሳ", 120)
        h2 = amb("ቤት?", 140, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("NEST : BIRD = ? : LION", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        a = analogy(1.45).to_edge(RIGHT, buff=0.9)
        a.set_y((top - config.frame_height / 2) / 2 + 0.35)
        self.add(glow(a.q, YEL, w=30), a, head, sub, band)


# ---------------------------------------------------------------- variant B: cave or den?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("CAVE", 120, PURPLE, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("DEN", 120, BLUE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.5).set_x(-1.2)
        row.set_y(top - 0.5 - row.height / 2)
        li = lion_t(2.5).move_to([-2.6, (row.get_bottom()[1] - config.frame_height / 2) / 2 - 0.1, 0])
        q = bold("?", 220, YEL, stroke=14).next_to(li, RIGHT, buff=0.7)
        self.add(glow(q, YEL, w=30), li, q, row, band)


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
        topic = bold("NEST : BIRD ; ____ : LION", 30, ORANGE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("የአንበሳ", 120)
        h2 = amb("ቤት?", 140, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        a = analogy(1.35).next_to(head, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("ANALOGY · SAT", 54, WHITE, stroke=8).next_to(a, DOWN, buff=0.45).set_x(-0.3)
        self.add(glow(a.q, YEL, w=30), a, head, topic, band)
