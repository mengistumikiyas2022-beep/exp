"""2017 Chemistry Q2 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q2" tag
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
QNO, YEAR, TOPIC = 2, "2017", "galvanic cell"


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
    return VGroup(pill(f"{YEAR} ማትሪክ · ኬሚስትሪ", 30), pill(f"Q{QNO}", 30, fg=WHITE, bgc=C_BAD, font=LAT)).arrange(RIGHT, buff=0.15)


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



C_AN, C_CAT, C_CELL, C_E = "#0EA5E9", "#EF4444", "#22C55E", "#FFD60A"


def tex(t, size, color=WHITE, stroke=10):
    return MathTex(t, font_size=size, color=color).set_stroke(BLK, stroke, background=True)


def cell(s=1.0, reading="0.51"):
    """bright, thick-outlined galvanic cell: Zn | salt bridge | B (with '?'), wire, big voltmeter display."""
    g = VGroup()
    for x, col in ((-2.0, "#E2E8F0"), (2.0, "#BBF7D0")):
        sol = Rectangle(width=2.1, height=1.5, stroke_width=0, fill_color=col, fill_opacity=0.95).move_to([x, -1.05, 0])
        glass = VMobject(stroke_color=BLK, stroke_width=9).set_points_as_corners(
            [[x - 1.1, 0.35, 0], [x - 1.1, -1.85, 0], [x + 1.1, -1.85, 0], [x + 1.1, 0.35, 0]])
        g.add(sol, glass)
    bp = [[-1.3, -1.2, 0], [-1.3, 0.75, 0], [1.3, 0.75, 0], [1.3, -1.2, 0]]
    g.add(VMobject(stroke_color=BLK, stroke_width=34).set_points_as_corners(bp),
          VMobject(stroke_color="#FDE68A", stroke_width=22).set_points_as_corners(bp))
    zn = Rectangle(width=0.36, height=2.5, fill_color="#94A3B8", fill_opacity=1, stroke_color=BLK, stroke_width=6).move_to([-2.45, -0.3, 0])
    b = Rectangle(width=0.36, height=2.5, fill_color="#FCA5A5", fill_opacity=1, stroke_color=BLK, stroke_width=6).move_to([2.45, -0.3, 0])
    wire = VMobject(stroke_color=BLK, stroke_width=9).set_points_as_corners([[-2.45, 0.95, 0], [-2.45, 1.75, 0], [2.45, 1.75, 0], [2.45, 0.95, 0]])
    disp = RoundedRectangle(corner_radius=0.18, width=2.7, height=1.05, fill_color="#052E16", fill_opacity=1, stroke_color=BLK,
                            stroke_width=8).move_to([0, 1.75, 0])
    rd = Text(reading + " V", font=LAT, font_size=58, color="#4ADE80", weight=HEAVY).move_to(disp)
    arrows = VGroup()
    for x in (-1.85, 1.85):
        a = Arrow(LEFT * 0.4, RIGHT * 0.4, buff=0, color=C_E, stroke_width=10, max_tip_length_to_length_ratio=0.45)
        a.set_stroke(BLK, 16, background=True)
        e = tex("e^-", 46, C_E, 8).next_to(a, LEFT, buff=0.06)
        arrows.add(VGroup(e, a).move_to([x, 2.25, 0]))
    zl = tex(r"\mathrm{Zn}", 64, WHITE).next_to(zn, DOWN, buff=0.0).shift(DOWN * 0.55 + LEFT * 0.0)
    zl.move_to([-2.0, -2.35, 0])
    bl = tex(r"\mathrm{B}", 70, WHITE).move_to([2.0, -2.35, 0])
    qm = bold("?", 100, YEL, stroke=12).move_to([2.02, -0.75, 0])
    g.add(wire, zn, b, disp, rd, arrows, zl, bl, qm)
    return g.scale(s)


# ---------------------------------------------------------------- variant A: E°(B) = ?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = tex(r"E^\circ_{\mathrm{B}}=\,?", 190, YEL, 16)
        sub = bold("Zn = −0.76 V", 46, WHITE, stroke=8)
        head = VGroup(h1, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(LEFT, buff=0.55)
        head.set_y((top - config.frame_height / 2) / 2 + 0.2)
        c = cell(1.0)
        c.scale_to_fit_height(top + 2.75 - 0.35)
        if c.width > 6.4:
            c.scale_to_fit_width(6.4)
        c.move_to(np.array([6.45 - c.width / 2, (top - 0.35 - 2.75) / 2, 0]))
        self.add(c, head, band)


# ---------------------------------------------------------------- variant B: add or subtract?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        q = amb("ደምር ወይስ ቀንስ?", 96, YEL)
        q.set_y(top - 0.35 - q.height / 2).to_edge(LEFT, buff=0.55)
        l = tex(r"0.51\,+\,0.76", 120, WHITE, 12)
        r = tex(r"0.51\,-\,0.76", 120, WHITE, 12)
        vs = bold("VS", 80, YEL, stroke=10)
        row = VGroup(l, vs, r).arrange(RIGHT, buff=0.7)
        row.scale_to_fit_width(min(row.width, 12.2)).set_x(-0.2)
        row.set_y((q.get_bottom()[1] - config.frame_height / 2) / 2 + 0.45)
        for m in (l, r):
            box = SurroundingRectangle(m, buff=0.25, corner_radius=0.2, stroke_color=BLK, stroke_width=8,
                                       fill_color=BLK, fill_opacity=0.25)
            self.add(box)
        self.add(row, q, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = tex(r"E^\circ_{\mathrm{B}}=\,?", 175, YEL, 16)
        topic = bold("GALVANIC CELL", 44, "#BBF7D0", stroke=8)
        head = VGroup(h1, topic).arrange(DOWN, aligned_edge=LEFT, buff=0.4).to_edge(LEFT, buff=0.55)
        head.set_y((top - config.frame_height / 2) / 2 + 0.3)
        tiles = VGroup()
        for L in "ABCD":
            sq = RoundedRectangle(corner_radius=0.22, width=2.25, height=2.0, stroke_color=BLK, stroke_width=7,
                                  fill_color=WHITE, fill_opacity=0.94)
            tiles.add(VGroup(sq, Text(L, font=LAT, font_size=110, color=BLK, weight=HEAVY).move_to(sq)))
        tiles.arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top - (-config.frame_height / 2) - 0.9).to_edge(RIGHT, buff=0.6)
        tiles.set_y((top + (-config.frame_height / 2)) / 2)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(glow(mark, YEL, w=30), tiles, mark, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#0EA5E9")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = tex(r"E^\circ_{\mathrm{B}}=\,?", 170, YEL, 16)
        h1.next_to(band, DOWN, buff=0.5).set_x(-0.3)
        c = cell(1.0)
        c.scale_to_fit_width(6.3).next_to(h1, DOWN, buff=0.55).set_x(-0.3)
        topic = bold("GALVANIC CELL", 56, WHITE, stroke=9).scale_to_fit_width(5.4).next_to(c, DOWN, buff=0.45).set_x(-0.3)
        self.add(c, h1, topic, band)
