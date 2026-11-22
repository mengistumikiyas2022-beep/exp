"""2017 Geography Q6 YouTube thumbnails (3 variants for Studio "Test & Compare") + Shorts/TikTok cover.

Design rules applied (see SKILL.md "Thumbnails"):
  * bright, saturated background — dark thumbnails vanish in YouTube dark mode
  * ≤ 4 big words, readable at phone size (heavy weight + black outline)
  * a curiosity gap: a growing crowd — burden or resource? The answer is NOT shown (both icons neutral white)
  * series identity in the same place every episode: full-width yellow exam band with the red "Q6" tag
  * bottom-right left empty (YouTube draws the duration stamp there)

    manim -s -r 1280,720 thumbnails.py ThumbTrap ThumbVersus ThumbGrid
    ASPECT=9:16 manim -s -r 1080,1920 thumbnails.py ShortsCover

The drawing helpers below (people, crowd, weight, gear, key, brick …) are also used by scenes.py.
"""
import os
import sys
from pathlib import Path

from manim import *

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from voicesync import AM_FONT, C_ACC, C_BAD, C_GOOD  # noqa: E402,F401

if os.environ.get("ASPECT") == "9:16":
    config.frame_width, config.frame_height = 8.0, 8.0 * 16 / 9

LAT = "Noto Sans"
YEL = "#FFD60A"
BLK = "#05040A"
QNO, YEAR = 6, "2017"

# ---------------------------------------------------------------- one colour per idea (scenes.py uses these too)
C_PESS = "#FB923C"     # pessimistic camp (growth retards → curb it): B and D
C_NEU = "#94A3B8"      # neutral / revisionist camp: A
C_RAD = "#2DD4BF"      # radical camp: the system, not the number of people
C_FEW = "#C084FC"      # the few who take most of the pie
C_PPL = "#E2E8F0"      # people (the many)
C_GOLD = "#FBBF24"     # wealth / output (pie slices, bricks)
C_FOOD = "#A3E635"     # food (Malthus panel)
C_GOLD_D = "#B45309"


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
    l2 = Text("ጂኦግራፊ · GEOGRAPHY", font=AM_FONT, font_size=34, color="#5B21B6", weight=BOLD)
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


# ---------------------------------------------------------------- icons (all drawn around ORIGIN, unit-ish size)
def person(color=C_PPL, s=1.0, stroke=None):
    head = Circle(radius=0.15, fill_color=color, fill_opacity=1, stroke_width=stroke or 0, stroke_color=BLK
                  ).move_to(UP * 0.2)
    body = RoundedRectangle(corner_radius=0.14, width=0.42, height=0.32, fill_color=color, fill_opacity=1,
                            stroke_width=stroke or 0, stroke_color=BLK).move_to(DOWN * 0.15)
    return VGroup(body, head).scale(s)


def crowd(n, cols, s=1.0, color=C_PPL, stroke=None, buff=0.08):
    """n people in rows of `cols` (rows offset like a crowd)."""
    ppl = VGroup(*[person(color, 1.0, stroke=stroke) for _ in range(n)])
    ppl.arrange_in_grid(cols=cols, buff=buff)
    for k, p in enumerate(ppl):
        if (k // cols) % 2:
            p.shift(RIGHT * 0.22)
    return ppl.scale(s)


def weight_block(s=1.0, color=WHITE, dark="#1E293B", label="kg"):
    """a heavy weight (burden): trapezoid block with a handle ring."""
    body = Polygon([-0.62, -0.45, 0], [0.62, -0.45, 0], [0.42, 0.35, 0], [-0.42, 0.35, 0], fill_color=color,
                   fill_opacity=1, stroke_color=dark, stroke_width=4)
    ring = Annulus(inner_radius=0.12, outer_radius=0.22, fill_color=color, fill_opacity=1, stroke_color=dark,
                   stroke_width=3).move_to(UP * 0.52)
    t = Text(label, font=LAT, font_size=34, color=dark, weight=HEAVY).move_to(DOWN * 0.06)
    return VGroup(ring, body, t).scale(s)


def gear(s=1.0, color=WHITE, dark="#1E293B", teeth=8):
    """a gear (production / resource)."""
    g = VGroup()
    for k in range(teeth):
        a = k * TAU / teeth
        tooth = Rectangle(width=0.2, height=0.26, fill_color=color, fill_opacity=1, stroke_width=0)
        tooth.move_to(0.5 * np.array([np.cos(a), np.sin(a), 0])).rotate(a - PI / 2)
        g.add(tooth)
    disk = Circle(radius=0.45, fill_color=color, fill_opacity=1, stroke_width=0)
    hole = Circle(radius=0.16, fill_color=dark, fill_opacity=1, stroke_width=0)
    return VGroup(g, disk, hole).scale(s)


def key_icon(s=1.0, color=WHITE, dark="#1E293B"):
    ring = Annulus(inner_radius=0.14, outer_radius=0.32, fill_color=color, fill_opacity=1, stroke_color=dark,
                   stroke_width=2).move_to(LEFT * 0.55)
    shaft = Rectangle(width=0.95, height=0.13, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2
                      ).move_to(RIGHT * 0.2)
    t1 = Rectangle(width=0.1, height=0.2, fill_color=color, fill_opacity=1, stroke_color=dark, stroke_width=2
                   ).move_to(RIGHT * 0.5 + DOWN * 0.14)
    t2 = t1.copy().move_to(RIGHT * 0.3 + DOWN * 0.12)
    return VGroup(shaft, t1, t2, ring).scale(s)


def brick(w=0.42, h=0.2, color=C_GOLD):
    return RoundedRectangle(corner_radius=0.03, width=w, height=h, fill_color=color, fill_opacity=1,
                            stroke_color=C_GOLD_D, stroke_width=2)


def trend_icon(kind, s=1.0, color=WHITE):
    """little axes with one curve: 'down', 'flat' or 'up'."""
    ax = VGroup(Line(DOWN * 0.5 + LEFT * 0.6, UP * 0.5 + LEFT * 0.6, color=color, stroke_width=5),
                Line(DOWN * 0.5 + LEFT * 0.6, DOWN * 0.5 + RIGHT * 0.6, color=color, stroke_width=5))
    y1 = {"down": -0.35, "flat": 0.0, "up": 0.38}[kind]
    cv = Line(LEFT * 0.5, RIGHT * 0.5 + UP * y1, color=color, stroke_width=8)
    return VGroup(ax, cv).scale(s)


def no_sign(s=1.0, color=WHITE):
    c = Circle(radius=0.45, color=color, stroke_width=10)
    bar = Line(c.point_at_angle(3 * PI / 4), c.point_at_angle(-PI / 4), color=color, stroke_width=10)
    return VGroup(person(color, 1.1), c, bar).scale(s)


def opt_icon(letter):
    """neutral A–D icons: A flat line · B falling line · C key · D 'no' sign over a person (none highlighted)."""
    if letter == "A":
        return trend_icon("flat")
    if letter == "B":
        return trend_icon("down")
    if letter == "C":
        return key_icon(1.0)
    return no_sign(1.0)


def option_tiles(side=1.7):
    tiles = VGroup()
    for L in "ABCD":
        sq = RoundedRectangle(corner_radius=0.22, width=side, height=side, stroke_color=BLK, stroke_width=7,
                              fill_color="#0F172A", fill_opacity=0.92)
        ic = opt_icon(L)
        ic.scale_to_fit_width(side * 0.58)
        if ic.height > side * 0.58:
            ic.scale_to_fit_height(side * 0.58)
        ic.move_to(sq).shift(DOWN * 0.08 * side + RIGHT * 0.05 * side)
        lt = Text(L, font=LAT, font_size=40 * side / 1.7, color=YEL, weight=HEAVY).move_to(
            sq.get_corner(UL) + (RIGHT + DOWN) * 0.22 * side)
        tiles.add(VGroup(sq, ic, lt))
    return tiles


def crowd_picture(stroke=4):
    """a big crowd with an up-arrow (population growing)."""
    c = crowd(18, 6, 1.0, stroke=stroke)
    up = Arrow(DOWN * 0.8, UP * 0.8, color=WHITE, stroke_width=14, buff=0, max_tip_length_to_length_ratio=0.35)
    up.set_stroke(BLK, 18, background=True)
    up.next_to(c, RIGHT, buff=0.3)
    return VGroup(c, up)


# ---------------------------------------------------------------- variant A: more people = poorer?
class ThumbTrap(Scene):
    def construct(self):
        background(self, "#9A3412", "#F59E0B")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ብዙ ሕዝብ", 112)
        h2 = amb("= ድህነት?", 120, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0)
        head.to_edge(LEFT, buff=0.55).set_y(top - 0.45 - head.height / 2)
        sub = bold("RADICAL VIEW?", 50, WHITE, stroke=9).next_to(head, DOWN, buff=0.35, aligned_edge=LEFT)
        pic = crowd_picture()
        pic.scale_to_fit_height((top + config.frame_height / 2) * 0.62)
        pic.move_to([head.get_right()[0] + 0.6 + pic.width / 2, top - 0.35 - pic.height / 2, 0])
        q = bold("?", 150, YEL, stroke=14).next_to(pic, DOWN, buff=0.15).shift(LEFT * 1.2)
        self.add(pic, glow(q, YEL, w=26), q, sub, head, band)


# ---------------------------------------------------------------- variant B: burden or resource?
class ThumbVersus(Scene):
    def construct(self):
        background(self, "#1E3A8A", "#06B6D4")
        band = exam_band()
        top = band.get_bottom()[1]
        left = amb("ሸክም", 120, WHITE, stroke=12)
        vs = amb("ወይስ", 60, YEL)
        right = amb("ሀብት?", 120, WHITE, stroke=12)
        row = VGroup(left, vs, right).arrange(RIGHT, buff=0.6)
        row.scale_to_fit_width(min(row.width, 11.0)).set_x(-0.3)
        row.set_y(top - 0.45 - row.height / 2)
        g1 = weight_block(1.3).next_to(row, DOWN, buff=0.45).set_x(left.get_x())
        g2 = gear(1.3).next_to(row, DOWN, buff=0.45).set_x(right.get_x())
        mid = crowd(6, 3, 0.9, stroke=4).move_to((g1.get_center() + g2.get_center()) / 2)
        self.add(g1, g2, mid, row, band)


# ---------------------------------------------------------------- variant C: exam grid
class ThumbGrid(Scene):
    def construct(self):
        background(self, "#3B0764", "#DB2777")
        band = exam_band()
        top = band.get_bottom()[1]
        h1 = amb("ራዲካሎች", 110)
        h2 = amb("ምን አሉ?", 124, YEL)
        head = VGroup(h1, h2).arrange(DOWN, aligned_edge=LEFT, buff=0.05).to_edge(LEFT, buff=0.55)
        if head.width > 6.0:
            head.scale_to_fit_width(6.0).to_edge(LEFT, buff=0.55)
        head.set_y(top - 0.45 - head.height / 2)
        sub = bold("POPULATION?", 44, WHITE, stroke=8).next_to(head, DOWN, buff=0.3, aligned_edge=LEFT)
        tiles = option_tiles(2.0).arrange_in_grid(2, 2, buff=0.28)
        tiles.scale_to_fit_height(top + config.frame_height / 2 - 1.5).to_edge(RIGHT, buff=0.9)
        tiles.align_to(UP * (top - 0.3), UP)
        mark = bold("?", 190, YEL, stroke=16).move_to(tiles)
        self.add(tiles, glow(mark, YEL, w=30), mark, sub, head, band)


# ---------------------------------------------------------------- Shorts / TikTok cover (1080x1920)
class ShortsCover(Scene):
    def construct(self):
        background(self, "#9A3412", "#F59E0B")
        band = exam_band(portrait=True).move_to(UP * 4.15 + LEFT * 0.3)
        h1 = amb("ብዙ ሕዝብ", 110)
        h2 = amb("ሸክም ወይስ ሀብት?", 84, YEL)
        head = VGroup(h1, h2).arrange(DOWN, buff=0.1).next_to(band, DOWN, buff=0.4).set_x(-0.3)
        if head.width > 6.4:
            head.scale_to_fit_width(6.4)
        pic = crowd_picture().scale_to_fit_width(5.6).next_to(head, DOWN, buff=0.7).set_x(-0.3)
        icons = VGroup(weight_block(1.0), gear(1.0)).arrange(RIGHT, buff=2.2).next_to(pic, DOWN, buff=0.6).set_x(-0.3)
        q = bold("?", 130, YEL, stroke=12).move_to(icons)
        self.add(pic, icons, glow(q, YEL, w=30), q, head, band)
