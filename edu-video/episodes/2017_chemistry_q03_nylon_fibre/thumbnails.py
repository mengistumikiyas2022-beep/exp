"""2017 Chemistry Q3 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: something on the exam card is circled, the answer is NOT shown
  * series identity in the same place every episode: yellow "2017 ማትሪክ | ENTRANCE EXAM · ኬሚስትሪ" band, red "Q3" tag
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
QNO, YEAR, TOPIC = 3, "2017", "polymers"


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




PINK, BLK2 = "#F472B6", "#05040A"


def rope(h=1.0, color="#D6A26B"):
    w = 2.6 * h
    g = VGroup()
    for i in range(11):
        x = -w / 2 + (i + 0.5) * w / 11
        g.add(Line([x - 0.16 * h, -0.24 * h, 0], [x + 0.16 * h, 0.24 * h, 0], stroke_color=color,
                   stroke_width=22 * h).set_stroke(BLK, 34 * h, background=True))
    return g


def stocking(h=1.0, color=PINK):
    pts = [(-0.30, 1.15), (0.30, 1.15), (0.27, -0.45), (0.70, -0.62), (0.78, -0.88), (0.62, -1.02), (-0.05, -1.02),
           (-0.28, -0.80)]
    leg = Polygon(*[np.array([x, y, 0]) * h for x, y in pts], fill_color=color, fill_opacity=1,
                  stroke_color=BLK, stroke_width=8).round_corners(0.07 * h)
    band = Rectangle(width=0.6 * h, height=0.16 * h, fill_color=WHITE, fill_opacity=0.6, stroke_width=0
                     ).move_to(np.array([0, 1.04, 0]) * h)
    return VGroup(leg, band)


def comb(h=1.0, color="#FDE68A"):
    spine = RoundedRectangle(corner_radius=0.08 * h, width=2.0 * h, height=0.34 * h, fill_color=color,
                             fill_opacity=1, stroke_color=BLK, stroke_width=6).shift(UP * 0.34 * h)
    teeth = VGroup(*[Rectangle(width=0.08 * h, height=0.62 * h, fill_color=color, fill_opacity=1, stroke_color=BLK,
                               stroke_width=3).move_to([(-0.92 + 0.13 * i) * h, -0.1 * h, 0]) for i in range(15)])
    return VGroup(teeth, spine)


def shirt(h=1.0, color="#60A5FA"):
    pts = [(-0.25, 0.5), (-0.62, 0.32), (-0.8, -0.02), (-0.55, -0.14), (-0.45, 0.06), (-0.42, -0.5), (0.42, -0.5),
           (0.45, 0.06), (0.55, -0.14), (0.8, -0.02), (0.62, 0.32), (0.25, 0.5), (0.0, 0.36)]
    return Polygon(*[np.array([x, y, 0]) * h * 1.6 for x, y in pts], fill_color=color, fill_opacity=1,
                   stroke_color=BLK, stroke_width=8).round_corners(0.05 * h)


def chain(n=9, s=0.5, r=0.17):
    g = VGroup(Line(ORIGIN, RIGHT * s * (n - 1), stroke_color=BLK, stroke_width=10))
    for i in range(n):
        g.add(Circle(radius=r, fill_color="#818CF8" if i % 2 == 0 else "#FB923C", fill_opacity=1, stroke_color=BLK,
                     stroke_width=5).move_to(RIGHT * s * i))
    return g.move_to(ORIGIN)


def four_things(w=6.0):
    """rope, shirt, comb, stocking in a 2x2 with one pink thread weaving through them."""
    items = VGroup(rope(0.85), shirt(1.3), comb(1.15), stocking(1.08))
    cells = VGroup(*[VGroup(Square(2.5, stroke_width=0, fill_opacity=0), it) for it in items])
    for cl in cells:
        cl[1].move_to(cl[0])
    cells.arrange_in_grid(2, 2, buff=0.25)
    pts = [cells[0].get_center(), cells[1].get_center(), cells[3].get_center(), cells[2].get_center()]
    path = VMobject().set_points_smoothly([pts[0] + LEFT * 1.5 + DOWN * 0.3] + [p + (UP if k % 2 else DOWN) * 0.35 for k, p in enumerate(pts)] + [pts[-1] + LEFT * 1.5 + UP * 0.3])
    th = VGroup(path.copy().set_stroke(BLK, 20), path.copy().set_stroke(PINK, 11))
    q = bold("?", 200, YEL, stroke=16).move_to(cells)
    g = VGroup(th, cells, glow(q, YEL, w=30), q)
    return g.scale_to_fit_width(w)


# ---------------------------------------------------------------- variant A: which polymer?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#831843", "#EC4899")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 120, WHITE, 14)
        h2 = bold("POLYMER?", 112, YEL, stroke=14)
        sub = amb("ገመድ · ልብስ · ካልሲ", 46, WHITE, 8)
        head = VGroup(h1, h2, sub).arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 6.6))
        head.set_y((top - config.frame_height / 2) / 2 + 0.1)
        art = four_things(5.0)
        art.scale_to_fit_height(min(art.height, top + config.frame_height / 2 - 0.9))
        art.move_to(np.array([6.0 - art.width / 2, (top - config.frame_height / 2) / 2 + 0.35, 0]))
        self.add(art, head, band)


# ---------------------------------------------------------------- variant B: hard comb vs stretchy stocking
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        q = amb("አንድ polymer?!", 100, YEL)
        q.set_y(top - 0.35 - q.height / 2).to_edge(LEFT, buff=0.55)
        l = VGroup(comb(1.9), amb("ጠንካራ", 54, WHITE, 9)).arrange(DOWN, buff=0.5)
        r = VGroup(stocking(1.3), amb("ለስላሳ", 54, WHITE, 9)).arrange(DOWN, buff=0.3)
        vs = bold("VS", 96, YEL, stroke=12)
        row = VGroup(l, vs, r).arrange(RIGHT, buff=0.9)
        row.scale_to_fit_height(min(row.height, q.get_bottom()[1] + config.frame_height / 2 - 0.7))
        row.set_x(-0.6).set_y((q.get_bottom()[1] - config.frame_height / 2) / 2 + 0.1)
        r[0].align_to(l[0], DOWN)
        r[1].set_y(l[1].get_y())
        row.shift(DOWN * 0.25)
        self.add(row, q, band)


# ---------------------------------------------------------------- variant C: which option? (exam grid)
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("የትኛው", 110, WHITE, 14)
        h2 = bold("POLYMER?", 100, YEL, stroke=14)
        ch = chain(9, 0.62, 0.2)
        head = VGroup(h1, h2, ch).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(LEFT, buff=0.55)
        head.scale_to_fit_width(min(head.width, 6.3))
        head.set_y((top - config.frame_height / 2) / 2 + 0.2)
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
        background(self, "#831843", "#EC4899")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = VGroup(amb("የትኛው", 120, WHITE, 14), bold("POLYMER?", 104, YEL, stroke=14)).arrange(DOWN, buff=0.2)
        h1.scale_to_fit_width(min(h1.width, 6.2)).next_to(band, DOWN, buff=0.5).set_x(-0.3)
        art = four_things(5.8).next_to(h1, DOWN, buff=0.5).set_x(-0.3)
        topic = amb("ገመድ · ልብስ · ካልሲ", 52, WHITE, 9).scale_to_fit_width(5.4).next_to(art, DOWN, buff=0.4).set_x(-0.3)
        self.add(art, h1, topic, band)
