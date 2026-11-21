"""2017 Maths (Social) Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a two-seat "pair car" (2,3) stopped at a parking grid / (1,3) vs (3,1) / four A×B-type tiles;
    the answer (D, A×A) is NOT shown or singled out
  * series identity in the same place every episode: yellow exam band on top, red "Q3" tag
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
C1, C2 = "#FB923C", "#38BDF8"
QNO, YEAR, TOPIC = 3, "2017", "cartesian product"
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


def tcar(a, b, w=3.0, body="#F8FAFC"):
    """the episode's two-seat pair car, thumbnail weight (black outlines)."""
    h = w * 0.36
    base = RoundedRectangle(corner_radius=h * 0.4, width=w, height=h, fill_color=body, fill_opacity=1,
                            stroke_color=BLK, stroke_width=8)
    cab = RoundedRectangle(corner_radius=h * 0.35, width=w * 0.68, height=h, fill_color=body, fill_opacity=1,
                           stroke_color=BLK, stroke_width=8)
    cab.next_to(base, UP, buff=-h * 0.32).shift(RIGHT * w * 0.04)
    seats = VGroup()
    for x, col, d in ((-0.15, C1, a), (0.15, C2, b)):
        s = Circle(radius=h * 0.37, fill_color=col, fill_opacity=1, stroke_color=BLK, stroke_width=5)
        s.move_to(cab.get_center() + RIGHT * x * w + UP * h * 0.08)
        t = Text(str(d), font=LAT, font_size=10, color=BLK, weight=HEAVY).scale_to_fit_height(h * 0.46).move_to(s)
        seats.add(VGroup(s, t))
    wheels = VGroup(*[Circle(radius=h * 0.3, fill_color="#111827", fill_opacity=1, stroke_color=BLK,
                             stroke_width=6).move_to(base.get_bottom() + RIGHT * x * w) for x in (-0.28, 0.28)])
    light = Dot(base.get_left() + RIGHT * 0.06 * w + UP * h * 0.08, radius=h * 0.12, color=YEL)
    return VGroup(cab, base, wheels, light, seats)


def lot(cw=1.5, ch=1.0, rows=("1", "3"), cols=("1", "2"), name=("B", "A")):
    """the parking grid: first set down the side (orange), second set across the top (blue)."""
    cells = VGroup(*[Rectangle(width=cw, height=ch, stroke_color=WHITE, stroke_width=6, fill_color="#0F172A",
                               fill_opacity=0.85).move_to([j * cw, -i * ch, 0]) for i in range(2) for j in range(2)])
    rl = VGroup(*[bold(r, 60, C1).move_to([-cw * 0.5 - 0.45, -i * ch, 0]) for i, r in enumerate(rows)])
    cl = VGroup(*[bold(cc, 60, C2).move_to([j * cw, ch * 0.5 + 0.45, 0]) for j, cc in enumerate(cols)])
    corner = VGroup(bold(name[0], 48, C1), bold("×", 48, WHITE), bold(name[1], 48, C2)).arrange(RIGHT, buff=0.06)
    corner.move_to([-cw * 0.5 - 0.45, ch * 0.5 + 0.45, 0])
    if corner.get_right()[0] > -cw * 0.5 - 0.05:
        corner.shift(LEFT * (corner.get_right()[0] + cw * 0.5 + 0.05))
    return VGroup(cells, rl, cl, corner)


# ---------------------------------------------------------------- variant A: does (2,3) get in?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        mid = (top - config.frame_height / 2) / 2
        h1 = amb("ይህ መኪና", 92)
        h2 = amb("ይገባል?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.55).set_y(mid + 0.15)
        g = lot().scale(1.05).move_to([3.2, mid - 0.1, 0])
        c = tcar(2, 3, w=2.6).next_to(g[0], LEFT, buff=0.15).shift(DOWN * 0.15)
        q = bold("?", 170, YEL, stroke=16).next_to(c, UP, buff=0.0).shift(RIGHT * 0.3)
        head.next_to(c, LEFT, buff=0.35).set_y(mid + 0.15)
        if head.get_left()[0] < -config.frame_width / 2 + 0.4:
            head.to_edge(LEFT, buff=0.4)
        self.add(g, c, glow(q, YEL, w=28), q, head, band)


# ---------------------------------------------------------------- variant B: (1,3) or (3,1)?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        c1 = tcar(1, 3, w=3.6)
        c2 = tcar(3, 1, w=3.6)
        vs = amb("ወይስ", 76, YEL)
        row = VGroup(c1, vs, c2).arrange(RIGHT, buff=0.5).move_to([-0.4, top - 1.55, 0])
        t = VGroup(bold("A × B", 110, WHITE, stroke=12), amb("ወይስ", 64, YEL), bold("B × A?", 110, WHITE, stroke=12))
        t.arrange(RIGHT, buff=0.4).next_to(row, DOWN, buff=0.45).set_x(-0.6)
        if t.width > 11.4:
            t.scale_to_fit_width(11.4).set_x(-0.6)
        self.add(row, t, band)


# ---------------------------------------------------------------- variant C: which product is right? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#0B3B66", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ልክ ነው?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("A = {1, 2}   B = {1, 3}", 40, WHITE, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L, v in zip("ABCD", ("B × A", "B × B", "A × B", "A × A")):
            sq = RoundedRectangle(corner_radius=0.22, width=3.3, height=1.9, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            m = Text(v, font=LAT, font_size=60, color=BLK, weight=HEAVY)
            t = VGroup(Text(L, font=LAT, font_size=50, color="#5B21B6", weight=HEAVY), m).arrange(DOWN, buff=0.12)
            tiles.add(VGroup(sq, t.move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.25)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9)
        if tiles.width > 6.4:
            tiles.scale_to_fit_width(6.4)
        tiles.to_edge(RIGHT, buff=0.5)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#3B0764", "#7C3AED")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ይህ መኪና", 104)
        h2 = amb("ይገባል?", 130, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.1).next_to(band, DOWN, buff=0.45).set_x(-0.3)
        g = lot(cw=1.5, ch=1.0).next_to(head, DOWN, buff=0.75).set_x(0.3)
        c = tcar(2, 3, w=2.6).next_to(g, DOWN, buff=0.55).set_x(-0.3)
        q = bold("?", 150, YEL, stroke=14).next_to(c, RIGHT, buff=0.15)
        arr = Arrow(c.get_top(), g[0].get_bottom() + DOWN * 0.05, buff=0.1, color=YEL, stroke_width=10)
        self.add(g, arr, c, glow(q, YEL, w=26), q, head, band)
