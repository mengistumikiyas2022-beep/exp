"""2017 English Q2 (the writer's tone) YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a tone dial whose needle is a question mark between − and +; the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · እንግሊዝኛ" pill top-left, "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "the writer's tone"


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



C_NEG, C_NEU, C_APP, C_PRA = "#F43F5E", "#64748B", "#A7F3D0", "#4ADE80"
ZONES = [(-1.0, -0.3, C_NEG), (-0.3, 0.25, C_NEU), (0.25, 0.65, C_APP), (0.65, 1.0, C_PRA)]


def ang(s):
    return PI / 2 - s * PI / 2


def dial(R=2.2, labels=True):
    """the tone meter, needle straight up with a big '?' — which side? (answer not shown)"""
    arcs = VGroup(*[AnnularSector(inner_radius=R * 0.7, outer_radius=R, angle=(b - a) * PI / 2, start_angle=ang(b),
                                  fill_color=col, fill_opacity=1, stroke_color=BLK, stroke_width=6) for a, b, col in ZONES])
    base = Line(LEFT * (R + 0.1), RIGHT * (R + 0.1), color=BLK, stroke_width=10)
    u = np.array([0.0, 1.0, 0.0])
    p = np.array([1.0, 0.0, 0.0])
    needle = Polygon(p * 0.14, u * R * 0.82, -p * 0.14, -u * 0.25, fill_color=WHITE, fill_opacity=1,
                     stroke_color=BLK, stroke_width=6)
    hub = Dot(radius=0.2, color=BLK)
    g = VGroup(arcs, base, needle, hub)
    if labels:
        minus = bold("−", 110, C_NEG, stroke=12).next_to(LEFT * R, DOWN, buff=0.1)
        plus = bold("+", 110, C_PRA, stroke=12).next_to(RIGHT * R, DOWN, buff=0.1)
        g.add(minus, plus)
    return g


def quote(text, color, width):
    t = Text(text, font=LAT, font_size=40, color="#111", weight=BOLD)
    box = RoundedRectangle(corner_radius=0.12, width=t.width + 0.6, height=t.height + 0.45, fill_color="#FAFAF5",
                           fill_opacity=1, stroke_color=color, stroke_width=10)
    return VGroup(box, t.move_to(box)).scale_to_fit_width(width)


# ---------------------------------------------------------------- variant A: admires or criticises?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#4C0519", "#E11D48")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ያደንቃል", 112, C_PRA)
        h2 = amb("ወይስ ይተቻል?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("THE WRITER'S TONE", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        d = dial(2.0).to_edge(RIGHT, buff=0.75)
        d.set_y((top - config.frame_height / 2) / 2 + 0.1)
        q = bold("?", 150, YEL, stroke=14).next_to(d[3], UP, buff=1.0)
        self.add(d, glow(q, YEL, w=26), q, head, sub, band)


# ---------------------------------------------------------------- variant B: praise or criticism?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("PRAISE", 110, C_PRA, stroke=12)
        vs = amb("ወይስ", 64, YEL)
        right = bold("CRITICISM", 110, C_NEG, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.4).scale_to_fit_width(12.4).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        d = dial(1.55, labels=False)
        q = bold("?", 120, YEL, stroke=12).next_to(d[3], UP, buff=0.75)
        tag = bold("TONE", 90, WHITE, stroke=12)
        grp = VGroup(VGroup(d, q), tag).arrange(RIGHT, buff=0.7).set_x(-1.0)
        grp.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 - 0.05)
        self.add(grp, row, band)


# ---------------------------------------------------------------- variant C: which tone? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የጸሐፊው", 104)
        h2 = bold("TONE?", 120, YEL, stroke=12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("READING · PASSAGE I", 36, "#38BDF8", stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#4C0519", "#E11D48")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ያደንቃል", 120, C_PRA)
        h2 = amb("ወይስ ይተቻል?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.08)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        d = dial(2.1).next_to(head, DOWN, buff=1.4).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=14).next_to(d[3], UP, buff=1.05)
        topic = bold("THE WRITER'S TONE", 50, WHITE, stroke=9).scale_to_fit_width(5.8).next_to(d, DOWN, buff=0.45).set_x(-0.3)
        self.add(d, glow(q, YEL, w=26), q, topic, head, band)
