"""2017 Maths (Social) Q6 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the feasible triangle with its corners, the sliding z-line and "MAX = ?" / "16 or 20?" /
    four option tiles; the answer (A: 20 and 6) is NOT shown or singled out
  * series identity in the same place every episode: yellow exam band on top, red "Q6" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 6, "2017", "linear programming"
SUBJ, SUBJ_TAG = "ሒሳብ · MATHS", "SOCIAL"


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
    scene.add(bg, rays)


def pill(text, size=30, fg=BLK, bgc=YEL, font=AM_FONT):
    t = Text(text, font=font, font_size=size, color=fg, weight=BOLD)
    box = RoundedRectangle(corner_radius=0.16, width=t.width + 0.45, height=t.height + 0.28,
                           fill_color=bgc, fill_opacity=1, stroke_width=0)
    return VGroup(box, t.move_to(box))


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2s = Text(SUBJ, font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
    l2t = pill(SUBJ_TAG, 20, fg=WHITE, bgc="#5B21B6", font=LAT)
    l2 = VGroup(l2s, l2t).arrange(RIGHT, buff=0.15)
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




REG = "#2DD4BF"
L1C, L2C, CNR = "#FB923C", "#38BDF8", "#F472B6"


def lp_graph(w=5.0, kline=True, qmarks=True):
    """the feasible triangle (2,0) · (20/3,0) · (4,4) on light axes, both constraint lines, corner dots, the yellow
    iso-line 3x + y = k mid-slide, and '?' tags on two corners. Width w (scene units)."""
    sx = w / 8.4
    P = lambda x, y: np.array([x * sx, y * sx, 0])  # noqa: E731
    axes = VGroup(Arrow(P(0, 0), P(8.4, 0), buff=0, color=WHITE, stroke_width=6, tip_length=0.22),
                  Arrow(P(0, 0), P(0, 6.4), buff=0, color=WHITE, stroke_width=6, tip_length=0.22))
    axes.set_stroke(opacity=0.85)
    l1 = Line(P(8 / 3, 6), P(20 / 3 + 0.5, -0.75), color=L1C, stroke_width=9)
    l2 = Line(P(1.65, -0.7), P(5.1, 6.2), color=L2C, stroke_width=9)
    tri = Polygon(P(2, 0), P(20 / 3, 0), P(4, 4), stroke_color=BLK, stroke_width=6, fill_color=REG, fill_opacity=0.95)
    dots = VGroup(*[Dot(P(*p), radius=0.13, color=CNR).set_stroke(BLK, 4, background=True)
                    for p in ((2, 0), (20 / 3, 0), (4, 4))])
    g = VGroup(axes, tri, l1, l2)
    if kline:
        g.add(Line(P(2.25, 11 - 6.75), P(3.85, 11 - 11.55), color=YEL, stroke_width=11)   # 3x + y = 11, mid-slide
              .set_stroke(BLK, 16, background=True))
    g.add(dots)
    if qmarks:
        for p in ((4, 4), (20 / 3, 0)):
            q = bold("?", 70, YEL, stroke=10).next_to(P(*p), UP + RIGHT * 0.3, buff=0.12)
            g.add(q)
    return g.move_to(ORIGIN)


# ---------------------------------------------------------------- variant A: MAX = ?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0B3B3B", "#0D9488")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = VGroup(bold("MAX", 150, YEL, stroke=14), bold("= ?", 150, WHITE, stroke=14)).arrange(RIGHT, buff=0.3)
        h2 = VGroup(MathTex("z = 3x + y", font_size=110, color=WHITE).set_stroke(BLK, 10, background=True))
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(LEFT, buff=0.55).set_y(mid + 0.1)
        g = lp_graph(5.4).move_to([3.6, mid - 0.2, 0])
        self.add(g, head, band)


# ---------------------------------------------------------------- variant B: 16 or 20?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        a = MathTex("16", font_size=240, color=WHITE).set_stroke(BLK, 14, background=True)
        b = MathTex("20", font_size=240, color=WHITE).set_stroke(BLK, 14, background=True)
        vs = amb("ወይስ", 90, YEL)
        row = VGroup(a, vs, b).arrange(RIGHT, buff=0.5).move_to([-2.2, mid + 0.55, 0])
        sub = bold("MAX?", 110, YEL, stroke=12).next_to(row, DOWN, buff=0.35)
        g = lp_graph(3.6, kline=False).move_to([4.3, mid - 0.25, 0])
        self.add(g, row, sub, band)


# ---------------------------------------------------------------- variant C: which one is right? (exam tiles)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0B3B66", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ልክ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        m = lp_graph(3.2, kline=False, qmarks=False).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        tiles = VGroup()
        for Lt, (x, y) in zip("ABCD", (("20", "6"), ("40", "6"), ("16", "6"), ("18", "8"))):
            sq = RoundedRectangle(corner_radius=0.22, width=3.3, height=1.9, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            mm = MathTex(x + r",\ " + y, font_size=80, color=BLK)
            t = VGroup(Text(Lt, font=LAT, font_size=50, color="#5B21B6", weight=HEAVY), mm).arrange(DOWN, buff=0.12)
            tiles.add(VGroup(sq, t.move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.25)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9)
        if tiles.width > 6.4:
            tiles.scale_to_fit_width(6.4)
        tiles.to_edge(RIGHT, buff=0.5)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 150, YEL, stroke=14).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, m, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0B3B3B", "#0D9488")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = VGroup(bold("MAX", 160, YEL, stroke=14), bold("= ?", 160, WHITE, stroke=14)).arrange(RIGHT, buff=0.3)
        h2 = MathTex("z = 3x + y", font_size=110, color=WHITE).set_stroke(BLK, 10, background=True)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.3)
        head.scale_to_fit_width(min(head.width, 6.6)).next_to(band, DOWN, buff=0.6).set_x(-0.3)
        g = lp_graph(5.6).next_to(head, DOWN, buff=0.7).set_x(-0.3)
        self.add(g, head, band)
