"""2017 English Q6 (synonym of "content" as used in ¶6) YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: 'CONTENT ማለት ምን?' with an open box and a stress dot that can't decide (confident or satisfied?); the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ · እንግሊዝኛ" pill top-left, "Q5" tag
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
QNO, YEAR, TOPIC = 6, "2017", "content"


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



C_NOUN, C_ADJ, C_SOUND = "#38BDF8", "#E879F9", "#FB923C"


def open_box(s=1.0):
    """a bold open cardboard box with a big '?' rising out of it (what is inside? / what does it mean?)."""
    base = RoundedRectangle(corner_radius=0.08, width=2.6, height=1.7, fill_color="#F59E0B", fill_opacity=1,
                            stroke_color=BLK, stroke_width=10)
    band = Rectangle(width=2.6, height=0.28, fill_color="#B45309", fill_opacity=1, stroke_width=0).move_to(base).shift(UP * 0.55)
    flap_l = Polygon(base.get_corner(UL), base.get_corner(UL) + LEFT * 0.7 + UP * 0.55,
                     base.get_corner(UL) + RIGHT * 0.4 + UP * 0.75, fill_color="#FBBF24", fill_opacity=1,
                     stroke_color=BLK, stroke_width=9)
    flap_r = Polygon(base.get_corner(UR), base.get_corner(UR) + RIGHT * 0.7 + UP * 0.55,
                     base.get_corner(UR) + LEFT * 0.4 + UP * 0.75, fill_color="#FBBF24", fill_opacity=1,
                     stroke_color=BLK, stroke_width=9)
    q = bold("?", 200, WHITE, stroke=16).next_to(base, UP, buff=-0.35)
    g = VGroup(q, flap_l, flap_r, base, band)
    g.q = q
    return g.scale(s)


def stress_pair(size=110):
    """'CON TENT' with two equal stress dots joined by a hop arc: where does the stress go? (neither is favoured)"""
    a = bold("CON", size, YEL, stroke=12)
    b = bold("TENT", size, YEL, stroke=12)
    w = VGroup(a, b).arrange(RIGHT, buff=0.12, aligned_edge=DOWN)
    dots = VGroup(Dot(a.get_top() + UP * 0.35, radius=0.16, color=WHITE).set_stroke(BLK, 5, background=True),
                  Dot(b.get_top() + UP * 0.35, radius=0.16, color=WHITE).set_stroke(BLK, 5, background=True))
    arc = ArcBetweenPoints(dots[0].get_center(), dots[1].get_center(), angle=-PI / 2.2).set_stroke(WHITE, 5)
    return VGroup(w, arc, dots)


# ---------------------------------------------------------------- variant A: CONTENT ማለት ምን?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#0284C7")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = stress_pair(120)
        h2 = amb("ማለት ምን?", 104, WHITE)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        head.scale_to_fit_width(min(head.width, 6.6)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("WORD IN CONTEXT · ¶6", 34, "#E0F2FE", stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        bx = open_box(1.25).to_edge(RIGHT, buff=1.4)
        bx.set_y((top - config.frame_height / 2) / 2 + 0.2)
        self.add(glow(bx.q, YEL, w=26), bx, head, sub, band)


# ---------------------------------------------------------------- variant B: confident or satisfied?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#4A044E", "#C026D3")
        band = exam_band()
        top = band.get_bottom()[1]
        left = bold("CONFIDENT", 96, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = bold("SATISFIED?", 96, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.35).scale_to_fit_width(11.8).set_x(0)
        row.set_y(top - 0.55 - row.height / 2)
        sp = stress_pair(130)
        sp.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 - 0.05).set_x(-1.3)
        q = bold("= ?", 130, WHITE, stroke=14).next_to(sp, RIGHT, buff=0.4).align_to(sp[0], DOWN)
        self.add(sp, q, row, band)


# ---------------------------------------------------------------- variant C: CONTENT = ? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#7C2D12", "#EA580C")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = bold("CONTENT", 108, YEL, stroke=12)
        h2 = bold("= ?", 112, WHITE, stroke=12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        head.scale_to_fit_width(min(head.width, 5.9)).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("READING · PASSAGE I · ¶6", 34, "#FFEDD5", stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        background(self, "#0C4A6E", "#0284C7")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = stress_pair(120)
        h2 = amb("ማለት ምን?", 120, WHITE)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.15)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        bx = open_box(1.3).next_to(head, DOWN, buff=0.7).set_x(-0.3)
        topic = bold("WORD IN CONTEXT", 50, "#E0F2FE", stroke=9).scale_to_fit_width(5.6).next_to(bx, DOWN, buff=0.5).set_x(-0.3)
        self.add(glow(bx.q, YEL, w=26), bx, topic, head, band)
