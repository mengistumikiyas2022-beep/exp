"""2017 Chemistry Q1 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q1" tag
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
QNO, YEAR, TOPIC = 1, "2017", "soda-lime glass"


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



C_SI, C_NA, C_CA, C_HOT, C_GLASS = "#FBBF24", "#38BDF8", "#A3E635", "#F97316", "#7DD3FC"


def formula(tex, color, size=60):
    m = MathTex(r"\mathrm{" + tex + "}", font_size=size, color=color)
    return m.set_stroke(BLK, 8, background=True)


def jar(tex, color, s=1.0):
    body = RoundedRectangle(corner_radius=0.2, width=1.4, height=1.5, stroke_color=BLK, stroke_width=6,
                            fill_color="#F8FAFC", fill_opacity=0.95)
    fill = Rectangle(width=1.26, height=1.0, stroke_width=0, fill_color=color, fill_opacity=1).align_to(body, DOWN).shift(UP * 0.07)
    lid = RoundedRectangle(corner_radius=0.06, width=1.05, height=0.22, stroke_color=BLK, stroke_width=5,
                           fill_color="#64748B", fill_opacity=1).next_to(body, UP, buff=0)
    lab = MathTex(r"\mathrm{" + tex + "}", font_size=40, color=BLK).move_to(fill)
    if lab.width > 1.15:
        lab.scale_to_fit_width(1.15)
    return VGroup(body, fill, lid, lab).scale(s)


def flame(h=0.6, color=C_HOT):
    pts = [(-0.5, 0), (-0.42, 0.45), (0, 1.0), (0.42, 0.45), (0.5, 0), (0, -0.22), (-0.5, 0)]
    f = VMobject(fill_color=color, fill_opacity=1, stroke_color=BLK, stroke_width=4)
    f.set_points_smoothly([np.array([x, y, 0]) for x, y in pts])
    return f.scale_to_fit_height(h)


def furnace(s=1.0):
    body = RoundedRectangle(corner_radius=0.2, width=2.6, height=1.9, fill_color="#57534E", fill_opacity=1,
                            stroke_color=BLK, stroke_width=6)
    mouth = RoundedRectangle(corner_radius=0.15, width=1.8, height=0.8, fill_color=C_HOT, fill_opacity=1,
                             stroke_color=BLK, stroke_width=5).move_to(body).shift(UP * 0.2)
    glow_ = glow(mouth, C_ACC, n=5, w=30)
    fl = VGroup(*[flame(0.5, (C_HOT, YEL)[i % 2]).move_to(body.get_bottom() + UP * 0.38 + RIGHT * x)
                  for i, x in enumerate((-0.6, 0, 0.6))])
    return VGroup(body, glow_, mouth, fl).scale(s)


def pane(s=1.0, qmark=True):
    glass = Rectangle(width=1.9, height=1.7, stroke_width=0, fill_color=C_GLASS, fill_opacity=0.9)
    frame = Rectangle(width=1.9, height=1.7, stroke_color=BLK, stroke_width=12)
    inner = Rectangle(width=1.9, height=1.7, stroke_color="#B45309", stroke_width=7)
    bars = VGroup(Line(glass.get_top(), glass.get_bottom(), color="#B45309", stroke_width=7),
                  Line(glass.get_left(), glass.get_right(), color="#B45309", stroke_width=7))
    gl = Line(LEFT * 0.75 + UP * 0.1, LEFT * 0.45 + UP * 0.65, color=WHITE, stroke_width=6)
    g = VGroup(glass, gl, frame, inner, bars)
    if qmark:
        g.add(bold("?", 120, YEL, stroke=12).move_to(glass))
    return g.scale(s)


def recipe_scene(scale=1.0):
    """three jars → furnace → window pane with '?' (the answer is never named)."""
    jars = VGroup(jar("SiO_2", C_SI), jar("Na_2CO_3", C_NA), jar("CaCO_3", C_CA)).arrange(RIGHT, buff=0.3)
    fur = furnace(0.95).next_to(jars, DOWN, buff=0.45)
    arrows = VGroup(*[Arrow(j.get_bottom(), fur.get_top() + RIGHT * 0.7 * (k - 1), buff=0.06, color=WHITE,
                            stroke_width=10, tip_length=0.25, max_tip_length_to_length_ratio=1, max_stroke_width_to_length_ratio=100)
                      for k, j in enumerate(jars)])
    for a in arrows:
        a.set_stroke(BLK, 16, background=True)
    out = Arrow(fur.get_right(), fur.get_right() + RIGHT * 1.0, buff=0.05, color=WHITE, stroke_width=12, tip_length=0.3)
    out.set_stroke(BLK, 18, background=True)
    p = pane(0.95).next_to(out, RIGHT, buff=0.1)
    return VGroup(jars, arrows, fur, out, p).scale(scale)


# ---------------------------------------------------------------- variant A: which glass?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#7C2D12", "#F97316")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 104)
        h2 = amb("መስታወት?", 96, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.4 - head.height / 2)
        sub = bold("SAND + SODA + LIMESTONE", 30, WHITE, stroke=7).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        r = recipe_scene(1.0)
        r.scale_to_fit_height(top + 2.75 - 0.35)
        if r.width > 6.6:
            r.scale_to_fit_width(6.6)
        r.move_to(np.array([6.45 - r.width / 2, (top - 0.35 - 2.75) / 2, 0]))
        self.add(r, head, sub, band)


# ---------------------------------------------------------------- variant B: the recipe = ?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#062F4F", "#0EA5E9")
        band = exam_band()
        top = band.get_bottom()[1]
        row = VGroup(formula("SiO_2", C_SI, 110), formula("+", WHITE, 110), formula("Na_2CO_3", C_NA, 110),
                     formula("+", WHITE, 110), formula("CaCO_3", C_CA, 110)).arrange(RIGHT, buff=0.25)
        row.scale_to_fit_width(12.4).set_x(0).set_y(top - 0.45 - row.height / 2)
        fur = furnace(1.15)
        eq = bold("→", 150, WHITE, stroke=12)
        p = pane(1.35)
        glass = bold("GLASS", 110, WHITE, stroke=12)
        bottom = VGroup(fur, eq, p, glass).arrange(RIGHT, buff=0.45)
        bottom.scale_to_fit_width(min(bottom.width, 11.2)).set_x(-0.6)
        bottom.set_y((row.get_bottom()[1] - config.frame_height / 2) / 2 + 0.15)
        self.add(row, bottom, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110)
        h2 = amb("መስታወት?", 104, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        topic = bold("TYPES OF GLASS", 40, C_GLASS, stroke=8).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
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
        h1 = amb("የትኛው", 130)
        h2 = amb("መስታወት?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.05).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        r = recipe_scene(1.0)
        r.scale_to_fit_width(6.3).next_to(head, DOWN, buff=0.6).set_x(-0.3)
        topic = bold("SAND + SODA + LIMESTONE", 44, WHITE, stroke=8).scale_to_fit_width(6.0).next_to(r, DOWN, buff=0.45).set_x(-0.3)
        self.add(r, head, topic, band)
