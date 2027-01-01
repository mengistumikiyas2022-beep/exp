"""2017 Chemistry Q11 (the quantum numbers of helium's two electrons) YouTube thumbnails (3 variants for Studio
"Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: the 1s box holds the first electron ↑ and a yellow "?" where the second goes; or "↑↑" and "↑↓"
    side by side on two identical plates — neither is chosen, so the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q11" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_BAD  # noqa: E402

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR, TOPIC = 11, "2017", "quantum numbers of helium's two electrons"
C_N, C_L, C_MS, C_NUC = "#93C5FD", "#FDBA74", "#F9A8D4", "#F87171"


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
    l2 = Text("ኬሚስትሪ · CHEMISTRY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


def arrow(box, up, color, dx):
    s = box.width
    a, b = box.get_bottom() + UP * s * 0.13, box.get_top() + DOWN * s * 0.13
    if not up:
        a, b = b, a
    ar = Arrow(a + RIGHT * dx * s, b + RIGHT * dx * s, buff=0, color=color, stroke_width=22,
               max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=30)
    return ar


def orbital(side=2.2, second=None, label=True):
    """a 1s orbital box with the first electron ↑; second: None ("?"), True (↑) or False (↓), drawn in yellow."""
    sq = Square(side_length=side, fill_color="#111827", fill_opacity=0.94, stroke_color=BLK, stroke_width=12)
    rim = Square(side_length=side, stroke_color=WHITE, stroke_width=5)
    g = VGroup(sq, rim, arrow(sq, True, C_MS, -0.22))
    if second is None:
        g.add(bold("?", round(side * 80), YEL, stroke=14).move_to(sq.get_center() + RIGHT * side * 0.23))
    else:
        g.add(arrow(sq, second, YEL, 0.22))
    if label:
        lab = VGroup(bold("1", round(side * 40), C_N, stroke=10), bold("s", round(side * 40), C_L, stroke=10)
                     ).arrange(RIGHT, buff=0.03, aligned_edge=DOWN).next_to(sq, LEFT, buff=0.25)
        g.add(lab)
    return g


def atom(r=1.0):
    shell = VGroup(Circle(radius=r, stroke_color=BLK, stroke_width=14), Circle(radius=r, stroke_color=C_N, stroke_width=7))
    nuc = VGroup(Circle(radius=r * 0.3, fill_color=C_NUC, fill_opacity=1, stroke_color=BLK, stroke_width=6),
                 bold("He", round(r * 34), WHITE, stroke=6))
    nuc[1].move_to(nuc[0])
    es = VGroup(*[VGroup(Dot(radius=r * 0.13, color=BLK), Dot(radius=r * 0.1, color=WHITE)).move_to(
        r * np.array([np.cos(a), np.sin(a), 0])) for a in (35 * DEGREES, 215 * DEGREES)])
    return VGroup(shell, nuc, es)


# ---------------------------------------------------------------- variant A: same or opposite?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("ተመሳሳይ spin", 104, WHITE, 12)
        h2 = amb("ወይስ ተቃራኒ?", 104, YEL, 12)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(LEFT, buff=0.6)
        if head.width > 7.0:
            head.scale_to_fit_width(7.0).to_edge(LEFT, buff=0.6)
        head.set_y((top + bot) / 2 + 0.75)
        ob = orbital(2.5).move_to([4.05, (top + bot) / 2 + 0.55, 0])
        at = atom(0.85).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT).shift(RIGHT * 0.3)
        self.add(glow(ob[1], YEL, w=36), ob, at, head, band)


# ---------------------------------------------------------------- variant B: ↑↑ VS ↑↓ (neither marked)
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#134E4A", "#14B8A6")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        a, b = orbital(2.35, True, label=False), orbital(2.35, False, label=False)
        vs = bold("VS", 120, YEL, stroke=14)
        row = VGroup(a, vs, b).arrange(RIGHT, buff=0.55)
        lab = amb("ሂሊየም 1s", 64, WHITE, 10).next_to(row, DOWN, buff=0.4)
        g = VGroup(row, lab)
        g.scale_to_fit_height(min(g.height, top - bot - 1.0)).move_to([-1.6, (top + bot) / 2 - 0.05, 0])
        q = bold("?", 230, YEL, stroke=18).move_to([5.1, (top + bot) / 2 + 0.6, 0])
        self.add(g, glow(q, YEL, w=30), q, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("HELIUM · PAULI · SPIN", 44, C_MS, stroke=6)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        ob = orbital(1.25).next_to(topic, DOWN, buff=0.35, aligned_edge=LEFT).shift(RIGHT * 0.6)
        if ob.get_bottom()[1] < bot + 0.3:
            ob.scale_to_fit_height(ob.height - (bot + 0.3 - ob.get_bottom()[1])).next_to(topic, DOWN, buff=0.3,
                                                                                         aligned_edge=LEFT)
        tiles = VGroup()
        for L_ in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L_, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - bot - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, ob, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        head = VGroup(amb("ተመሳሳይ spin", 104, WHITE, 12), amb("ወይስ ተቃራኒ?", 104, YEL, 12)).arrange(DOWN, buff=0.15)
        head.scale_to_fit_width(min(head.width, 6.2)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        ob = orbital(2.3)
        ob.next_to(head, DOWN, buff=0.6).set_x(0.0)
        at = atom(0.75).next_to(ob, DOWN, buff=0.55).set_x(-0.3)
        self.add(glow(ob[1], YEL, w=36), ob, at, head, band)
