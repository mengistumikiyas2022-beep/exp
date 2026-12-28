"""2017 Chemistry Q8 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: f is given, λ = ? nm — the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q8" tag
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
QNO, YEAR, TOPIC = 8, "2017", "light · frequency → wavelength (nm)"
VIOL, ORNG, PINK = "#C084FC", "#FB923C", "#F472B6"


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


def ftex(s, size, color=WHITE, stroke=8):
    t = MathTex(s, font_size=size, color=color)
    return t.set_stroke(BLK, stroke, background=True)


C_W, C_L, C_F = "#C084FC", "#22D3EE", "#F472B6"


def wave(w=6.0, lam=1.8, amp=0.7, color=C_W, sw=16):
    g = ParametricFunction(lambda t: np.array([t, amp * np.sin(TAU * t / lam), 0]), t_range=[-w / 2, w / 2, 0.02],
                           color=color, stroke_width=sw)
    g.set_stroke(BLK, sw + 12, background=True)
    return g


def wave_card(w=6.0, lam=1.8, amp=0.7):
    """the purple wave with a λ bracket between two crests and 'λ = ? nm' — no value is shown."""
    wv = wave(w, lam, amp)
    x1 = -w / 2 + lam * 1.25
    x2 = x1 + lam
    y = amp + 0.35
    br = VGroup(Line([x1, y, 0], [x2, y, 0]), Line([x1, y - 0.18, 0], [x1, y + 0.18, 0]),
                Line([x2, y - 0.18, 0], [x2, y + 0.18, 0])).set_stroke(C_L, 9)
    br.set_stroke(BLK, 17, background=True)
    dots = VGroup(*[Dot([x, amp, 0], radius=0.13, color=C_L).set_stroke(BLK, 5, background=True) for x in (x1, x2)])
    lab = ftex(r"\boldsymbol{\lambda = ?}", 110, C_L, 12).next_to(br, UP, buff=0.15)
    return VGroup(wv, br, dots, lab)


# ---------------------------------------------------------------- variant A: how many nm?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#2E1065", "#9333EA")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        h1 = amb("ስንት", 120, WHITE, 12)
        h2 = bold("nm?", 150, YEL, stroke=14)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_edge(LEFT, buff=0.6)
        head.set_y(top - 0.45 - head.height / 2)
        f = ftex(r"\mathbf{f = 7.11\times10^{14}\,Hz}", 64, C_F, 10)
        f.next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        if f.width > 6.2:
            f.scale_to_fit_width(6.2).next_to(head, DOWN, buff=0.4, aligned_edge=LEFT)
        wc = wave_card(5.6, 1.9, 0.75)
        wc.move_to([3.65, (top + bot) / 2 + 0.25, 0])
        self.add(wc, head, f, band)


# ---------------------------------------------------------------- variant B: Hz → nm
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#831843", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        bot = -config.frame_height / 2
        a = bold("Hz", 150, C_F, stroke=14)
        ar = ftex(r"\boldsymbol{\longrightarrow}", 150, WHITE, 12)
        b = bold("nm?", 150, YEL, stroke=14)
        row = VGroup(a, ar, b).arrange(RIGHT, buff=0.4)
        row.scale_to_fit_width(min(row.width, 8.0)).set_y(top - 0.5 - row.height / 2).to_edge(LEFT, buff=0.7)
        wv = wave(10.0, 2.2, 0.75).move_to([-0.6, (row.get_bottom()[1] + bot) / 2 + 0.25, 0])
        self.add(wv, row, band)


# ---------------------------------------------------------------- variant C: which is correct? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#7C3AED")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("ትክክል ነው?", 92, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("WAVELENGTH · nm", 44, C_L, stroke=6)
        topic.scale_to_fit_width(min(topic.width, head.width + 1.0)).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        tiles = VGroup()
        for L_ in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L_, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        # bottom-right stays empty for YouTube's duration stamp
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 1.75).to_edge(RIGHT, buff=0.6)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, topic, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#2E1065", "#9333EA")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        head = VGroup(amb("ስንት", 120, WHITE, 12), bold("nm?", 150, YEL, stroke=14)).arrange(RIGHT, buff=0.35)
        head.scale_to_fit_width(min(head.width, 6.0)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        wc = wave_card(5.6, 1.9, 0.75)
        wc.next_to(head, DOWN, buff=0.6).set_x(-0.3)
        f = ftex(r"\mathbf{f = 7.11\times10^{14}\,Hz}", 64, C_F, 10)
        f.scale_to_fit_width(min(f.width, 6.0)).next_to(wc, DOWN, buff=0.55).set_x(-0.3)
        self.add(wc, head, f, band)
