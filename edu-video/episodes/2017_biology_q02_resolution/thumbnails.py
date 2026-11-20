"""2017 Biology Q2 (two pen dots under a microscope) YouTube thumbnails (3 variants for Studio "Test & Compare")
+ Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: one blurry blob in an eyepiece, "1 or 2?" — the answer (resolution) is NOT shown as the answer
  * series identity in the same place every episode: yellow exam band "2017 ማትሪክ | ENTRANCE EXAM · BIOLOGY | Q2"
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *
from scipy.special import j1

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_BAD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
C_RES = "#22D3EE"
C_MAG = "#FB923C"
QNO, YEAR, TOPIC = 2, "2017", "resolution"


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


def glow(m, color, n=6, w=26):
    return VGroup(*[m.copy().set_stroke(color, w * (i + 1) / n, opacity=0.10).set_fill(opacity=0) for i in range(n)])


def exam_band(portrait=False):
    """the series identity, big: students scan the feed for 'ማትሪክ' + 'entrance exam' first."""
    w = config.frame_width
    big = Text(f"{YEAR} ማትሪክ", font=AM_FONT, font_size=104, color=BLK, weight=BOLD)
    l1 = Text("ENTRANCE EXAM", font=LAT, font_size=46, color=BLK, weight=HEAVY)
    l2 = Text("ባዮሎጂ · BIOLOGY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


# ---------------------------------------------------------------- the picture: an eyepiece with Airy-disk ink dots
PAPER = np.array([244, 238, 224], dtype=float)
INK = np.array([28, 52, 140], dtype=float)


def airy(u):
    v = 3.8317 * np.maximum(u, 1e-6)
    return (2 * j1(v) / v) ** 2


def eyepiece(R, gap=0.3, blur=0.55, N=420, rim=True):
    """gap/blur as fractions of R: blur ≥ gap → one merged blob."""
    xs = np.linspace(-R, R, N)
    X, Y = np.meshgrid(xs, -xs)
    h, r0 = gap * R / 2, blur * R
    I = airy(np.hypot(X + h, Y) / r0) + airy(np.hypot(X - h, Y) / r0)
    a = np.clip(I, 0, 1) ** 0.6
    rgb = PAPER * (1 - a[..., None]) + INK * a[..., None]
    mask = np.clip((R - np.hypot(X, Y)) / (2.2 * R / N) + 0.5, 0, 1)
    img = ImageMobject(np.dstack([rgb, mask * 255]).astype(np.uint8)).set_height(2 * R)
    g = Group(Circle(radius=R + 0.16, stroke_color=BLK, stroke_width=22), img)
    if rim:
        g.add(Circle(radius=R, stroke_color="#CBD5E1", stroke_width=10))
    return g


def tube(R):
    """a microscope barrel above the eyepiece (just a shape, reads as 'microscope')."""
    body = Polygon([-0.55 * R, 0, 0], [0.55 * R, 0, 0], [0.4 * R, 1.1 * R, 0], [-0.4 * R, 1.1 * R, 0],
                   fill_color="#E5E7EB", fill_opacity=1, stroke_color=BLK, stroke_width=8)
    band = Rectangle(width=0.95 * R, height=0.18 * R, fill_color="#94A3B8", fill_opacity=1, stroke_color=BLK,
                     stroke_width=6).move_to(body.get_bottom() + UP * 0.35 * R)
    return VGroup(body, band)


# ---------------------------------------------------------------- variant A: 1 or 2?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("1 ወይስ 2?", 128, YEL)
        h1.to_edge(LEFT, buff=0.55).set_y(top - 0.35 - h1.height / 2)
        sub = amb("ሁለት ነጥቦች፣", 64).next_to(h1, DOWN, buff=0.35, aligned_edge=LEFT)
        sub2 = amb("አንድ ይመስላሉ!", 64).next_to(sub, DOWN, buff=0.12, aligned_edge=LEFT)
        R = 2.05
        v = eyepiece(R, gap=0.4, blur=0.8).to_edge(RIGHT, buff=0.9)
        v.set_y((top - config.frame_height / 2) / 2 - 0.1)
        dots = VGroup(*[Dot(radius=0.13, color="#1C348C").set_stroke(BLK, 4, background=True) for _ in range(2)])
        dots.arrange(RIGHT, buff=0.12)
        paper = RoundedRectangle(corner_radius=0.1, width=1.5, height=1.0, fill_color="#F4EEE0", fill_opacity=1,
                                 stroke_color=BLK, stroke_width=6)
        pen = VGroup(paper, dots.move_to(paper)).next_to(sub2, DOWN, buff=0.45, aligned_edge=LEFT)
        arr = Arrow(pen.get_right(), v.get_left() + DOWN * 0.3, buff=0.25, color=WHITE, stroke_width=10)
        arr.set_stroke(BLK, 16, background=True)
        self.add(v, pen, arr, h1, sub, sub2, band)


# ---------------------------------------------------------------- variant B: magnification vs resolution
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E1B4B", "#6D28D9")
        band = exam_band()
        top = band.get_bottom()[1]
        w1 = bold("MAGNIFICATION", 84, C_MAG, stroke=12)
        vs = bold("vs", 70, WHITE, stroke=10)
        w2 = bold("RESOLUTION", 84, C_RES, stroke=12)
        words = VGroup(w1, vs, w2).arrange(DOWN, buff=0.12).scale_to_fit_height(top + config.frame_height / 2 - 1.0)
        if words.width > 7.0:
            words.scale_to_fit_width(7.0)
        words.to_edge(LEFT, buff=0.5).set_y((top - config.frame_height / 2) / 2)
        v = eyepiece(1.9, gap=0.4, blur=0.8).to_edge(RIGHT, buff=0.8).set_y(words.get_y() + 0.2)
        q = bold("?", 160, YEL, stroke=14).move_to(v.get_corner(UL) + RIGHT * 0.2 + DOWN * 0.2)
        self.add(words, v, q, band)


# ---------------------------------------------------------------- variant C: why did they separate? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ለምን", 110)
        h2 = amb("ተለያዩ?", 110, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        v = eyepiece(1.0, gap=0.9, blur=0.28, N=260).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT).shift(RIGHT * 0.2)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, v, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#0C4A6E", "#06B6D4")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("1 ወይስ 2?", 130, YEL)
        h1.scale_to_fit_width(min(h1.width, 6.2)).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        R = 1.75
        t = tube(R).scale(0.7)
        v = eyepiece(R, gap=0.4, blur=0.8)
        grp = Group(t, v).arrange(DOWN, buff=-0.05).next_to(h1, DOWN, buff=0.3).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=14).move_to(v.get_corner(UR) + LEFT * 0.2 + DOWN * 0.2)
        words = VGroup(bold("MAGNIFICATION?", 54, C_MAG, stroke=9), bold("RESOLUTION?", 54, C_RES, stroke=9)
                       ).arrange(DOWN, buff=0.15).scale_to_fit_width(5.6).next_to(grp, DOWN, buff=0.35).set_x(-0.3)
        self.add(grp, q, words, h1, band)
